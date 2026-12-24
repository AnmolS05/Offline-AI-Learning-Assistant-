# Plan 1.1 Summary — C Toolchain Recovery & Native `llama2.c` Compilation

- **Status**: Complete
- **Compiler**: WinLibs MinGW-W64 `gcc.exe 16.2.0` (`x86_64-msvcrt-posix-seh`, r3) installed via `winget` (`BrechtSanders.WinLibs.POSIX.MSVCRT`).
- **OpenMP Check**: `benchmarks/toolchain_check.c` → `OpenMP OK: max_threads=12 checksum=21097.46`.
- **Compiled Binaries** (`llama2.c/`):
  - `run.exe` (`177,291` bytes) — FP32 single-thread
  - `runomp.exe` (`178,084` bytes) — FP32 OpenMP (`-march=native -fopenmp`)
  - `runq.exe` (`181,828` bytes) — INT8 Q8_0 OpenMP (`-march=native -fopenmp`)
- **Smoke Test (`stories15M`, `-t 0.0 -n 64`)**:
  - `run.exe`: `219.51 tok/s` (coherent)
  - `runomp.exe`: `215.02 tok/s` (identical greedy output)
  - `runq.exe`: `255.06 tok/s` (coherent)
