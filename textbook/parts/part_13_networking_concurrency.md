# PART 13 — Networking and Classroom Concurrency

## Chapter 13.1 — How 30 Tablets Share One Laptop
- Tablets connect to the laptop's **local Wi-Fi hotspot** (LAN — no internet).
- `ThreadingHTTPServer` spawns a thread per incoming HTTP request.
- Inside `ClassroomServerState`:
  - **Cache hits** bypass the queue completely and return immediately from SQLite.
  - **Cache misses** enter a bounded FIFO `queue.Queue(maxsize=64)` and acquire `self._inference_lock` so the CPU never thrashes by running 30 models at once.
  - If a student closes their tab mid-stream, `_emit()` catches `(BrokenPipeError, ConnectionResetError, OSError)` and returns `False`, stopping generation immediately.

## Chapter 13.2 — Real Concurrency Benchmarks (`benchmarks/phase3_server_cache.json`)
*(Measured with **simulated localhost clients**, not 30 physical Wi-Fi tablets.)*

| Simulated Tablets | Uncached TTFT | Cached TTFT |
|-------------------|---------------|-------------|
| `1` | `229.90 ms` | **`5.12 ms`** (**44.9× faster**) |
| `10` | avg `76.99 ms` (max `145.83 ms`) | avg **`37.05 ms`** (max `45.57 ms`) |
| `30` | avg `253.46 ms` (max `645.11 ms`) | avg **`225.96 ms`** (max `555.22 ms`) |

- Simulated 30-student / 50-question repeat+typo session: **`35/50` hits = `70.0%` cache hit rate** (`15` unique entries).
