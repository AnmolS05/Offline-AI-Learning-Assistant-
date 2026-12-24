# PART 17 — Complete System Integration

## End-to-End Trace: Two Students Asking the Same Question

### Scenario A — First Student (Cache Miss)
1. **Browser** (`static/index.html`): opens `EventSource('/api/ask?student=ananya-6a&q=What%20is%20photosynthesis%3F')`.
2. **Server** (`src/server.py`): calls `state.db.get_cached_answer(question)` → returns `None` (miss).
3. **Queue**: pushes `1` into `state.request_queue`, acquires `state._inference_lock`.
4. **Retriever + Engine** (`src/inference_engine.py` → `src/retrieval.py`): finds top passage (`Class 7 Science, Ch. 'Nutrition in Plants'`), spawns `runq.exe` with `OMP_NUM_THREADS` from `state.battery.get_profile()`.
5. **Streaming**: emits `meta`, then each `token` chunk as it arrives.
6. **Persist**: calls `state.db.store_answer(...)` and `state.db.log_student_question(..., cache_hit=False, latency_ms)`.
7. **Finish**: emits `done` and releases queue slot + lock.

### Scenario B — Second Student With a Typo (Cache Hit)
1. **Browser**: sends `"explain photosinthesis please"`.
2. **Normalization** (`src/database.py`): fixes typo → `"photosynthesis"`.
3. **SQLite**: hits `answer_cache`, increments `hit_count`, logs `cache_hit=True`.
4. **Bypass**: skips queue & `runq.exe` completely — streams answer back in ~`5.12 ms` (1-tablet benchmark)!
