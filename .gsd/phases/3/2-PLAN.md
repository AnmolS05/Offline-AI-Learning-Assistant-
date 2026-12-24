---
phase: 3
plan: 2
wave: 2
depends_on: [1]
---

# Plan 3.2: Classroom Server Disconnect, Cache Hit-Rate & 1/10/30-Tablet Benchmarks

## Objective
Validate client disconnect handling, FIFO request queuing, SQLite question normalization/cache hit rate over a realistic 30-student classroom session, and quiz score persistence; record real 1/10/30-tablet TTFT benchmarks.

## Context
- `.gsd/SPEC.md`
- `.gsd/ROADMAP.md`
- `src/server.py`
- `src/database.py`
- `benchmarks/bench_suite.py`

## Tasks

<task type="auto">
  <name>Add Phase 3 integration tests for disconnect, queue, normalization & quiz tracking</name>
  <files>tests/test_phase3.py</files>
  <action>
    Create `tests/test_phase3.py` testing:
    1. Spelling + word-order normalization across paraphrases (e.g., `"what is photosinthesis?"` vs `"explain photosynthesis"`).
    2. Realistic 30-student session (mix of repeats & typos) measuring actual SQLite cache hit rate (>40%).
    3. Quiz result logging (`POST /api/quiz`) and teacher flagging invalidating cache entries (`POST /api/flag`).
    4. Mid-stream client disconnect (closing HTTP socket immediately after first SSE event) ensuring the server remains healthy and answers the next student normally.
    5. Invalid power mode (`POST /api/power {"mode": "turbo"}`) returning HTTP 400.
  </action>
  <verify>Run `python tests/test_phase3.py -v` and confirm all tests pass (`exit code 0`).</verify>
  <done>All classroom server, disconnect, cache normalization, and error-handling edge cases covered by real integration tests.</done>
</task>

<task type="auto">
  <name>Run 1/10/30-tablet TTFT and classroom cache-hit benchmarks</name>
  <files>benchmarks/bench_suite.py, benchmarks/phase3_server_cache.json, README.md, LEARNING.md, CHANGELOG.md, .gsd/ROADMAP.md, .gsd/REQUIREMENTS.md, .gsd/STATE.md</files>
  <action>
    Run the concurrency TTFT benchmark (1, 10, and 30 simultaneous simulated tablets; uncached vs cached) and a 60-request simulated classroom session cache-hit-rate benchmark. Save real measured metrics to `benchmarks/phase3_server_cache.json` (distinguishing simulated localhost tablets from physical Wi-Fi hardware). Update `README.md`, `LEARNING.md`, `CHANGELOG.md`, `.gsd/ROADMAP.md`, `.gsd/REQUIREMENTS.md`, and `.gsd/STATE.md`.
  </action>
  <verify>Confirm `benchmarks/phase3_server_cache.json` exists with numeric TTFT and cache hit rate values, and run `python tests/test_all.py -v` + `python tests/test_phase3.py -v` with zero failures.</verify>
  <done>Phase 3 verified, benchmarked honestly, and documented with zero regressions.</done>
</task>

## Success Criteria
- [ ] `tests/test_phase3.py` passes all disconnect, queue, cache, quiz, and negative-case tests.
- [ ] `benchmarks/phase3_server_cache.json` records real 1/10/30-tablet TTFT and classroom cache hit rate.
- [ ] `README.md`, `LEARNING.md`, and `CHANGELOG.md` updated cleanly.
