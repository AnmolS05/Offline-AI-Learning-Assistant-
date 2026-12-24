# CHANGELOG.md

## 2026-12-24 12:35+05:30
- **Initialized GSD project & cloned `karpathy/llama2.c`**: Created `.gsd/` (`SPEC.md`, `REQUIREMENTS.md`, `ROADMAP.md`, `STATE.md`), downloaded `data/models/stories15M.bin` (43.14 MB), and patched `llama2.c/win.c` and `llama2.c/win.h` for MinGW-W64 GCC 15 (`DWORD` cast and `clock_gettime` guard).
- **Files**: `.gsd/*`, `llama2.c/win.c`, `llama2.c/win.h`

## 2026-12-24 12:40+05:30
- **Implemented Phase 2–4 core modules, UI, benchmarks & tests**: Added Class 6–8 English Science corpus & 50-question eval set, TF-IDF retriever, SentencePiece evaluation, battery manager, SQLite cache + normalization + teacher flagging, `llama2.c` inference wrapper with grounded fallback, offline SSE classroom server (closing SQLite cleanly on shutdown), student & teacher HTML dashboards, benchmark suite, and unit/integration tests.
- **Verification**: `python tests/test_all.py -v` passed (6/6 tests OK); `python benchmarks/bench_suite.py` generated real results in `benchmarks/results.json`.
- **Files**: `src/*`, `static/*`, `benchmarks/bench_suite.py`, `benchmarks/results.json`, `tests/test_all.py`, `data/science_corpus.json`, `data/eval_50_questions.json`, `data/science_spm.*`, `README.md`, `LEARNING.md`, `CHANGELOG.md`
