# PART 14 — SQLite and Answer Caching (`src/database.py`)

## Chapter 14.1 — Question Normalization
Before looking up SQLite, `normalize_question(question)`:
1. Lowercases and strips punctuation (`re.findall(r"[a-z0-9]+", ...)`).
2. Fixes common typos via `COMMON_TYPOS` (e.g., `"photosinthesis"` → `"photosynthesis"`).
3. Drops `FILLER_WORDS` (`"what"`, `"is"`, `"the"`, `"please"`, `"explain"`).
4. Sorts unique remaining words (`" ".join(sorted(set(core)))`).

That way, `"What is photosynthesis?"`, `"Explain photosinthesis please"`, and `"photosynthesis"` all hit the **exact same cache key**!

## Chapter 14.2 — The Three SQLite Tables (`data/tutor.db`)
1. **`answer_cache`**: `norm_key` (PK), `sample_question`, `answer`, `citation`, `chapter`, `hit_count`, `flagged`, `created_at`.
2. **`student_logs`**: `id` (PK autoincrement), `student_id`, `question`, `norm_key`, `chapter`, `cache_hit`, `latency_ms`, `flagged`, `created_at`.
3. **`quiz_results`**: `id` (PK autoincrement), `student_id`, `chapter`, `score`, `total`, `created_at`.

### Thread Safety & Teacher Flagging
- `TutorDatabase` wraps SQLite calls in `with self._lock, self._conn:` so concurrent tablet threads never corrupt the DB.
- Calling `flag_answer(log_id)` sets `flagged = 1` on **both** `student_logs` and `answer_cache`, immediately hiding the bad answer from future students.
