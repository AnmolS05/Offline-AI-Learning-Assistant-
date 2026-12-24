# CHANGELOG.md

## 2026-12-24 12:51+05:30
- **Completed Phase 1 (Native `llama2.c` + Real FP32/INT8 Benchmarks)**: Installed WinLibs MinGW-W64 GCC 16.2.0 via `winget`, verified OpenMP (`max_threads=12`), compiled `llama2.c/run.exe`, `runomp.exe`, and `runq.exe`, re-downloaded exact `stories15M.bin` (`60,816,028` bytes) and `stories42M.bin` (`167,020,572` bytes), wrote `scripts/quantize_bin_to_q80.py` to export `stories15M_q80.bin` (`16.31 MB`, `3.56x`) and `stories42M_q80.bin` (`42.27 MB`, `3.77x`), and recorded 22 real benchmark runs in `benchmarks/llama2c_baseline.json` (`15M` INT8 2T: `359.77 tok/s`; `42M` INT8 4T: `220.10 tok/s`).
- **Files**: `scripts/quantize_bin_to_q80.py`, `benchmarks/toolchain_check.c`, `benchmarks/bench_llama2c.py`, `benchmarks/llama2c_baseline.json`, `.gsd/phases/1/*`, `.gsd/ROADMAP.md`, `.gsd/REQUIREMENTS.md`, `.gsd/STATE.md`, `README.md`, `LEARNING.md`, `CHANGELOG.md`

## 2026-12-24 12:35+05:30
- **Initialized GSD project & cloned `karpathy/llama2.c`**: Created `.gsd/` (`SPEC.md`, `REQUIREMENTS.md`, `ROADMAP.md`, `STATE.md`), downloaded `data/models/stories15M.bin` (43.14 MB), and patched `llama2.c/win.c` and `llama2.c/win.h` for MinGW-W64 GCC 15 (`DWORD` cast and `clock_gettime` guard).
- **Files**: `.gsd/*`, `llama2.c/win.c`, `llama2.c/win.h`

## 2026-12-24 12:40+05:30
- **Implemented Phase 2–4 core modules, UI, benchmarks & tests**: Added Class 6–8 English Science corpus & 50-question eval set, TF-IDF retriever, SentencePiece evaluation, battery manager, SQLite cache + normalization + teacher flagging, `llama2.c` inference wrapper with grounded fallback, offline SSE classroom server (closing SQLite cleanly on shutdown), student & teacher HTML dashboards, benchmark suite, and unit/integration tests.
- **Verification**: `python tests/test_all.py -v` passed (6/6 tests OK); `python benchmarks/bench_suite.py` generated real results in `benchmarks/results.json`.
- **Files**: `src/*`, `static/*`, `benchmarks/bench_suite.py`, `benchmarks/results.json`, `tests/test_all.py`, `data/science_corpus.json`, `data/eval_50_questions.json`, `data/science_spm.*`, `README.md`, `LEARNING.md`, `CHANGELOG.md`
