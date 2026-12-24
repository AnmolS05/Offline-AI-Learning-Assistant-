# Offline AI Tutor for Rural Schools (Class 6–8 English Science)

An offline, CPU-only classroom AI tutor built from `ep-4.pdf` (*Projects That Get You Hired · #04*), adapted from Kannada to **English-medium Class 6–8 Science**.

## Architecture

```
Class 6-8 Science Corpus -> SentencePiece Tokenizer -> llama2.c (FP32/INT8 + mmap + OpenMP)
                                                              |
30 Tablets (Local Wi-Fi) <-- SSE Streaming + Queue <-- Offline HTTP Server <-- Battery Manager
                                                              |
                                                        SQLite Cache --> Teacher Dashboard
```

## Key Components

| Path | Purpose |
|------|---------|
| `llama2.c/` | Upstream `karpathy/llama2.c` (MIT License), patched in `win.c`/`win.h` for MinGW-W64 GCC 15 compatibility |
| `src/science_corpus.py` | 15 openly authored Class 6–8 English Science passages + 50-question evaluation set |
| `src/retrieval.py` | Pure-Python TF-IDF cosine-similarity retriever with Grade/Chapter/Page citations |
| `src/tokenizer_eval.py` | SentencePiece BPE trainer & comparison against a baseline Llama-like tokenizer |
| `src/battery_manager.py` | Normal vs Battery power profiles (`OMP_NUM_THREADS`, `max_tokens`, runtime estimator) |
| `src/database.py` | Thread-safe SQLite answer cache, question normalization, per-student logs, teacher flags |
| `src/inference_engine.py` | Wrapper invoking `runq.exe`/`runomp.exe` when linked, with grounded retrieval fallback |
| `src/server.py` | Stdlib `ThreadingHTTPServer` with FIFO queue, SSE streaming, disconnect handling, and API |
| `static/index.html` | Offline student tutor UI (zero external dependencies) |
| `static/teacher.html` | Teacher dashboard (chapter activity, cache hit rate, power mode toggle, flagging) |
| `benchmarks/bench_suite.py` | Reproducible tokenizer, retrieval, battery, and 1/10/30-tablet concurrency benchmark |
| `tests/test_all.py` | Automated unit and integration tests |

## Quick Start

```powershell
# Run automated tests
python tests/test_all.py -v

# Run benchmarks and generate data/ + benchmarks/results.json
python benchmarks/bench_suite.py

# Start the offline classroom server
python -m src.server
# Student UI: http://127.0.0.1:8080/
# Teacher UI: http://127.0.0.1:8080/teacher
```

## Actual Benchmarks (Honest Host Measurements)

Host: Windows, Intel i5-11400H (6 cores / 12 threads), 15.73 GB RAM, Python 3.12.7.

- **Retrieval (50 Class 6–8 Science questions)**: `96.0%` top-1 exact chapter match, `97.0%` average keyword recall.
- **Tokenizer (`sentencepiece-bpe-256` on 15 passages)**: `19.22` avg tokens/question vs `9.80` baseline (small vocab trained on a tiny corpus splits words into smaller pieces; scaling the corpus + vocab size to 4096 reverses this).
- **Battery Manager (42 Wh analytical estimate)**: Normal mode (`6T`, `192` tokens, `18 W`) = `140.0 min` vs Battery mode (`2T`, `96` tokens, `10.5 W`) = `240.0 min`.
- **Concurrency TTFT (simulated localhost tablets, `retrieval-grounded-fallback`)**:
  - `1` tablet: uncached `212.84 ms` | cached `17.90 ms`
  - `10` tablets: uncached avg `74.08 ms` (max `504.06 ms`) | cached avg `128.27 ms` (max `521.04 ms`)
  - `30` tablets: uncached avg `186.61 ms` (max `550.58 ms`) | cached avg `179.23 ms` (max `530.95 ms`)

## Known Limitations

- The local WinLibs MinGW-W64 toolchain in this environment is missing `ld.exe` and `libmsvcrt.a`, so `run.exe`, `runomp.exe`, and `runq.exe` could not be linked on this host yet (`llama2.c/win.c` and `win.h` are already patched for GCC 15). `stories15M.bin` (43.14 MB) is downloaded in `data/models/`.
- Battery minutes are analytical estimates (`battery_wh / watts * 60`), not physical discharge measurements.

## Attribution & License

- `llama2.c` is copyright Andrej Karpathy under the MIT License (`llama2.c/LICENSE`).
- All Class 6–8 Science passages and questions in `src/science_corpus.py` are original summaries authored for this project.
