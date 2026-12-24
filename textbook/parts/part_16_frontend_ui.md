# PART 16 — Frontend Development (`static/index.html` & `static/teacher.html`)

## Chapter 16.1 — Zero-Dependency Offline Design
Both HTML files use **zero external CDNs, fonts, or JavaScript frameworks**. Every CSS rule and `<script>` lives inside the single HTML file so tablets load instantaneously over local Wi-Fi.

## Chapter 16.2 — Student UI (`static/index.html`)
When the student clicks **Ask Tutor**, `askTutor()`:
1. Reads `#student` and `#question`, trims whitespace, and URL-encodes them.
2. Opens a live SSE connection: `new EventSource('/api/ask?student=...&q=...')`.
3. Listens for 4 named server events:
   - `meta`: displays `Cache Hit` or `Generated`, textbook citation, and `engine_mode`.
   - `token`: appends each streamed text chunk into `#answer`.
   - `done`: appends `latency_ms` and closes the `EventSource`.
   - `error`: displays `"Stream ended or server busy."` and closes cleanly.

## Chapter 16.3 — Teacher Dashboard (`static/teacher.html`)
- `load()` fetches `/api/dashboard` and `/api/status` in parallel with `Promise.all(...)` and refreshes every `5000 ms` (`setInterval(load, 5000)`).
- Renders 4 stat cards (Total Questions, Cache Hit Rate, Flagged Answers, Power Mode + live OS battery telemetry), plus 3 tables: **Per-Student Progress**, **Chapter Activity**, and **Recent Student Questions**.
- `flag(id)` sends `POST /api/flag` with `{log_id: id}` and reloads the dashboard.
- `setPower(mode)` sends `POST /api/power` with `{mode}` (`normal` or `battery`) and reloads.
