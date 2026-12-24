"""Offline classroom HTTP server with FIFO queue, SSE streaming, and dashboard API.

Uses only the Python standard library (`http.server`, `queue`, `threading`) so
it runs with zero extra dependencies on a rural school laptop hotspot.
"""

from __future__ import annotations

import json
import queue
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Dict
from urllib.parse import parse_qs, urlparse

from src.battery_manager import BatteryManager
from src.database import TutorDatabase
from src.inference_engine import InferenceEngine

STATIC_DIR = Path(__file__).resolve().parent.parent / "static"


class ClassroomServerState:
    """Shared state across request handler threads."""

    def __init__(
        self,
        db_path: str | Path = "data/tutor.db",
        max_queue_size: int = 64,
    ) -> None:
        self.db = TutorDatabase(db_path=db_path)
        self.battery = BatteryManager()
        self.engine = InferenceEngine(battery_manager=self.battery)
        self.request_queue: queue.Queue[int] = queue.Queue(maxsize=max_queue_size)
        self._inference_lock = threading.Lock()


def make_handler(state: ClassroomServerState):
    """Create an HTTP request handler bound to ClassroomServerState."""

    class ClassroomHandler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, format: str, *args) -> None:  # noqa: A002
            return

        def _send_json(self, payload: Dict[str, object], status: int = 200) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _serve_file(self, filename: str) -> None:
            target = STATIC_DIR / filename
            if not target.exists():
                self._send_json({"error": "Not found"}, status=404)
                return
            data = target.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            path = parsed.path

            if path in ("/", "/index.html"):
                self._serve_file("index.html")
                return
            if path in ("/teacher", "/teacher.html"):
                self._serve_file("teacher.html")
                return
            if path == "/api/status":
                self._send_json(
                    {
                        "engine_mode": state.engine.engine_mode(),
                        "queue_depth": state.request_queue.qsize(),
                        "battery": state.battery.status(),
                    }
                )
                return
            if path == "/api/dashboard":
                self._send_json(state.db.get_dashboard_stats())
                return
            if path == "/api/ask":
                qs = parse_qs(parsed.query)
                question = (qs.get("q", [""])[0] or "").strip()
                student_id = (qs.get("student", ["student-1"])[0] or "student-1").strip()
                if not question:
                    self._send_json({"error": "Missing query parameter q"}, status=400)
                    return
                self._handle_sse_question(student_id, question)
                return
            self._send_json({"error": "Not found"}, status=404)

        def do_POST(self) -> None:  # noqa: N802
            parsed = urlparse(self.path)
            length = int(self.headers.get("Content-Length", "0") or 0)
            raw = self.rfile.read(length) if length > 0 else b"{}"
            try:
                body = json.loads(raw.decode("utf-8"))
            except json.JSONDecodeError:
                self._send_json({"error": "Invalid JSON"}, status=400)
                return

            if parsed.path == "/api/power":
                mode = str(body.get("mode", "normal"))
                try:
                    state.battery.set_mode(mode)
                except ValueError as exc:
                    self._send_json({"error": str(exc)}, status=400)
                    return
                self._send_json(state.battery.status())
                return

            if parsed.path == "/api/flag":
                log_id = int(body.get("log_id", -1))
                ok = state.db.flag_answer(log_id)
                self._send_json({"ok": ok, "log_id": log_id}, status=200 if ok else 404)
                return

            if parsed.path == "/api/quiz":
                student_id = str(body.get("student_id", "student-1"))
                chapter = str(body.get("chapter", "General"))
                score = float(body.get("score", 0))
                total = float(body.get("total", 1))
                state.db.log_quiz_result(student_id, chapter, score, total)
                self._send_json({"ok": True})
                return

            self._send_json({"error": "Not found"}, status=404)

        def _handle_sse_question(self, student_id: str, question: str) -> None:
            t0 = time.perf_counter()
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream; charset=utf-8")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "close")
            self.end_headers()

            def _emit(event: str, data: Dict[str, object]) -> bool:
                try:
                    msg = f"event: {event}\ndata: {json.dumps(data)}\n\n".encode("utf-8")
                    self.wfile.write(msg)
                    self.wfile.flush()
                    return True
                except (BrokenPipeError, ConnectionResetError, OSError):
                    return False

            cached = state.db.get_cached_answer(question)
            if cached is not None:
                latency_ms = (time.perf_counter() - t0) * 1000.0
                log_id = state.db.log_student_question(
                    student_id, question, str(cached["chapter"]), True, latency_ms
                )
                if not _emit(
                    "meta",
                    {
                        "cache_hit": True,
                        "chapter": cached["chapter"],
                        "citation": cached["citation"],
                        "engine_mode": "sqlite-cache",
                        "log_id": log_id,
                    },
                ):
                    return
                if not _emit("token", {"text": cached["answer"]}):
                    return
                _emit("done", {"latency_ms": round(latency_ms, 2), "cache_hit": True})
                return

            # Serialize generation through a FIFO queue lock for low-RAM laptops.
            try:
                state.request_queue.put_nowait(1)
            except queue.Full:
                _emit("error", {"message": "Server queue is full. Please retry shortly."})
                return

            try:
                with state._inference_lock:
                    chapter, citation, mode, token_iter = state.engine.stream_answer(question)
                    if not _emit(
                        "meta",
                        {
                            "cache_hit": False,
                            "chapter": chapter,
                            "citation": citation,
                            "engine_mode": mode,
                        },
                    ):
                        return
                    chunks = []
                    for tok in token_iter:
                        chunks.append(tok)
                        if not _emit("token", {"text": tok}):
                            # Student disconnected mid-stream; stop cleanly.
                            return
                    full_answer = "".join(chunks).strip()
                    latency_ms = (time.perf_counter() - t0) * 1000.0
                    state.db.store_answer(question, full_answer, citation, chapter)
                    log_id = state.db.log_student_question(
                        student_id, question, chapter, False, latency_ms
                    )
                    _emit(
                        "done",
                        {
                            "latency_ms": round(latency_ms, 2),
                            "cache_hit": False,
                            "log_id": log_id,
                        },
                    )
            finally:
                try:
                    state.request_queue.get_nowait()
                    state.request_queue.task_done()
                except queue.Empty:
                    pass

    return ClassroomHandler


def create_server(
    host: str = "0.0.0.0",
    port: int = 8080,
    db_path: str | Path = "data/tutor.db",
) -> ThreadingHTTPServer:
    """Instantiate a ThreadingHTTPServer ready to serve the classroom."""
    state = ClassroomServerState(db_path=db_path)
    srv = ThreadingHTTPServer((host, port), make_handler(state))
    original_close = srv.server_close

    def _close_with_db() -> None:
        state.db.close()
        original_close()

    srv.server_close = _close_with_db  # type: ignore[method-assign]
    return srv


if __name__ == "__main__":
    server = create_server()
    print("Offline AI Tutor listening on http://127.0.0.1:8080 (Teacher: /teacher)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
