# CHANGELOG.md

## 2026-12-24 15:02+05:30
- **Completed Parts 2–20 & Assembled Master `TEXTBOOK.md`**: Authored all remaining 19 parts covering CS fundamentals, programming from zero, mathematics, AI/Transformers, corpus creation, SentencePiece tokenization, tiny model training, native `llama2.c` inference, CPU quantization & OpenMP tuning, TF-IDF retrieval, backend server & SSE, classroom concurrency, SQLite caching, battery-aware computing, frontend UI, system integration, testing/benchmarking, empty-folder rebuild roadmap, and interview mastery. Assembled all 20 parts into root `TEXTBOOK.md` (`42,564` bytes) with Table of Contents. No existing application code was modified.
- **Files**: `TEXTBOOK.md`, `textbook/parts/part_02_*.md` through `part_20_*.md`, `textbook/PROGRESS.md`, `CHANGELOG.md`

## 2026-12-24 14:58+05:30
- **Started Zero-to-Engineer Textbook (Stages A–C + Part 1)**: Audited the repository, git history, Python/JS/HTML source files, and benchmark JSONs; created textbook planning, coverage mapping, and progress tracking files; authored Part 1 (*The Big Picture*) with custom offline SVG system architecture diagram, Beginner/Intermediate/Advanced exercises, and separate solutions. No existing application code was modified.
- **Files**: `textbook/TEXTBOOK_PLAN.md`, `textbook/COVERAGE_MATRIX.md`, `textbook/PROGRESS.md`, `textbook/assets/diagrams/part01_system_architecture.svg`, `textbook/parts/part_01_big_picture.md`, `textbook/exercises/part_01_exercises.md`, `textbook/solutions/part_01_solutions.md`, `CHANGELOG.md`

## 2026-12-24 14:15+05:30
- **Completed Phase 4 & Milestone v1.0 (Teacher Dashboard, End-to-End Tests & Final Docs)**: Added per-student progress table and live OS battery telemetry to `static/teacher.html` (100% offline); added `tests/test_phase4.py` end-to-end suite (11/11 total tests passing across all phases); populated `ep-4.pdf` §6 comparison table and §8 resume bullet in `README.md`; finalized `LEARNING.md` and marked all 4 phases / 11 requirements complete.
- **Files**: `static/teacher.html`, `tests/test_phase4.py`, `.gsd/phases/4/*`, `.gsd/ROADMAP.md`, `.gsd/REQUIREMENTS.md`, `.gsd/STATE.md`, `README.md`, `LEARNING.md`, `CHANGELOG.md`

## 2026-12-24 14:15+05:30
- **Completed Phase 3 (Battery Manager, Classroom Server Disconnect & SQLite Cache Validation)**: Added optional `psutil.sensors_battery()` detection to `src/battery_manager.py`; hardened `runq.exe` termination in `src/inference_engine.py`; benchmarked real Normal vs Battery mode (`benchmarks/battery_mode.json`: `313.88` vs `258.86 tok/s`, `140.0` vs `240.0 min` est.); added `tests/test_phase3.py` (9/9 total tests passing); recorded 1/10/30-tablet TTFT and `70.0%` classroom cache hit rate in `benchmarks/phase3_server_cache.json`.
- **Files**: `src/battery_manager.py`, `src/inference_engine.py`, `benchmarks/bench_battery.py`, `benchmarks/battery_mode.json`, `benchmarks/phase3_server_cache.json`, `tests/test_phase3.py`, `.gsd/phases/3/*`, `.gsd/ROADMAP.md`, `.gsd/REQUIREMENTS.md`, `.gsd/STATE.md`, `README.md`, `CHANGELOG.md`

## 2026-12-24 13:45+05:30
- **Completed Phase 2 (Corpus, Real Tokenizer Comparison, Tiny Science Model & Retrieval Eval)**: Expanded Class 6–8 Science corpus to `15,531` chars; compared real `llama2.c/tokenizer.model` (`32k`: `8.88` tok/q) vs custom Science BPE (`512`: `12.54`, `1024`: `9.10`); trained `935K`-param Llama-2 model (`loss: 6.9465 → 3.4381`, `3.579 MB` FP32 → `1.007 MB` INT8 Q8_0, `466.67 tok/s` in `runq.exe`); fixed 0-length BOS/EOS bug in `science_tokenizer.bin`; scored model-alone (`8.33%`) vs retrieval (`93.27%` recall, `86.0%` top-1 chapter).
- **Files**: `src/science_corpus.py`, `src/tokenizer_eval.py`, `scripts/train_science_model.py`, `benchmarks/eval_accuracy.py`, `benchmarks/tokenizer_comparison.json`, `benchmarks/science_model_training.json`, `benchmarks/retrieval_vs_model.json`, `data/science_*`, `.gsd/phases/2/*`, `.gsd/ROADMAP.md`, `.gsd/REQUIREMENTS.md`, `.gsd/STATE.md`, `README.md`, `LEARNING.md`, `CHANGELOG.md`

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
