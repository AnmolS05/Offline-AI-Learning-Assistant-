---
phase: 4
plan: 1
wave: 1
---

# Plan 4.1: Teacher Dashboard Enhancement & End-to-End Verification

## Objective
Upgrade `static/teacher.html` to surface per-student progress and live OS battery telemetry (still zero external dependencies / fully offline), and add end-to-end integration tests covering every student and teacher HTTP endpoint.

## Context
- `.gsd/SPEC.md`
- `.gsd/ROADMAP.md`
- `static/teacher.html`
- `static/index.html`
- `src/server.py`
- `src/database.py`

## Tasks

<task type="auto">
  <name>Add per-student table and OS battery readout to Teacher Dashboard</name>
  <files>static/teacher.html</files>
  <action>
    Add a "Per-Student Progress" table to `static/teacher.html` displaying `student_id`, `questions_asked`, `cache_hits`, and `avg_latency_ms` from `/api/dashboard`. Update the Power Mode stat card to show live battery percentage and source when reported by `/api/status`. Keep the page 100% offline with zero external scripts, fonts, or CDNs.
  </action>
  <verify>Confirm `static/teacher.html` contains `students` rendering, `battery_percent`, and zero `http://` or `https://` external asset links.</verify>
  <done>Teacher Dashboard displays per-student progress, chapter activity, cache hit rate, power/battery telemetry, and answer flagging offline.</done>
</task>

<task type="auto">
  <name>Add end-to-end Phase 4 dashboard & UI test suite</name>
  <files>tests/test_phase4.py</files>
  <action>
    Create `tests/test_phase4.py` verifying:
    1. `GET /` serves Student UI HTML containing `EventSource`.
    2. `GET /teacher` serves Teacher Dashboard HTML containing `Per-Student Progress`.
    3. `GET /api/status` returns `engine_mode`, `queue_depth`, and `battery.source`.
    4. Full lifecycle: student asks question → cache miss → repeat question → cache hit → teacher flags answer → dashboard reflects `flagged_count == 1`.
    5. Missing `q` parameter on `GET /api/ask` returns HTTP 400.
  </action>
  <verify>Run `python tests/test_phase4.py -v` and confirm all tests pass (`exit code 0`).</verify>
  <done>All student UI, teacher dashboard, status, caching, flagging, and negative API cases verified end-to-end.</done>
</task>

## Success Criteria
- [ ] `static/teacher.html` renders per-student progress and battery telemetry offline.
- [ ] `tests/test_phase4.py` passes all end-to-end checks.
