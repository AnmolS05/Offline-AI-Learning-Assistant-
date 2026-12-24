"""Automated unit and integration tests for Offline AI Tutor."""

from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.battery_manager import BatteryManager
from src.database import TutorDatabase, normalize_question
from src.retrieval import TextbookRetriever
from src.science_corpus import EVAL_QUESTIONS
from src.server import create_server


class TestOfflineTutor(unittest.TestCase):
    def test_eval_dataset_has_50_questions(self) -> None:
        self.assertEqual(len(EVAL_QUESTIONS), 50)

    def test_retrieval_finds_photosynthesis(self) -> None:
        retriever = TextbookRetriever()
        score, passage = retriever.retrieve("What is photosynthesis?", top_k=1)[0]
        self.assertGreater(score, 0.1)
        self.assertIn("chlorophyll", str(passage["text"]).lower())

    def test_question_normalization(self) -> None:
        a = normalize_question("What is photosinthesis?")
        b = normalize_question("please explain photosynthesis!")
        self.assertEqual(a, b)

    def test_battery_manager_modes(self) -> None:
        bm = BatteryManager(total_cores=6, battery_wh=42.0)
        normal = bm.set_mode("normal")
        battery = bm.set_mode("battery")
        self.assertGreater(normal.omp_num_threads, battery.omp_num_threads)
        self.assertGreater(normal.max_tokens, battery.max_tokens)
        self.assertGreater(
            bm.estimate_battery_minutes("battery"),
            bm.estimate_battery_minutes("normal"),
        )

    def test_sqlite_cache_and_flagging(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db = TutorDatabase(Path(tmp) / "test.db")
            self.assertIsNone(db.get_cached_answer("What is heat?"))
            db.store_answer("What is heat?", "Heat flows hot to cold.", "Class 7, p.10", "Heat")
            hit = db.get_cached_answer("heat what is?")
            self.assertIsNotNone(hit)
            log_id = db.log_student_question("s1", "What is heat?", "Heat", True, 1.2)
            self.assertTrue(db.flag_answer(log_id))
            self.assertIsNone(db.get_cached_answer("What is heat?"))
            db.close()

    def test_server_sse_and_dashboard(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            server = create_server("127.0.0.1", 0, Path(tmp) / "srv.db")
            port = server.server_address[1]
            base = f"http://127.0.0.1:{port}"
            t = threading.Thread(target=server.serve_forever, daemon=True)
            t.start()
            try:
                q = urllib.parse.urlencode({"student": "ravi", "q": "What is photosynthesis?"})
                with urllib.request.urlopen(f"{base}/api/ask?{q}", timeout=5) as resp:
                    body = resp.read().decode("utf-8")
                    self.assertIn("event: meta", body)
                    self.assertIn("event: token", body)
                    self.assertIn("event: done", body)
                with urllib.request.urlopen(f"{base}/api/dashboard", timeout=5) as resp:
                    stats = json.loads(resp.read().decode("utf-8"))
                    self.assertEqual(stats["total_questions"], 1)
            finally:
                server.shutdown()
                server.server_close()


if __name__ == "__main__":
    unittest.main()
