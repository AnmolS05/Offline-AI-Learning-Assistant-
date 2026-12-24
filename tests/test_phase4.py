"""Phase 4 end-to-end tests for Student UI, Teacher Dashboard, and API lifecycle."""

from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.server import create_server


class TestPhase4EndToEnd(unittest.TestCase):
    def test_ui_pages_are_offline_and_complete(self) -> None:
        teacher_html = (ROOT / "static" / "teacher.html").read_text(encoding="utf-8")
        self.assertIn("Per-Student Progress", teacher_html)
        self.assertIn("battery_percent", teacher_html)
        self.assertNotIn("http://", teacher_html)
        self.assertNotIn("https://", teacher_html)

    def test_full_classroom_lifecycle(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            server = create_server("127.0.0.1", 0, Path(tmp) / "e2e.db")
            port = server.server_address[1]
            base = f"http://127.0.0.1:{port}"
            t = threading.Thread(target=server.serve_forever, daemon=True)
            t.start()
            try:
                # 1. Student UI & Teacher UI
                with urllib.request.urlopen(f"{base}/", timeout=5) as r:
                    self.assertIn("EventSource", r.read().decode("utf-8"))
                with urllib.request.urlopen(f"{base}/teacher", timeout=5) as r:
                    self.assertIn("Per-Student Progress", r.read().decode("utf-8"))

                # 2. Status endpoint
                with urllib.request.urlopen(f"{base}/api/status", timeout=5) as r:
                    status = json.loads(r.read().decode("utf-8"))
                    self.assertIn("engine_mode", status)
                    self.assertIn("queue_depth", status)
                    self.assertIn("source", status["battery"])

                # 3. Missing q parameter -> HTTP 400
                with self.assertRaises(urllib.error.HTTPError) as ctx:
                    urllib.request.urlopen(f"{base}/api/ask", timeout=5)
                self.assertEqual(ctx.exception.code, 400)

                # 4. Ask (miss) -> repeat (hit) -> flag answer
                q = urllib.parse.urlencode({"student": "kiran", "q": "What is photosynthesis?"})
                with urllib.request.urlopen(f"{base}/api/ask?{q}", timeout=10) as r:
                    first = r.read().decode("utf-8")
                    self.assertIn('"cache_hit": false', first)

                q_repeat = urllib.parse.urlencode({"student": "meera", "q": "explain photosinthesis!"})
                with urllib.request.urlopen(f"{base}/api/ask?{q_repeat}", timeout=10) as r:
                    second = r.read().decode("utf-8")
                    self.assertIn('"cache_hit": true', second)

                with urllib.request.urlopen(f"{base}/api/dashboard", timeout=5) as r:
                    dash = json.loads(r.read().decode("utf-8"))
                    self.assertEqual(dash["total_questions"], 2)
                    self.assertEqual(dash["cache_hits"], 1)
                    self.assertEqual(len(dash["students"]), 2)
                    log_id = dash["recent_questions"][0]["id"]

                flag_req = urllib.request.Request(
                    f"{base}/api/flag",
                    data=json.dumps({"log_id": log_id}).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urllib.request.urlopen(flag_req, timeout=5) as r:
                    self.assertTrue(json.loads(r.read().decode("utf-8"))["ok"])

                with urllib.request.urlopen(f"{base}/api/dashboard", timeout=5) as r:
                    dash_after = json.loads(r.read().decode("utf-8"))
                    self.assertEqual(dash_after["flagged_count"], 1)
            finally:
                server.shutdown()
                server.server_close()


if __name__ == "__main__":
    unittest.main()
