# ROADMAP.md

> **Current Phase**: Phase 1 — Reference Repo & Baseline Benchmarks
> **Milestone**: v1.0

## Must-Haves (from SPEC)
- [ ] Pure-C `llama2.c` inference (FP32 + INT8 + `mmap` + OpenMP)
- [ ] Real measured benchmarks (no fabricated numbers)
- [ ] 50-question English Class 6–8 Science dataset
- [ ] Custom SentencePiece tokenizer comparison
- [ ] Textbook retrieval with source references
- [ ] Battery-aware inference manager
- [ ] Offline classroom server (queue + SSE streaming + disconnect handling)
- [ ] SQLite answer cache + per-student progress + teacher dashboard
- [ ] `README.md` and `LEARNING.md`

## Phases

### Phase 1: Reference Repo & Baseline Benchmarks
**Status**: ⬜ Not Started
**Objective**: Clone `karpathy/llama2.c`, compile `run.c` (FP32) and `runq.c` (INT8) with OpenMP, download 15M/42M models, and record real baseline benchmarks.
**Requirements**: REQ-01, REQ-02, REQ-06

### Phase 2: Science Dataset, Custom Tokenizer & Retrieval
**Status**: ⬜ Not Started
**Objective**: Create the 50-question Class 6–8 English Science eval set and openly authored science corpus, train a custom SentencePiece tokenizer and compare against the default Llama 2 tokenizer, and implement textbook retrieval with source citations.
**Requirements**: REQ-03, REQ-04, REQ-05

### Phase 3: Battery Manager, Classroom Server & SQLite Cache
**Status**: ⬜ Not Started
**Objective**: Implement battery-aware inference controls, offline classroom HTTP server with request queuing + SSE streaming + disconnect handling, SQLite answer cache with question normalization, and per-student progress tracking.
**Requirements**: REQ-07, REQ-08, REQ-09

### Phase 4: Teacher Dashboard, Concurrency Benchmarks & Documentation
**Status**: ⬜ Not Started
**Objective**: Build the teacher dashboard UI, run 1/10/30 concurrent client benchmarks (cached vs uncached, queued vs sequential), run automated tests, and finalize `README.md`, `LEARNING.md`, and `CHANGELOG.md`.
**Requirements**: REQ-10, REQ-11
