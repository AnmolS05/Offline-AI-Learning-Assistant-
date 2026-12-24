"""Phase 3 integration tests: normalization, cache hit rate, quiz, disconnect, edge cases."""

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

from src.database import TutorDatabase, normalize_question
from src.science_corpus import EVAL_QUESTIONS
from src.server import create_server


class TestPhase3Classroom(unittest.TestCase):
    def test_spelling_and_word_order_normalization(self) -> None:
        self.assertEqual(
            normalize_question("What is photosinthesis?"),
            normalize_question("please explain photosynthesis!"),
        )
        self.assertEqual(
            normalize_question("chlorophil pigment leaves"),
            normalize_question("leaves chlorophyll pigment"),
        )

    def test_30_student_session_cache_hit_rate(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db = TutorDatabase(Path(tmp) / "class.db")
            # Simulate 60 questions across 30 students asking popular topics repeatedly
            popular = [str(EVAL_QUESTIONS[i]["question"]) for i in range(10)]
            typos = [
                "what is photosinthesis?",
                "explain clorophyll please",
                "temprature instrument?",
                "what is evapration?",
                "neutrients in food?",
            ]
            session_qs = popular + popular + popular + typos + typos + popular
            hits = 0
            for idx, q in enumerate(session_qs):
                student = f"student-{(idx % 30) + 1}"
                cached = db.get_cached_answer(q)
                if cached is not None:
                    hits += 1
                    db.log_student_question(student, q, str(cached["chapter"]), True, 0.8)
                else:
                    db.store_answer(q, f"Grounded answer for {q}", "Class 6, p. 1", "Science")
                    db.log_student_question(student, q, "Science", False, 18.5)
            stats = db.get_dashboard_stats()
            self.assertEqual(stats["total_questions"], len(session_qs))
            self.assertGreater(stats["cache_hit_rate_pct"], 60.0)
            self.assertEqual(hits, stats["cache_hits"])
            db.close()

    def test_server_disconnect_quiz_flag_and_invalid_power(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            server = create_server("127.0.0.1", 0, Path(tmp) / "srv.db")
            port = server.server_address[1]
            base = f"http://127.0.0.1:{port}"
            t = threading.Thread(target=server.serve_forever, daemon=True)
            t.start()
            try:
                # 1. Invalid power mode -> HTTP 400
                req = urllib.request.Request(
                    f"{base}/api/power",
                    data=json.dumps({"mode": "turbo"}).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with self.assertRaises(urllib.error.HTTPError) as ctx:
                    urllib.request.urlopen(req, timeout=5)
                self.assertEqual(ctx.exception.code, 400)

                # 2. Mid-stream disconnect: read first line and close immediately
                q1 = urllib.parse.urlencode({"student": "dropper", "q": "What is photosynthesis?"})
                resp = urllib.request.urlopen(f"{base}/api/ask?{q1}", timeout=5)
                first_line = resp.readline().decode("utf-8")
                self.assertTrue(first_line.startswith("event:"))
                resp.close()

                # 3. Server stays healthy for the next student
                q2 = urllib.parse.urlencode({"student": "ananya", "q": "What is heat?"})
                with urllib.request.urlopen(f"{base}/api/ask?{q2}", timeout=5) as ok_resp:
                    body = ok_resp.read().decode("utf-8")
                    self.assertIn("event: token", body)
                    self.assertIn("event: done", body)

                # 4. Log quiz score
                quiz_req = urllib.request.Request(
                    f"{base}/api/quiz",
                    data=json.dumps({"student_id": "ananya", "chapter": "Heat", "score": 4, "total": 5}).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urllib.request.urlopen(quiz_req, timeout=5) as qresp:
                    self.assertTrue(json.loads(qresp.read().decode("utf-8"))["ok"])

                # 5. Flag answer invalidates cache
                with urllib.request.urlopen(f"{base}/api/dashboard", timeout=5) as dresp:
                    dash = json.loads(dresp.read().decode("utf-8"))
                    self.assertGreaterEqual(dash["total_questions"], 1)
                    log_id = dash["recent_questions"][0]["id"]
                flag_req = urllib.request.Request(
                    f"{base}/api/flag",
                    data=json.dumps({"log_id": log_id}).encode("utf-8"),
                    headers={"Content-Type": "application/json"},
                    method="POST",
                )
                with urllib.request.urlopen(flag_req, timeout=5) as fresp:
                    self.assertTrue(json.loads(fresp.read().decode("utf-8"))["ok"])
            finally:
                server.shutdown()
                server.server_close()


if __name__ == "__main__":
    unittest.main()
