# PART 15 — Battery-Aware Computing (`src/battery_manager.py`)

## Chapter 15.1 — Normal vs Battery Profiles
`BatteryManager` controls two runtime levers: `OMP_NUM_THREADS` and `max_tokens`. It also optionally queries live OS battery status via `psutil.sensors_battery()` with graceful fallback to `"manual"` mode.

From `benchmarks/battery_mode.json` (`runq.exe` on `stories15M_q80.bin`, `42 Wh` laptop battery):

| Mode | Threads | Max Tokens | Est. Power | Native `tok/s` | Est. Runtime | 45-min Classes |
|------|---------|------------|------------|----------------|--------------|----------------|
| **Normal** | `6T` | `192` | `18.0 W` | **`313.88`** | `140.0 min` | `3.11` |
| **Battery** | `2T` | `96` | `10.5 W` | **`258.86`** | **`240.0 min`** | **`5.33`** |

**Honest distinction**: The `tok/s` numbers are native C hardware measurements; the **battery minutes (`140.0` / `240.0`) are analytical estimates** (`battery_wh / watts * 60`), not physical discharge tests.
