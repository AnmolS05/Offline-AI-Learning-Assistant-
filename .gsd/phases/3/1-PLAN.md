---
phase: 3
plan: 1
wave: 1
---

# Plan 3.1: Battery-Aware Inference & Native C Engine Integration

## Objective
Add live OS power-state awareness to `BatteryManager` (with graceful fallback when running headless/unplugged-simulated), verify that `InferenceEngine` enforces `OMP_NUM_THREADS` and `max_tokens` on the native `llama2.c` binary (`runq.exe`), and measure real Normal vs Battery mode performance.

## Context
- `.gsd/SPEC.md`
- `.gsd/ROADMAP.md`
- `src/battery_manager.py`
- `src/inference_engine.py`
- `benchmarks/llama2c_baseline.json`

## Tasks

<task type="auto">
  <name>Add optional OS battery sensing to BatteryManager</name>
  <files>src/battery_manager.py</files>
  <action>
    Extend `BatteryManager` with an optional `detect_power_state()` method using `psutil.sensors_battery()` when available (returning `plugged_in`, `percent`, and `recommended_mode`), while keeping manual `set_mode("normal" | "battery")` authoritative. Include `source` (`"os-sensor"` or `"manual"`) in `status()`. Do not add any new required dependencies.
  </action>
  <verify>Run `python -c "from src.battery_manager import BatteryManager; bm=BatteryManager(); s=bm.status(); assert s['mode']=='normal' and s['estimated_battery_minutes_battery']>s['estimated_battery_minutes_normal']; print(s)"`</verify>
  <done>BatteryManager reports OS battery info when available and cleanly toggles thread/token budgets between Normal and Battery modes.</done>
</task>

<task type="auto">
  <name>Harden InferenceEngine subprocess cleanup and measure Normal vs Battery mode</name>
  <files>src/inference_engine.py, benchmarks/bench_battery.py, benchmarks/battery_mode.json</files>
  <action>
    Ensure `InferenceEngine._c_gen()` cleanly terminates and waits on `runq.exe` when a consumer stops iterating early (simulating a tablet dropping off Wi-Fi mid-answer), preventing zombie processes. Write `benchmarks/bench_battery.py` to run real `runq.exe` inference on `stories15M_q80.bin` in Normal mode vs Battery mode (measuring `tok/s`, elapsed time, and analytical battery minutes per 45-minute class period) and save to `benchmarks/battery_mode.json`.
  </action>
  <verify>Run `python benchmarks/bench_battery.py` and confirm `benchmarks/battery_mode.json` contains real measured `tok_per_s` for both `normal` and `battery` modes with `exit_code == 0`.</verify>
  <done>Native C engine honors battery profiles cleanly with zero leaked processes and real Normal vs Battery benchmarks saved.</done>
</task>

## Success Criteria
- [ ] `BatteryManager` exposes power-state sensing + manual override with zero new required packages.
- [ ] Early disconnect cleanly terminates `runq.exe`.
- [ ] `benchmarks/battery_mode.json` records real measured Normal vs Battery mode numbers.
