# Plan 1.2 Summary — 42M Model, INT8 Export & Real Baseline Benchmarks

- **Status**: Complete
- **Checkpoints Verified (`data/models/`)**:
  - `stories15M.bin`: `60,816,028` bytes (`58.00 MB`, exact match)
  - `stories42M.bin`: `167,020,572` bytes (`159.28 MB`, exact match)
  - `stories15M_q80.bin`: `16.31 MB` (`3.56x` smaller, `group_size=32`, `max_err=0.002333`)
  - `stories42M_q80.bin`: `42.27 MB` (`3.77x` smaller, `group_size=64`, `max_err=0.004671`)
- **Benchmark Harness**: `benchmarks/bench_llama2c.py` executed 22 real native runs → `benchmarks/llama2c_baseline.json`.
- **Headline Findings (Intel i5-11400H, 6C/12T)**:
  - `15M` INT8 (`runq.exe`, `2T`): **`359.77 tok/s`**, `59.30 MB` RAM (`1.76x` vs `run.exe`)
  - `42M` INT8 (`runq.exe`, `4T`): **`220.10 tok/s`**, `115.01 MB` RAM (`2.93x` vs `run.exe`)
  - Running `12T` (hyperthreads) degraded `15M` INT8 to `195.08 tok/s` and `42M` INT8 to `157.57 tok/s`.
