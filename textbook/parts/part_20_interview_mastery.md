# PART 20 — Portfolio, Interview and Engineering Mastery

## 30-Second Pitch
> "I built an offline, CPU-only AI Science tutor for rural Class 6–8 classrooms extending Andrej Karpathy's `llama2.c`. It runs on one laptop over local Wi-Fi with zero internet, pairs INT8 `Q8_0` quantized inference with TF-IDF textbook retrieval for citation-backed answers (`93.27%` keyword recall vs `8.33%` tiny model alone), streams over SSE via a pure-stdlib Python server, caches normalized questions in SQLite (`70.0%` hit rate), and includes a teacher dashboard with answer flagging and battery-mode power control."

## Top Technical Interview Questions
1. **Why does INT8 `Q8_0` make CPU inference faster, not just smaller?**
   CPU inference is memory-bandwidth bound. Moving 4× less weight data reduces cache misses and DRAM traffic, delivering **`2.93×`** speedup on `stories42M` (`75.01` → `220.10 tok/s`).
2. **Why did 12 threads perform *worse* than 2–4 threads?**
   On small matrices, Hyper-Threading (`12T` on 6 physical cores) increases OpenMP barrier overhead and cache contention, dropping `15M` INT8 from **`359.77` → `195.08 tok/s`**.
3. **Why did you use TF-IDF retrieval alongside the model?**
   Our 935K-param model alone only scored `8.33%` keyword recall. Grounding with TF-IDF and Grade/Chapter/Page citations jumped recall to `93.27%` (`86.0%` exact chapter top-1).
4. **How do you handle 30 tablets hitting one laptop simultaneously?**
   Cache hits return immediately from SQLite; cache misses serialize through a bounded FIFO queue (`maxsize=64`) with SSE streaming and clean disconnect handling (`BrokenPipeError`/`ConnectionResetError`).
5. **Be honest about your authorship and limitations.**
   Clearly credit `karpathy/llama2.c` (MIT License) for the upstream C engine, explain your project-specific `win.c`/`win.h` patches, state that battery minutes are analytical estimates, and state that 30-tablet tests used simulated localhost clients.

## Final Mastery Assessment
To prove true engineering mastery, try completing these 4 tasks without looking at notes:
1. Draw the full request path from `static/index.html` to `data/tutor.db` and `runq.exe`.
2. Add a new typo rule to `COMMON_TYPOS` in `src/database.py` and verify it hits the cache.
3. Explain why `science_tokenizer.bin` failed when `<s>`/`</s>` were empty strings.
4. Re-run `python tests/test_all.py -v` and interpret the output.
