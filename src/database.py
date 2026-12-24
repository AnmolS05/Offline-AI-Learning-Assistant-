"""SQLite answer cache, question normalization, and per-student progress store.

Stores normalized questions to return repeat answers in milliseconds, logs
student questions and quiz scores per chapter, and lets teachers flag bad
answers for review.
"""

from __future__ import annotations

import re
import sqlite3
import threading
import time
from pathlib import Path
from typing import Dict, List, Optional

COMMON_TYPOS = {
    "photosinthesis": "photosynthesis",
    "photosyntesis": "photosynthesis",
    "clorophyll": "chlorophyll",
    "chlorophil": "chlorophyll",
    "bactria": "bacteria",
    "temprature": "temperature",
    "thermometre": "thermometer",
    "evapration": "evaporation",
    "respiraton": "respiration",
    "neutrients": "nutrients",
    "calulate": "calculate",
}

FILLER_WORDS = {
    "what", "is", "are", "the", "a", "an", "of", "in", "to", "for", "me",
    "please", "tell", "explain", "define", "can", "you", "how", "does", "do",
    "why", "about",
}


def normalize_question(question: str) -> str:
    """Normalize a student question for cache lookup.

    Lowercases, fixes common science spelling mistakes, removes punctuation and
    filler words, and sorts remaining terms so word-order variants map to the
    same cache key.
    """
    words = re.findall(r"[a-z0-9]+", question.lower())
    cleaned = [COMMON_TYPOS.get(w, w) for w in words]
    core = [w for w in cleaned if w not in FILLER_WORDS]
    if not core:
        core = cleaned
    return " ".join(sorted(set(core)))


