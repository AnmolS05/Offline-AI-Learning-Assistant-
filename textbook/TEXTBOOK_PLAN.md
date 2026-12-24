# TEXTBOOK_PLAN.md — Offline AI Tutor: The Ultimate Zero-to-Engineer Textbook

## 1. Mission & Audience

- **Audience**: A curious 10th-standard (15-year-old) student with zero prior coding, math-formula, networking, or AI knowledge.
- **Destination**: Complete, independent engineering mastery — able to explain, debug, modify, benchmark, rebuild from an empty folder, and defend the entire Offline AI Tutor project in a technical interview.
- **Pedagogical Style**: Visual-first, short-scene "Reels-style" storytelling, 10-stage learning progression (Curiosity → Intuition → Visualization → Technical Understanding → Mathematics → Mini Implementation → Code Execution → Real Project Connection → Engineering Reasoning → Active Recall), and 3-layer explanations (Level 1: 15-year-old, Level 2: CS student, Level 3: Interview-ready engineer).

## 2. Deliverable Directory Structure

```text
TEXTBOOK.md                     # Assembled complete master textbook (root)
textbook/
├── TEXTBOOK_PLAN.md            # This file
├── COVERAGE_MATRIX.md          # File/function/algorithm/benchmark -> chapter mapping
├── PROGRESS.md                 # Persistent authoring state tracker
├── parts/                      # Individual numbered part Markdown files
│   ├── part_01_big_picture.md
│   ├── part_02_cs_fundamentals.md
│   ├── part_03_programming_from_zero.md
│   ├── part_04_mathematics.md
│   ├── part_05_ai_from_zero.md
│   ├── part_06_science_corpus.md
│   ├── part_07_tokenization.md
│   ├── part_08_training_tiny_model.md
│   ├── part_09_native_llama2c.md
│   ├── part_10_cpu_quantization.md
│   ├── part_11_retrieval_grounded.md
│   ├── part_12_backend_server.md
│   ├── part_13_networking_concurrency.md
│   ├── part_14_sqlite_caching.md
│   ├── part_15_battery_computing.md
│   ├── part_16_frontend_ui.md
│   ├── part_17_system_integration.md
│   ├── part_18_testing_benchmarking.md
│   ├── part_19_rebuild_from_scratch.md
│   └── part_20_interview_mastery.md
├── assets/
│   ├── diagrams/               # Custom offline SVG diagrams
│   ├── screenshots/            # Application screenshots
│   ├── illustrations/          # Visual metaphors & storyboards
│   └── charts/                 # Benchmark charts (SVG/PNG)
├── exercises/                  # Chapter exercises (Beginner / Intermediate / Advanced)
└── solutions/                  # Hints and complete solutions (separate from questions)
```

## 3. Curriculum & Dependency Graph

| Part | Title | Prerequisites | Primary Repository Files Covered | Planned Visuals |
|------|-------|---------------|----------------------------------|-----------------|
| **1** | The Big Picture | None | `README.md`, `.gsd/SPEC.md`, `static/index.html`, `static/teacher.html` | System architecture SVG, Offline vs Cloud comparison, Classroom storyboard, Implemented vs Proposed table |
| **2** | Computer Science Fundamentals | Part 1 | `llama2.c/Makefile`, `benchmarks/toolchain_check.c`, `src/battery_manager.py` | Hardware block diagram, Stack vs Heap, CPU Cores/Threads, Terminal anatomy |
| **3** | Programming From Absolute Zero | Part 2 | All `src/*.py`, `llama2.c/win.c`, `static/*.html` | Variable boxes, Loop storyboard, Function call diagram, Pointer arrows |
| **4** | Mathematics Behind the Project | Part 3 | `src/retrieval.py`, `scripts/quantize_bin_to_q80.py`, `src/battery_manager.py` | Vector arrow plots, Cosine similarity angle, Quantization grid |
| **5** | Artificial Intelligence From Zero | Part 4 | `llama2.c/model.py`, `llama2.c/run.c` | AI/ML/DL Venn, Transformer layer diagram, Self-attention Q/K/V visual |
| **6** | Building the Science Knowledge Base | Part 3 | `src/science_corpus.py`, `data/science_corpus.json`, `data/eval_50_questions.json` | Corpus structure diagram, Metadata schema |
| **7** | Tokenization and SentencePiece | Parts 5–6 | `src/tokenizer_eval.py`, `data/science_spm_*`, `benchmarks/tokenizer_comparison.json` | BPE merge storyboard, 512 vs 1024 vs 32k bar chart |
| **8** | Training the Tiny Science Language Model | Parts 4–7 | `scripts/train_science_model.py`, `benchmarks/science_model_training.json` | Forward/backward loop, Loss curve |
| **9** | Native AI Inference Using `llama2.c` | Parts 2, 3, 5, 8 | `llama2.c/run.c`, `llama2.c/runq.c`, `llama2.c/win.c`, `llama2.c/win.h` | Binary file layout, Python-to-C bridge, `mmap` diagram |
| **10** | CPU Optimization and Quantization | Parts 4, 9 | `scripts/quantize_bin_to_q80.py`, `benchmarks/llama2c_baseline.json` | FP32 vs INT8 bit layout, Thread-scaling chart |
| **11** | Information Retrieval and Grounded Answers | Parts 4, 6 | `src/retrieval.py`, `benchmarks/eval_accuracy.py`, `benchmarks/retrieval_vs_model.json` | TF-IDF pipeline, Tiny model vs Retrieval recall chart |
| **12** | Backend Development | Parts 3, 11 | `src/server.py`, `src/inference_engine.py` | HTTP request/response anatomy, SSE streaming timeline |
| **13** | Networking and Classroom Concurrency | Part 12 | `src/server.py`, `benchmarks/phase3_server_cache.json` | LAN topology, 1/10/30 tablet queue frames |
| **14** | SQLite and Answer Caching | Part 12 | `src/database.py`, `data/tutor.db` | ER schema diagram, Cache Hit vs Miss flow |
| **15** | Battery-Aware Computing | Parts 2, 4, 12 | `src/battery_manager.py`, `benchmarks/bench_battery.py`, `benchmarks/battery_mode.json` | Power profile comparison chart |
| **16** | Frontend Development | Parts 3, 12 | `static/index.html`, `static/teacher.html` | Annotated UI wireframes, DOM update loop |
| **17** | Complete System Integration | Parts 11–16 | Full `src/` + `static/` + `llama2.c/` | End-to-end sequence diagrams |
| **18** | Testing, Evaluation and Benchmarking | Parts 10–17 | `tests/test_all.py`, `tests/test_phase3.py`, `tests/test_phase4.py`, `benchmarks/*` | Test pyramid, Honest measurement matrix |
| **19** | Rebuilding the Entire Project From Scratch | Parts 1–18 | Complete empty-folder reconstruction | Milestone dependency graph |
| **20** | Portfolio, Interview and Engineering Mastery | Parts 1–19 | Whole repository | Mastery checklist & rubric |

## 4. Verification Criteria

Every part is only marked complete after:
1. All referenced source files are re-read and verified against actual code.
2. Every technical claim and benchmark number matches repository JSON files.
3. All diagrams/SVGs exist locally in `textbook/assets/` and render offline.
4. Exercises (Beginner, Intermediate, Advanced) and separate solutions exist.
5. `COVERAGE_MATRIX.md` and `PROGRESS.md` are updated.
