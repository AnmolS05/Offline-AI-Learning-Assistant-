---
phase: 4
plan: 2
wave: 2
depends_on: [1]
---

# Plan 4.2: Final Portfolio Metrics, Documentation & Milestone Completion

## Objective
Consolidate every real measured benchmark from Phases 1–3 into the final `ep-4.pdf` §6 comparison table and §8 resume bullet inside `README.md`, finalize `LEARNING.md`, run the complete test suite, and close Milestone v1.0 cleanly.

## Context
- `.gsd/SPEC.md`
- `.gsd/ROADMAP.md`
- `benchmarks/llama2c_baseline.json`
- `benchmarks/tokenizer_comparison.json`
- `benchmarks/science_model_training.json`
- `benchmarks/retrieval_vs_model.json`
- `benchmarks/battery_mode.json`
- `benchmarks/phase3_server_cache.json`

## Tasks

<task type="auto">
  <name>Populate final ep-4.pdf summary table and resume bullet in README.md and LEARNING.md</name>
  <files>README.md, LEARNING.md, CHANGELOG.md</files>
  <action>
    Update `README.md` with:
    1. The complete `ep-4.pdf` §6 Metrics Comparison Table populated verbatim from `benchmarks/*.json`.
    2. The completed `ep-4.pdf` §8 Resume Bullet with real numbers (zero `__` placeholders).
    3. Clear distinction between real native C hardware runs (`run.exe`/`runomp.exe`/`runq.exe`), simulated localhost concurrency tests, and analytical battery estimates.
    Append final Phase 4 notes to `LEARNING.md` (covering the Teacher Dashboard & SQLite schema) and record changes in `CHANGELOG.md`.
  </action>
  <verify>Verify `README.md` contains zero `__` placeholder blanks and matches the exact numbers in `benchmarks/*.json`.</verify>
  <done>`README.md`, `LEARNING.md`, and `CHANGELOG.md` are portfolio-ready and 100% factually accurate.</done>
</task>

<task type="auto">
  <name>Run full test suite and finalize Milestone v1.0 state</name>
  <files>.gsd/ROADMAP.md, .gsd/REQUIREMENTS.md, .gsd/STATE.md</files>
  <action>
    Execute `tests/test_all.py`, `tests/test_phase3.py`, and `tests/test_phase4.py`. Confirm zero failures. Mark Phase 4 Complete in `.gsd/ROADMAP.md`, mark `REQ-10` and `REQ-11` Complete in `.gsd/REQUIREMENTS.md`, update `.gsd/STATE.md` to Milestone v1.0 Complete, and commit cleanly.
  </action>
  <verify>All three test files exit with code 0 and `git log -1 --oneline` confirms the final commit.</verify>
  <done>All 4 phases and all 11 requirements complete and verified.</done>
</task>

## Success Criteria
- [ ] All automated tests across Phases 1–4 pass.
- [ ] `README.md` has complete verified metrics table and filled resume bullet.
- [ ] All 4 phases marked Complete in `.gsd/ROADMAP.md`.