class TutorDatabase:
    """Thread-safe SQLite store for caching, student progress, and teacher flags."""

    def __init__(self, db_path: str | Path = "data/tutor.db") -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        with self._lock, self._conn:
            self._conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS answer_cache (
                    norm_key TEXT PRIMARY KEY,
                    sample_question TEXT NOT NULL,
                    answer TEXT NOT NULL,
                    citation TEXT NOT NULL,
                    chapter TEXT NOT NULL,
                    hit_count INTEGER DEFAULT 0,
                    flagged INTEGER DEFAULT 0,
                    created_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS student_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id TEXT NOT NULL,
                    question TEXT NOT NULL,
                    norm_key TEXT NOT NULL,
                    chapter TEXT NOT NULL,
                    cache_hit INTEGER NOT NULL,
                    latency_ms REAL NOT NULL,
                    flagged INTEGER DEFAULT 0,
                    created_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS quiz_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_id TEXT NOT NULL,
                    chapter TEXT NOT NULL,
                    score REAL NOT NULL,
                    total REAL NOT NULL,
                    created_at REAL NOT NULL
                );
                """
            )

    def get_cached_answer(self, question: str) -> Optional[Dict[str, object]]:
        """Look up a normalized question in the cache and increment its hit counter."""
        key = normalize_question(question)
        with self._lock, self._conn:
            row = self._conn.execute(
                "SELECT * FROM answer_cache WHERE norm_key = ? AND flagged = 0",
                (key,),
            ).fetchone()
            if row is None:
                return None
            self._conn.execute(
                "UPDATE answer_cache SET hit_count = hit_count + 1 WHERE norm_key = ?",
                (key,),
            )
            return dict(row)

    def store_answer(
        self,
        question: str,
        answer: str,
        citation: str,
        chapter: str,
    ) -> str:
        """Insert or update a cached answer and return its normalized key."""
        key = normalize_question(question)
        with self._lock, self._conn:
            self._conn.execute(
                """
                INSERT INTO answer_cache (norm_key, sample_question, answer, citation, chapter, hit_count, flagged, created_at)
                VALUES (?, ?, ?, ?, ?, 0, 0, ?)
                ON CONFLICT(norm_key) DO UPDATE SET
                    answer = excluded.answer,
                    citation = excluded.citation,
                    chapter = excluded.chapter,
                    flagged = 0
                """,
                (key, question, answer, citation, chapter, time.time()),
            )
        return key

    def log_student_question(
        self,
        student_id: str,
        question: str,
        chapter: str,
        cache_hit: bool,
        latency_ms: float,
    ) -> int:
        """Record a student interaction for teacher analytics."""
        key = normalize_question(question)
        with self._lock, self._conn:
            cur = self._conn.execute(
                """
                INSERT INTO student_logs (student_id, question, norm_key, chapter, cache_hit, latency_ms, flagged, created_at)
                VALUES (?, ?, ?, ?, ?, ?, 0, ?)
                """,
                (student_id, question, key, chapter, int(cache_hit), latency_ms, time.time()),
            )
            return int(cur.lastrowid)

    def log_quiz_result(self, student_id: str, chapter: str, score: float, total: float) -> None:
        """Record a student's quiz score for a specific chapter."""
        with self._lock, self._conn:
            self._conn.execute(
                """
                INSERT INTO quiz_results (student_id, chapter, score, total, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (student_id, chapter, score, total, time.time()),
            )

    def flag_answer(self, log_id: int) -> bool:
        """Flag a logged answer and invalidate its cache entry."""
        with self._lock, self._conn:
            row = self._conn.execute(
                "SELECT norm_key FROM student_logs WHERE id = ?",
                (log_id,),
            ).fetchone()
            if row is None:
                return False
            self._conn.execute("UPDATE student_logs SET flagged = 1 WHERE id = ?", (log_id,))
            self._conn.execute(
                "UPDATE answer_cache SET flagged = 1 WHERE norm_key = ?",
                (row["norm_key"],),
            )
            return True

    def get_dashboard_stats(self) -> Dict[str, object]:
        """Aggregate metrics for the Teacher Dashboard."""
        with self._lock:
            total_q = self._conn.execute("SELECT COUNT(*) FROM student_logs").fetchone()[0]
            cache_hits = self._conn.execute(
                "SELECT COUNT(*) FROM student_logs WHERE cache_hit = 1"
            ).fetchone()[0]
            flagged_count = self._conn.execute(
                "SELECT COUNT(*) FROM student_logs WHERE flagged = 1"
            ).fetchone()[0]
            cache_entries = self._conn.execute("SELECT COUNT(*) FROM answer_cache").fetchone()[0]
            students = self._conn.execute(
                """
                SELECT student_id, COUNT(*) AS questions_asked,
                       SUM(cache_hit) AS cache_hits,
                       ROUND(AVG(latency_ms), 2) AS avg_latency_ms
                FROM student_logs
                GROUP BY student_id
                ORDER BY questions_asked DESC
                """
            ).fetchall()
            chapters = self._conn.execute(
                """
                SELECT chapter, COUNT(*) AS questions_asked, SUM(flagged) AS flagged
                FROM student_logs
                GROUP BY chapter
                ORDER BY questions_asked DESC
                """
            ).fetchall()
            recent = self._conn.execute(
                """
                SELECT id, student_id, question, chapter, cache_hit,
                       ROUND(latency_ms, 2) AS latency_ms, flagged, created_at
                FROM student_logs
                ORDER BY id DESC
                LIMIT 25
                """
            ).fetchall()

        hit_rate = round((cache_hits / total_q) * 100.0, 2) if total_q else 0.0
        return {
            "total_questions": total_q,
            "cache_hits": cache_hits,
            "cache_hit_rate_pct": hit_rate,
            "cache_entries": cache_entries,
            "flagged_count": flagged_count,
            "students": [dict(r) for r in students],
            "chapters": [dict(r) for r in chapters],
            "recent_questions": [dict(r) for r in recent],
        }

    def close(self) -> None:
        """Close the underlying SQLite connection."""
        with self._lock:
            self._conn.close()
