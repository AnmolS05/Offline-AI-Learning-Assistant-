"""Reproducible FP32 vs INT8 and OMP_NUM_THREADS benchmark harness for llama2.c.

Runs the compiled C binaries (`run`, `runomp`, `runq`) against available
TinyStories checkpoints (15M / 42M), parses real `achieved tok/s` from stderr,
and measures peak resident memory (WorkingSet / RSS).
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import time
from pathlib import Path
from typing import Dict, List, Optional

ROOT = Path(__file__).resolve().parent.parent
LLAMA_DIR = ROOT / "llama2.c"
MODELS_DIR = ROOT / "data" / "models"


def _peak_ram_mb_windows(proc: subprocess.Popen) -> float:
    """Poll WorkingSetSize via psutil if installed, otherwise fall back to 0.0."""
    try:
        import psutil  # type: ignore

        p = psutil.Process(proc.pid)
        peak = 0
        while proc.poll() is None:
            try:
                mem = p.memory_info().rss
                if mem > peak:
                    peak = mem
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                break
            time.sleep(0.02)
        return round(peak / (1024 * 1024), 2)
    except Exception:
        proc.wait()
        return 0.0


def run_single(
    binary: Path,
    model_path: Path,
    threads: Optional[int],
    prompt: str = "Once upon a time",
    steps: int = 128,
) -> Dict[str, object]:
    """Execute one llama2.c inference run and capture real throughput and peak RAM."""
    env = os.environ.copy()
    if threads is not None:
        env["OMP_NUM_THREADS"] = str(threads)

    cmd = [
        str(binary),
        str(model_path),
        "-z",
        str(LLAMA_DIR / "tokenizer.bin"),
        "-t",
        "0.0",
        "-n",
        str(steps),
        "-i",
        prompt,
    ]
    t0 = time.perf_counter()
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    )
    peak_ram_mb = _peak_ram_mb_windows(proc)
    stdout, stderr = proc.communicate(timeout=180)
    elapsed_s = round(time.perf_counter() - t0, 3)

    match = re.search(r"achieved tok/s:\s*([0-9.]+)", stderr)
    tok_per_s = float(match.group(1)) if match else 0.0

    return {
        "binary": binary.name,
        "model": model_path.name,
        "model_size_mb": round(model_path.stat().st_size / (1024 * 1024), 2),
        "omp_num_threads": threads,
        "steps": steps,
        "exit_code": proc.returncode,
        "elapsed_s": elapsed_s,
        "tok_per_s": tok_per_s,
        "peak_ram_mb": peak_ram_mb,
        "sample_output_prefix": stdout.strip()[:120],
        "stderr": stderr.strip(),
    }


def _find_bin(name: str) -> Optional[Path]:
    for candidate in (LLAMA_DIR / f"{name}.exe", LLAMA_DIR / name):
        if candidate.exists():
            return candidate
    return None


def main() -> None:
    """Run baseline sweeps and save JSON results."""
    run_bin = _find_bin("run")
    runomp_bin = _find_bin("runomp")
    runq_bin = _find_bin("runq")

    results: List[Dict[str, object]] = []
    threads_sweep = [1, 2, 4, 6, 12]

    fp32_models = [
        MODELS_DIR / "stories15M.bin",
        MODELS_DIR / "stories42M.bin",
    ]
    q80_models = [
        MODELS_DIR / "stories15M_q80.bin",
        MODELS_DIR / "stories42M_q80.bin",
    ]

    for model in fp32_models:
        if not model.exists():
            continue
        if run_bin is not None:
            print(f"[bench] {run_bin.name} {model.name} (single-thread)")
            results.append(run_single(run_bin, model, threads=None))
        if runomp_bin is not None:
            for t in threads_sweep:
                print(f"[bench] {runomp_bin.name} {model.name} OMP_NUM_THREADS={t}")
                results.append(run_single(runomp_bin, model, threads=t))

    for model in q80_models:
        if not model.exists() or runq_bin is None:
            continue
        for t in threads_sweep:
            print(f"[bench] {runq_bin.name} {model.name} OMP_NUM_THREADS={t}")
            results.append(run_single(runq_bin, model, threads=t))

    out = {
        "host_note": "Real native llama2.c measurements on local Windows CPU",
        "results": results,
    }
    out_path = ROOT / "benchmarks" / "llama2c_baseline.json"
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Saved {len(results)} benchmark runs to {out_path}")


if __name__ == "__main__":
    main()
