---
phase: 1
plan: 2
wave: 2
depends_on: [1]
---

# Plan 1.2: 42M Model, INT8 Export & Real Baseline Benchmarks

## Objective
Download `stories42M.bin`, obtain/export INT8 Q8_0 quantized checkpoints (version 2 format for `runq`), run reproducible FP32 vs INT8 and `OMP_NUM_THREADS` sweep benchmarks (tokens/s and peak RAM), and record only real measured numbers in the repository.

## Context
- `.gsd/SPEC.md`
- `.gsd/ROADMAP.md`
- `llama2.c/export.py`
- `llama2.c/runq.c`
- `data/models/stories15M.bin`
- `benchmarks/bench_suite.py`

## Tasks

<task type="auto">
  <name>Download stories42M.bin and prepare INT8 Q8_0 checkpoints</name>
  <files>data/models/stories15M.bin, data/models/stories42M.bin, data/models/stories15M_q80.bin, data/models/stories42M_q80.bin</files>
  <action>
    Download `stories42M.bin` from `https://huggingface.co/karpathy/tinyllamas/resolve/main/stories42M.bin` into `data/models/`.
    Check file size (~160 MB). For INT8 `Q8_0` checkpoints used by `runq`, fetch the corresponding `.pt` weights (`stories15M.pt`, `stories42M.pt`) and convert with `python llama2.c/export.py <out.bin> --version 2 --checkpoint <in.pt>` (or check if pre-quantized binaries exist). Verify quantized checkpoint sizes are ~4x smaller than FP32.
  </action>
  <verify>All four files exist in `data/models/` with non-zero sizes, and `q80` files are strictly smaller than FP32 counterparts by >3x.</verify>
  <done>15M and 42M checkpoints available in both FP32 and INT8 Q8_0 formats.</done>
</task>

<task type="auto">
  <name>Create and execute reproducible llama2.c benchmark script</name>
  <files>benchmarks/bench_llama2c.py, benchmarks/llama2c_baseline.json</files>
  <action>
    Create `benchmarks/bench_llama2c.py` to execute real inference runs across:
    - Models: `15M` and `42M`
    - Modes: FP32 single-thread (`run`), FP32 OpenMP (`runomp`), INT8 Q8_0 OpenMP (`runq`)
    - Thread sweep: `OMP_NUM_THREADS` in `[1, 2, 4, 6, 12]` (physical cores = 6, logical = 12)
    - Fixed prompt: `"Once upon a time"`, `-n 128`, `-t 0.0`
    Parse actual `achieved tok/s` from stderr and measure peak resident memory (WorkingSet64 / RSS via `psutil` or OS API). Never fabricate or interpolate missing runs—mark any failed case explicitly with its error message. Write results to `benchmarks/llama2c_baseline.json`.
  </action>
  <verify>`python benchmarks/bench_llama2c.py` exits 0, produces `benchmarks/llama2c_baseline.json`, and every recorded run has numeric `tok_per_s > 0` and `peak_ram_mb > 0`.</verify>
  <done>Real FP32 vs INT8 and thread-tuning baseline measurements saved to JSON.</done>
</task>

<task type="auto">
  <name>Update docs and GSD state with measured Phase 1 numbers</name>
  <files>README.md, LEARNING.md, CHANGELOG.md, .gsd/STATE.md, .gsd/ROADMAP.md</files>
  <action>
    Update `README.md` benchmark tables with the actual measured `tokens/s`, peak RAM (MB), and checkpoint sizes (MB) for 15M/42M FP32 vs INT8. Add a short section in `LEARNING.md` explaining the measured thread-scaling curve (e.g. why tuning `OMP_NUM_THREADS` to physical cores often beats hyperthreads). Record changes in `CHANGELOG.md` and mark Phase 1 complete in `.gsd/ROADMAP.md` and `.gsd/STATE.md`.
  </action>
  <verify>Check that `README.md` numbers match `benchmarks/llama2c_baseline.json` verbatim with zero placeholder `__` values.</verify>
  <done>Documentation and GSD tracking accurately reflect verified Phase 1 benchmark results.</done>
</task>

## Success Criteria
- [ ] `stories15M` and `stories42M` exist in FP32 and INT8 Q8_0 formats.
- [ ] `benchmarks/llama2c_baseline.json` contains real measured `tok/s` and peak RAM across thread counts.
- [ ] `README.md`, `LEARNING.md`, and `CHANGELOG.md` updated with exact measured data.
