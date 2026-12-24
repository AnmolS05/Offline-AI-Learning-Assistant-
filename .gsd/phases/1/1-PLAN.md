---
phase: 1
plan: 1
wave: 1
---

# Plan 1.1: C Toolchain Recovery & Native `llama2.c` Compilation

## Objective
Resolve the missing linker/CRT (`ld.exe` / `libmsvcrt.a`) in the local MinGW-W64 toolchain and compile Andrej Karpathy's pure-C `llama2.c` inference engines (`run`, `runomp`, and `runq`) with OpenMP and `mmap` support on this host.

## Context
- `.gsd/SPEC.md`
- `.gsd/ROADMAP.md`
- `llama2.c/run.c`
- `llama2.c/runq.c`
- `llama2.c/win.c`
- `llama2.c/win.h`
- `data/models/stories15M.bin`

## Tasks

<task type="auto">
  <name>Provision or verify a working C + OpenMP toolchain</name>
  <files>benchmarks/toolchain_check.c</files>
  <action>
    Check for a complete C compiler with OpenMP support (WinLibs MinGW-W64 via `winget`, or existing WSL GCC). Avoid modifying files outside the project or the existing broken Downloads folder directly without user consent. Write a tiny temporary OpenMP test program verifying `omp_get_max_threads()` and math linking (`-lm`), compile and run it. Note the exact compiler version and path chosen for reproducibility.
  </action>
  <verify>Compiler compiles and runs an OpenMP test binary reporting exit code 0 and detected thread count > 1 (or explicitly reports exact blocker if offline/permission-restricted).</verify>
  <done>Working C compiler with OpenMP and standard math/CRT libraries is verified and documented.</done>
</task>

<task type="auto">
  <name>Compile FP32 and INT8 llama2.c binaries</name>
  <files>llama2.c/run.c, llama2.c/runq.c, llama2.c/win.c, llama2.c/win.h</files>
  <action>
    Preserve the MIT license and existing `win.c`/`win.h` GCC 15 patches (`DWORD` cast for `VirtualProtect` and `#if !defined(__MINGW32__) && !defined(__MINGW64__)` guard around `clock_gettime`). Compile three binaries in `llama2.c/`:
    1. `run` (or `run.exe`): FP32 single-threaded (`-O3` / `-Ofast`, `-lm`).
    2. `runomp` (or `runomp.exe`): FP32 with OpenMP (`-O3` / `-Ofast -fopenmp -march=native -lm`).
    3. `runq` (or `runq.exe`): INT8 Q8_0 with OpenMP (`-O3` / `-Ofast -fopenmp -march=native -lm`).
    Do not replace the C engine with Python, Ollama, or llama.cpp.
  </action>
  <verify>All three binaries exist in `llama2.c/` and exit with code 0 when compiled with zero linker errors.</verify>
  <done>`run`, `runomp`, and `runq` binaries are built cleanly from upstream `llama2.c`.</done>
</task>

<task type="auto">
  <name>Smoke-test compiled binaries on stories15M.bin</name>
  <files>data/models/stories15M.bin, llama2.c/tokenizer.bin</files>
  <action>
    Run `run` and `runomp` on `data/models/stories15M.bin` with greedy decoding (`-t 0.0 -n 64 -i "Once upon a time"`) and verify that:
    - Both produce coherent English text starting from the prompt.
    - `run` and `runomp` produce identical greedy output tokens (confirming OpenMP parallelization introduces zero numerical drift beyond FP rounding).
    - Capture reported `achieved tok/s` from stderr.
  </action>
  <verify>Both `run` and `runomp` exit 0, emit non-empty generated story text containing "Once upon a time", and print `achieved tok/s:` to stderr.</verify>
  <done>Verified native `llama2.c` inference runs end-to-end on `stories15M.bin`.</done>
</task>

## Success Criteria
- [ ] Working C/OpenMP toolchain verified on this machine.
- [ ] `run`, `runomp`, and `runq` compile cleanly without modifying core transformer math.
- [ ] `stories15M.bin` generates coherent text with reported `achieved tok/s`.
