# COVERAGE_MATRIX.md — Repository-to-Textbook Coverage Tracker

Status legend: `planned` | `drafted` | `reviewed` | `verified`

## 1. Project-Owned Source Files (`src/` & `scripts/`)

| File | Key Classes / Functions | Primary Part | Status |
|------|-------------------------|--------------|--------|
| `src/science_corpus.py` | `CORPUS`, `EVAL_QUESTIONS`, `save_datasets` | Part 6 | planned |
| `src/retrieval.py` | `STOPWORDS`, `tokenize_text`, `TextbookRetriever` (`_vectorize`, `_cosine`, `retrieve`, `format_citation`) | Part 11 | planned |
| `src/tokenizer_eval.py` | `_split_sentences`, `evaluate_tokenizers` | Part 7 | planned |
| `src/battery_manager.py` | `PowerProfile`, `BatteryManager` (`detect_power_state`, `set_mode`, `get_profile`, `estimate_battery_minutes`, `status`) | Part 15 | planned |
| `src/database.py` | `COMMON_TYPOS`, `FILLER_WORDS`, `normalize_question`, `TutorDatabase` (`_init_schema`, `get_cached_answer`, `store_answer`, `log_student_question`, `log_quiz_result`, `flag_answer`, `get_dashboard_stats`, `close`) | Part 14 | planned |
| `src/inference_engine.py` | `InferenceEngine` (`_select_backend`, `engine_mode`, `stream_answer`) | Part 12 | planned |
| `src/server.py` | `ClassroomServerState`, `make_handler`, `ClassroomHandler` (`do_GET`, `do_POST`, `_handle_sse_question`), `create_server` | Parts 12, 13 | planned |
| `scripts/train_science_model.py` | `export_tokenizer_bin`, `build_training_tokens`, `train_and_export` | Part 8 | planned |
| `scripts/quantize_bin_to_q80.py` | `quantize_q80`, `convert_v0_to_v2` | Part 10 | planned |

## 2. Frontend Files (`static/`)

| File | Key Features | Primary Part | Status |
|------|--------------|--------------|--------|
| `static/index.html` | Student ID input, question textarea, `askTutor()`, SSE `EventSource` (`meta`/`token`/`done`/`error`) | Parts 1, 16 | drafted (Part 1 overview) |
| `static/teacher.html` | Power toggles, live OS battery telemetry, stats cards, per-student table, chapter table, recent questions, `flag()` | Parts 1, 16 | drafted (Part 1 overview) |

## 3. Upstream Native Engine & Project Patches (`llama2.c/`)

| File | Ownership | Primary Part | Status |
|------|-----------|--------------|--------|
| `llama2.c/run.c` | Upstream `karpathy/llama2.c` (MIT) | Part 9 | planned |
| `llama2.c/runq.c` | Upstream `karpathy/llama2.c` (MIT) | Parts 9, 10 | planned |
| `llama2.c/model.py` | Upstream `karpathy/llama2.c` (MIT) | Parts 5, 8 | planned |
| `llama2.c/export.py` | Upstream `karpathy/llama2.c` (MIT) | Part 8 | planned |
| `llama2.c/win.c` & `win.h` | Upstream + project MinGW-W64 GCC 15 patch (`DWORD` cast, `clock_gettime` guard) | Part 9 | planned |

## 4. Tests & Benchmarks

| File | Purpose | Primary Part | Status |
|------|---------|--------------|--------|
| `tests/test_all.py` | Unit & integration tests | Part 18 | planned |
| `tests/test_phase3.py` | Battery, disconnect & cache tests | Part 18 | planned |
| `tests/test_phase4.py` | End-to-end teacher dashboard tests | Part 18 | planned |
| `benchmarks/bench_llama2c.py` | Native FP32/INT8 thread sweep | Parts 10, 18 | planned |
| `benchmarks/bench_battery.py` | Normal vs Battery mode benchmark | Parts 15, 18 | planned |
| `benchmarks/bench_suite.py` | Tokenizer, retrieval & concurrency suite | Parts 7, 13, 18 | planned |
| `benchmarks/eval_accuracy.py` | Model alone vs Retrieval on 50 questions | Parts 11, 18 | planned |
| `benchmarks/toolchain_check.c` | OpenMP / MinGW sanity check | Part 2 | planned |

## 5. Data & Benchmark Artifacts

| Artifact | Purpose | Primary Part | Status |
|----------|---------|--------------|--------|
| `data/science_corpus.json` & `.txt` | 15 Class 6–8 Science passages | Part 6 | planned |
| `data/eval_50_questions.json` | 50 evaluation questions | Part 6 | planned |
| `data/science_spm_512.*`, `data/science_spm_1024.*` | Custom SentencePiece BPE models | Part 7 | planned |
| `data/science_tokenizer.bin` | Binary tokenizer for `llama2.c` | Parts 7, 8 | planned |
| `data/models/science_tiny.*` | Trained 935K-param science model (PT/FP32/Q8_0) | Part 8 | planned |
| `data/models/stories15M*.bin`, `stories42M*.bin` | Baseline benchmark models | Part 10 | planned |
| `data/tutor.db` | SQLite cache & student logs | Part 14 | planned |
| `benchmarks/*.json` | Recorded real benchmark outputs | Parts 7, 8, 10, 11, 13, 15, 18 | planned |
