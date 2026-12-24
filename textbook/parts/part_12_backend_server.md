# PART 12 — Backend Development (`src/server.py` & `src/inference_engine.py`)

## Chapter 12.1 — Every Implemented HTTP Endpoint
Built purely on Python's `http.server.ThreadingHTTPServer` (zero external web frameworks!):

| Method | Path | Purpose |
|--------|------|---------|
| `GET` | `/` or `/index.html` | Serves `static/index.html` (Student UI) |
| `GET` | `/teacher` or `/teacher.html` | Serves `static/teacher.html` (Teacher Dashboard) |
| `GET` | `/api/status` | Returns `engine_mode`, `queue_depth`, and `battery.status()` |
| `GET` | `/api/dashboard` | Returns aggregated SQLite stats for Teacher Dashboard |
| `GET` | `/api/ask?student=...&q=...` | Streams answer over **Server-Sent Events (SSE)** (`meta`, `token`, `done`, `error`) |
| `POST` | `/api/power` | Switches `normal` / `battery` mode |
| `POST` | `/api/flag` | Flags a `log_id` and invalidates its `answer_cache` entry |
| `POST` | `/api/quiz` | Logs a chapter quiz score into `quiz_results` |

## Chapter 12.2 — `src/inference_engine.py`
`InferenceEngine._select_backend()` checks for native C binaries in priority order (`runq.exe` → `runomp.exe` → `run.exe` → POSIX `runq`/`run`).
- If present: spawns the binary with `OMP_NUM_THREADS` and streams stdout chunks.
- If absent: cleanly returns **`retrieval-grounded-fallback`** using the textbook passage and citation (if `score < 0.08`, honestly tells the student it could not find a strong match).
