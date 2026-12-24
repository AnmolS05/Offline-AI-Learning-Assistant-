"""Benchmark Normal vs Battery mode on native llama2.c/runq.exe.

Runs real INT8 Q8_0 inference on `data/models/stories15M_q80.bin` using the
exact `OMP_NUM_THREADS` and `max_tokens` profiles from `BatteryManager`.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.battery_manager import BatteryManager


def _measure_mode(mode: str, bm: BatteryManager) -> dict:
    """Run one native runq.exe pass using the given BatteryManager mode."""
    profile = bm.set_mode(mode)
    runq = ROOT / "llama2.c" / "runq.exe"
    model = ROOT / "data" / "models" / "stories15M_q80.bin"
    tok = ROOT / "llama2.c" / "tokenizer.bin"

    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = str(profile.omp_num_threads)

    t0 = time.perf_counter()
    proc = subprocess.run(
        [
            str(runq),
            str(model),
            "-z",
            str(tok),
            "-t",
            "0.0",
            "-n",
            str(profile.max_tokens),
            "-i",
            "Once upon a time",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
        timeout=60,
    )
    elapsed_s = round(time.perf_counter() - t0, 3)
    match = re.search(r"achieved tok/s:\s*([0-9.]+)", proc.stderr)
    tok_per_s = float(match.group(1)) if match else 0.0
    est_mins = bm.estimate_battery_minutes(mode)

    return {
        "mode": mode,
        "omp_num_threads": profile.omp_num_threads,
        "max_tokens": profile.max_tokens,
        "estimated_watts": profile.estimated_watts,
        "estimated_battery_minutes": est_mins,
        "estimated_45min_classes": round(est_mins / 45.0, 2),
        "exit_code": proc.returncode,
        "elapsed_s": elapsed_s,
        "tok_per_s": round(tok_per_s, 2),
    }


def main() -> None:
    """Run Normal vs Battery benchmark and save JSON."""
    bm = BatteryManager()
    report = {
        "note": "Real runq.exe throughput with analytical battery minutes (42 Wh pack).",
        "sensor": bm.detect_power_state(),
        "normal": _measure_mode("normal", bm),
        "battery": _measure_mode("battery", bm),
    }
    out = ROOT / "benchmarks" / "battery_mode.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
