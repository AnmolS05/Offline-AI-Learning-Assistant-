# SPEC.md — Offline AI Tutor for Rural Schools (Class 6–8 English Science)

> **Status**: `FINALIZED`
> **Source of Truth**: `ep-4.pdf` ("Projects That Get You Hired · #04"), modified to use **English-medium Class 6–8 Science** instead of Kannada.

## Vision
Build a completely offline, CPU-only AI tutor extending Andrej Karpathy's `llama2.c` that runs on a low-cost laptop without internet or GPU, serves up to 30 concurrent student devices over a local Wi-Fi hotspot, grounds answers in openly licensed Class 6–8 English Science content with source references, caches repeated questions in SQLite, manages battery/thread budgets, and gives teachers a per-student progress dashboard.

## Goals
1. Extend `llama2.c` (preserving its MIT license and pure-C inference engine) for FP32 (`run.c`) and INT8 (`runq.c`) CPU inference with `mmap` and OpenMP thread tuning.
2. Benchmark 15M and 42M TinyStories models (FP32 vs INT8, default vs tuned threads) and establish a fixed 50-question Class 6–8 English Science evaluation dataset.
3. Train a custom domain-specific English SentencePiece tokenizer and compare tokens-per-sentence against the default Llama 2 tokenizer.
4. Train/prepare a small syllabus-specific English Science model and implement lightweight textbook retrieval with source references (comparing model-alone vs model + retrieval).
5. Implement battery-aware inference (configurable thread count and max answer length based on power mode).
6. Build an offline classroom HTTP server with request queuing, Server-Sent Events (SSE) token streaming, and graceful client disconnection handling.
7. Implement SQLite answer caching with question normalization (spelling, punctuation, word order) and per-student progress tracking + teacher flagging.
8. Build a minimal, clean Teacher Dashboard showing student progress by chapter, cache hit rate, recent questions, and answer flagging.
9. Document everything thoroughly in `README.md`, `LEARNING.md`, and `CHANGELOG.md` with honest, reproducible benchmarks.

## Non-Goals (Out of Scope)
- Cloud APIs, external LLM providers, Ollama, or `llama.cpp` as inference replacements.
- Kannada language support (explicitly replaced with English-medium Class 6–8 Science).
- Heavy web frameworks, Docker, or unnecessary dependencies (following minimal/Ponytail principles).
- Fabricated benchmark numbers; all hardware metrics distinguish actual measurements from simulations.

## Users
- **Students (Class 6–8)**: Ask science questions from local tablets/phones over classroom Wi-Fi and receive streamed, grounded answers.
- **Teacher**: Monitors student questions, chapter-level progress, cache hit rate, and flags incorrect answers via the Teacher Dashboard.
- **Portfolio Reviewer / Interviewer**: Inspects architecture, benchmarks, C inference code, and `LEARNING.md`.

## Constraints
- Pure C (`run.c`, `runq.c`) compiled with MinGW-W64 `gcc` (with OpenMP `-fopenmp` and Windows `mmap` shim).
- Python 3.12 stdlib + minimal required packages (`sentencepiece`, `torch`, `numpy`).
- Single-machine local execution; no internet required at runtime.
- Preserve `llama2.c` MIT license and attribution.

## Success Criteria
- [ ] `run.c` (FP32) and `runq.c` (INT8) compile and run on Windows with OpenMP.
- [ ] Benchmarks recorded for 15M & 42M models (FP32 vs INT8, thread counts, tokens/s, peak RAM).
- [ ] 50-question Class 6–8 English Science evaluation dataset created.
- [ ] Custom SentencePiece tokenizer trained and compared (tokens/sentence vs Llama 2 tokenizer).
- [ ] Textbook retrieval with source references implemented and compared against model-alone.
- [ ] Battery-aware mode adjusts thread count and max tokens per power state.
- [ ] Offline classroom server handles 1, 10, and 30 concurrent simulated clients with queue + SSE streaming + disconnect handling.
- [ ] SQLite cache normalizes questions, tracks hit rate, and stores per-student progress & teacher flags.
- [ ] Teacher dashboard serves live data from SQLite.
- [ ] `README.md` and `LEARNING.md` are complete and accurate.
