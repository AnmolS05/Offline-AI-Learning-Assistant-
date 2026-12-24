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

Host: Windows, Intel i5-11400H (6 cores / 12 threads), 15.73 GB RAM, Python 3.12.7, WinLibs MinGW-W64 GCC 16.2.0.

### Native `llama2.c` Inference (128 steps, `-t 0.0`, `"Once upon a time"`)

| Model | Engine | File Size | Best Threads | Peak `tok/s` | `12T` (HT) | Peak RAM | Speedup vs `run.exe` |
|-------|--------|-----------|--------------|--------------|------------|----------|----------------------|
| `stories15M` | `run.exe` (FP32) | 58.00 MB | 1T | 204.51 | — | 65.44 MB | 1.00× |
| `stories15M` | `runomp.exe` (FP32 + OpenMP + AVX2) | 58.00 MB | 2T | 291.28 | 196.29 | 65.66 MB | 1.42× |
| `stories15M` | `runq.exe` (INT8 Q8_0 + OpenMP) | 16.31 MB | 2T | **359.77** | 195.08 | 59.30 MB | **1.76×** |
| `stories42M` | `run.exe` (FP32) | 159.28 MB | 1T | 75.01 | — | 169.17 MB | 1.00× |
| `stories42M` | `runomp.exe` (FP32 + OpenMP + AVX2) | 159.28 MB | 4T | 131.06 | 116.51 | 169.53 MB | 1.75× |
| `stories42M` | `runq.exe` (INT8 Q8_0 + OpenMP) | 42.27 MB | 4T | **220.10** | 157.57 | 115.01 MB | **2.93×** |

### Retrieval, Tokenizer, Tiny Science Model & Classroom Server

- **Tokenizer (`llama2.c/tokenizer.model` 32k vs custom Science BPE)**:
  - Default Llama 2 (`32,000` vocab): `8.88` avg tokens/question | `27.88` avg tokens/sentence
  - Custom Science BPE (`512` vocab): `12.54` avg tokens/question | `45.59` avg tokens/sentence
  - Custom Science BPE (`1024` vocab): **`9.10`** avg tokens/question (**31.25× smaller** vocab table, only `2.48%` behind 32k) | `34.03` avg tokens/sentence
- **Tiny Science Model (`scripts/train_science_model.py`, 935,040 params)**:
  - Loss: `6.9465 → 3.4381` in `10.28 s` (120 steps, 5,169 tokens)
  - Checkpoints: `3.579 MB` (FP32) → `1.007 MB` (INT8 `Q8_0`, **3.55× smaller**, max error `0.000933`)
  - Native `runq.exe` throughput: **`466.67 tok/s`**
- **Accuracy on 50 Class 6–8 Science Questions (`benchmarks/retrieval_vs_model.json`)**:
  - Model alone (`runq.exe` + `science_tiny_q80.bin`): **`8.33%`** avg keyword recall
  - Model + textbook retrieval (TF-IDF + citation): **`86.0%`** exact chapter top-1 match, **`93.27%`** avg keyword recall
- **Battery Manager (`benchmarks/battery_mode.json`, `runq.exe` on `stories15M_q80.bin`, 42 Wh analytical estimate)**:
  - Normal mode (`6T`, `192` tokens, `18.0 W` est.): **`313.88 tok/s`**, `140.0 min` (`3.11` 45-min classes)
  - Battery mode (`2T`, `96` tokens, `10.5 W` est.): **`258.86 tok/s`**, **`240.0 min`** (`5.33` 45-min classes)
- **Concurrency TTFT & Cache Hit Rate (`benchmarks/phase3_server_cache.json`, simulated localhost tablets)**:
  - `1` tablet: uncached `229.90 ms` | cached **`5.12 ms`** (**44.9× faster**)
  - `10` tablets: uncached avg `76.99 ms` (max `145.83 ms`) | cached avg **`37.05 ms`** (max `45.57 ms`)
  - `30` tablets: uncached avg `253.46 ms` (max `645.11 ms`) | cached avg **`225.96 ms`** (max `555.22 ms`)
  - Simulated 30-student session: **`35/50` hits = `70.0%` cache hit rate** (`15` unique entries)

## Resume Bullet (`ep-4.pdf` §8 — Real Verified Numbers)

> Built an offline English-medium Class 6–8 Science AI tutor for rural classrooms extending Andrej Karpathy's `llama2.c` — custom SentencePiece tokenizer (`1024` vocab, `31.25×` smaller than 32k Llama 2 at `9.10` vs `8.88` tok/question), INT8 `Q8_0` inference with OpenMP thread tuning (`359.77 tok/s` 15M @ 2T, `220.10 tok/s` 42M @ 4T, `2.93×` faster than FP32 baseline; `240 min` est. battery mode vs `140 min` normal), a pure-stdlib SSE classroom server serving 30 simulated tablets (`5.12 ms` 1-tablet cached TTFT vs `229.90 ms` uncached), TF-IDF textbook retrieval (`93.27%` keyword recall vs `8.33%` tiny model alone), and a SQLite answer cache (`70.0%` hit rate) with per-student progress & teacher flagging.

## Summary Comparison Table (`ep-4.pdf` §6)

| Metric | Comparison | Result | Measurement Type |
|--------|------------|--------|------------------|
| Tokens/s & Peak RAM (15M) | FP32 `run.exe` vs INT8 `runq.exe` (2T) | `204.51` (`65.44 MB`) vs **`359.77 tok/s`** (`59.30 MB`) | Native C hardware |
| Tokens/s & Peak RAM (42M) | FP32 `run.exe` vs INT8 `runq.exe` (4T) | `75.01` (`169.17 MB`) vs **`220.10 tok/s`** (`115.01 MB`) | Native C hardware |
| Battery minutes (42 Wh) | Normal (6T, 192 tok) vs Battery (2T, 96 tok) | `140.0 min` (`313.88 tok/s`) vs **`240.0 min`** (`258.86 tok/s`) | Native `tok/s` + analytical power |
| Tokens per question | Default Llama 2 (32k) vs Custom Science (1024) | `8.88` vs `9.10` (**31.25× smaller** vocab table) | Real SentencePiece |
| Accuracy on 50 questions | Tiny model alone vs Model + Retrieval | `8.33%` vs **`93.27%`** recall (`86.0%` top-1 chapter) | Real `runq.exe` + TF-IDF |
| Time to first token (1 / 10 / 30 tablets) | Uncached vs Cached | `229.90→5.12 ms` / `76.99→37.05 ms` / `253.46→225.96 ms` | Simulated localhost |
| Classroom cache hit rate | 30-student / 50-question repeat + typo session | **`70.0%`** (`35/50` hits, `15` unique entries) | Real SQLite DB |

## Known Limitations

- Battery minutes are analytical estimates (`battery_wh / watts * 60`), not physical discharge measurements.
- The classroom server falls back to `retrieval-grounded-fallback` if `llama2.c` binaries are absent; when `runq.exe` and `data/models/stories15M.bin` are present, `src/inference_engine.py` invokes the native C engine directly.

## Attribution & License

- `llama2.c` is copyright Andrej Karpathy under the MIT License (`llama2.c/LICENSE`).
- All Class 6–8 Science passages and questions in `src/science_corpus.py` are original summaries authored for this project.
