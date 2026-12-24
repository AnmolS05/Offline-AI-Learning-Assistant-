# LEARNING.md — Engineering Notes & Interview Preparation

## 1. Beginner → Advanced Concepts

1. **Pure-C Transformer Inference (`llama2.c`)**: No PyTorch or CUDA at runtime—just a flat binary checkpoint, `mmap` for zero-copy weight loading, matrix-vector multiplications, RMSNorm, RoPE, Softmax, and OpenMP parallel loops.
2. **INT8 Quantization (`Q8_0` in `runq.c`)**: Quantizing FP32 weights (4 bytes) to INT8 (1 byte) shrinks the checkpoint ~4× and speeds up CPU inference because matmuls are typically **memory-bandwidth bound**.
3. **Memory Mapping (`mmap`)**: The OS maps the checkpoint file into virtual address space and pages weights in on demand. Startup is near-instant and multiple processes share read-only pages.
4. **Domain-Specific Tokenization**: In our real benchmark, a tiny `vocab_size=256` SentencePiece BPE model trained on only 15 paragraphs yielded `19.22` tokens/question vs `9.80` baseline. That teaches a critical ML lesson: **vocabulary size and corpus size must scale together** for compression gains.
5. **Grounded Retrieval (RAG-lite)**: Pairing a tiny local model with a TF-IDF retriever (`src/retrieval.py`) ensures every answer cites an exact Class, Chapter, and Page—preventing confident science hallucinations (`96.0%` top-1 chapter accuracy, `97.0%` keyword recall).
6. **Concurrency, Queuing & SSE Streaming**: `src/server.py` serializes generation via a FIFO queue and lock so a cheap laptop doesn't thrash RAM/CPU when 30 tablets ask simultaneously, while streaming tokens over Server-Sent Events (SSE) and handling client disconnects (`BrokenPipeError`/`ConnectionResetError`).
7. **Question Normalization & SQLite Caching**: `normalize_question()` fixes common typos (e.g., `photosinthesis → photosynthesis`), removes filler words, and sorts terms so repeat questions hit SQLite in milliseconds instead of regenerating.

## 2. Interview Q&A (Based on This Repo)

**Q1: Why does INT8 make CPU inference faster, not just smaller?**
CPU inference is memory-bandwidth bound. Moving 4× less weight data per matrix-vector multiply dramatically reduces cache misses and DRAM traffic, and integer dot products are cheaper than FP32 on modern CPUs.

**Q2: What did `mmap` solve in `llama2.c`?**
Instead of calling `malloc` + `fread` to copy the whole model into RAM, `mmap` lets the OS page weights in lazily from disk and share read-only pages across workers. (On Windows, `llama2.c/win.c` wraps `CreateFileMapping`/`MapViewOfFile`.)

**Q3: Why did our 256-vocab SentencePiece tokenizer use *more* tokens per question?**
With only 15 short paragraphs and `vocab_size=256`, BPE only had 203 merge steps after the 50-character alphabet + special tokens, so rare science words stayed split into short subwords. In production, you train on full textbooks with `vocab_size=4096`.

**Q4: How do you handle 30 tablets asking at once on a single laptop?**
1. Cache hits return immediately from SQLite without touching the inference queue.
2. Cache misses enter a bounded FIFO queue and stream tokens over SSE so students see progress.
3. Mid-stream disconnects are caught and stop generation early.

**Q5: How do you keep a tiny model from giving wrong science?**
Retrieve the textbook paragraph first, cite the exact grade/chapter/page, evaluate on a fixed 50-question dataset, and let the teacher flag wrong answers in the dashboard (which invalidates the cache entry).

## 3. Real Thread-Tuning Insights (Phase 1 Measurements)

On our Intel i5-11400H (6 physical cores / 12 logical threads), `benchmarks/llama2c_baseline.json` proved three classic OS/performance rules:
1. **SIMD (`-march=native`) beats naive compilation**: Even at `OMP_NUM_THREADS=1`, `runomp.exe` (`261.86 tok/s` on 15M, `97.62` on 42M) outperformed `run.exe` (`204.51` / `75.01`).
2. **Hyperthreads hurt small matmuls**: `OMP_NUM_THREADS=12` dropped `15M` INT8 from **`359.77 tok/s` (2T)** down to **`195.08 tok/s` (12T)** and `42M` INT8 from **`220.10 tok/s` (4T)** down to **`157.57 tok/s` (12T)** due to OpenMP barrier overhead and cache contention.
3. **INT8 Q8_0 saves both RAM and bandwidth**: `stories42M_q80.bin` shrank from `159.28 MB` → `42.27 MB` (`3.77×`), lowered peak RAM from `169.53 MB` → `115.01 MB`, and ran **`2.93×` faster** than `run.exe`.

## 4. Phase 2 Insights: Tokenizer Scaling, `fread` Gotcha & Why Retrieval Wins

- **Domain tokenizer scaling**: On 15.5 KB of Class 6–8 Science text, moving from `256` → `512` → `1024` BPE vocab dropped avg tokens/question from `19.22` → `12.54` → **`9.10`** — nearly matching Llama 2's `32,000`-token vocab (`8.88`) with a **31.25× smaller** embedding table!
- **Real C debugging catch**: Exporting empty strings `""` for `<s>` / `</s>` in `science_tokenizer.bin` caused `runq.c` line 525 (`fread(t->vocab[i], len, 1, file) != 1`) to exit with `failed read` because `fread(ptr, 0, 1, file)` returns `0` on MinGW. Keeping `"<s>"` and `"</s>"` fixed it immediately.
- **Why RAG-lite is non-negotiable on tiny models**: Our 935K-param model alone scored **`8.33%`** keyword recall on 50 questions, while TF-IDF retrieval + source citation hit **`93.27%`** keyword recall (`86.0%` exact chapter top-1).

## 5. Phase 4 Notes: Teacher Dashboard & Zero-Dependency Web Stack

- **Three SQLite tables (`src/database.py`)**: `answer_cache` (normalized key → answer + citation + hit counter + flag), `student_logs` (per-student audit trail + cache hit + latency), and `quiz_results` (chapter quiz scores).
- **Offline Teacher Dashboard (`static/teacher.html`)**: Uses zero external scripts, fonts, or CDNs so it loads instantaneously over a local laptop Wi-Fi hotspot with zero internet. Shows per-student progress, chapter activity, cache hit rate, live OS battery telemetry, power mode toggles, and one-click answer flagging (which invalidates the bad cache entry immediately).
