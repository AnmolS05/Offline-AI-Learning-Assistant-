# PART 9 — Native AI Inference Using `llama2.c`

## Chapter 9.1 — Upstream vs Project-Specific Code
- **Upstream (`karpathy/llama2.c`, MIT License)**: `run.c` (FP32), `runq.c` (INT8 Q8_0), `model.py`, `export.py`.
- **Project-specific patches**: `llama2.c/win.c` and `llama2.c/win.h` patched for **MinGW-W64 GCC 15/16** compatibility (`DWORD` cast and `clock_gettime` guard).
- **Project-owned Python wrapper**: `src/inference_engine.py` spawns `runq.exe` / `runomp.exe` / `run.exe` as a subprocess, passes `OMP_NUM_THREADS`, streams `stdout` in 16-char chunks, and safely terminates the process in a `finally:` block if the student disconnects.

## Chapter 9.2 — How `run.c` / `runq.c` Executes
1. **Open & `mmap`** the `.bin` checkpoint file (zero-copy loading via Windows `CreateFileMapping`/`MapViewOfFile` in `win.c`).
2. **Read header** (model dimensions, `vocab_size`, `group_size`, `shared_classifier`).
3. **Load tokenizer** (`tokenizer.bin` or `science_tokenizer.bin`).
4. **Autoregressive loop**: For each step, run `forward()` (RMSNorm → QKV Attention with RoPE → FFN → Softmax) to pick the next token and print it to `stdout`.

## Chapter 9.3 — Windows Build Commands
Compiled with WinLibs MinGW-W64 GCC 16.2.0 (`benchmarks/toolchain_check.c` verifies OpenMP `max_threads=12`), producing:
- `llama2.c/run.exe` (FP32, 1 thread)
- `llama2.c/runomp.exe` (FP32 + OpenMP + AVX2)
- `llama2.c/runq.exe` (INT8 `Q8_0` + OpenMP + AVX2)
