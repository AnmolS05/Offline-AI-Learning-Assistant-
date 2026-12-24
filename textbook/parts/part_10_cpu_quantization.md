# PART 10 — CPU Optimization and Quantization

## Chapter 10.1 — `scripts/quantize_bin_to_q80.py`
Converts a legacy **v0 FP32** `.bin` checkpoint to the **v2 INT8 `Q8_0`** format read by `runq.c` (`magic=0x616B3432`, `version=2`, `group_size=64`).
- `quantize_q80(arr, group_size=64)` reshapes weights into groups of 64, finds `scale = max(|w|) / 127.0`, and stores `int8` values + per-group `float32` scales.
- LayerNorm weights (`rms_att`, `rms_ffn`, `rms_final`) stay in **FP32** because they are tiny and sensitive to rounding.

## Chapter 10.2 — Real FP32 vs INT8 Benchmarks (Intel i5-11400H, 6C/12T)
From `README.md` and `benchmarks/llama2c_baseline.json` (128 steps, `-t 0.0`, `"Once upon a time"`):

| Model | Engine | Size | Best Threads | Peak `tok/s` | `12T` (HT) | Peak RAM | Speedup vs `run.exe` |
|-------|--------|------|--------------|--------------|------------|----------|----------------------|
| `stories15M` | `run.exe` (FP32) | 58.00 MB | 1T | 204.51 | — | 65.44 MB | 1.00× |
| `stories15M` | `runomp.exe` (FP32+OMP) | 58.00 MB | 2T | 291.28 | 196.29 | 65.66 MB | 1.42× |
| `stories15M` | `runq.exe` (INT8 Q8_0) | **16.31 MB** | 2T | **359.77** | 195.08 | **59.30 MB** | **1.76×** |
| `stories42M` | `run.exe` (FP32) | 159.28 MB | 1T | 75.01 | — | 169.17 MB | 1.00× |
| `stories42M` | `runomp.exe` (FP32+OMP) | 159.28 MB | 4T | 131.06 | 116.51 | 169.53 MB | 1.75× |
| `stories42M` | `runq.exe` (INT8 Q8_0) | **42.27 MB** | 4T | **220.10** | 157.57 | **115.01 MB** | **2.93×** |

### Why More Threads Can Be *Slower*
On small matrices, CPU inference is **memory-bandwidth bound**. Jumping to `12` Hyper-Threads adds OpenMP barrier overhead and cache contention, dropping `15M` INT8 from **`359.77` → `195.08 tok/s`**.
