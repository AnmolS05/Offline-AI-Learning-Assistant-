"""Convert a legacy v0 FP32 llama2.c .bin checkpoint to v2 INT8 Q8_0 format.

Matches the exact header and tensor serialization expected by `llama2.c/runq.c`
(`magic=0x616b3432`, `version=2`, symmetric int8 quantization in groups of 64).
"""

from __future__ import annotations

import struct
import sys
from pathlib import Path

import numpy as np


def quantize_q80(arr: np.ndarray, group_size: int = 64) -> tuple[np.ndarray, np.ndarray, float]:
    """Quantize a flat FP32 tensor into symmetric int8 values and per-group FP32 scales."""
    assert arr.size % group_size == 0, f"Size {arr.size} not divisible by {group_size}"
    w = arr.astype(np.float32).reshape(-1, group_size)
    wmax = np.abs(w).max(axis=1)
    scale = wmax / 127.0
    safe_scale = np.where(scale == 0.0, 1.0, scale)
    q = np.round(w / safe_scale[:, None]).clip(-127, 127).astype(np.int8)
    deq = q.astype(np.float32) * scale[:, None]
    max_err = float(np.abs(deq - w).max())
    return q.reshape(-1), scale.astype(np.float32), max_err


def convert_v0_to_v2(src_path: Path, dst_path: Path, group_size: int = 64) -> None:
    """Read a v0 FP32 .bin checkpoint and write a v2 Q8_0 INT8 .bin checkpoint."""
    raw = src_path.read_bytes()
    dim, hidden_dim, n_layers, n_heads, n_kv_heads, vocab_size, seq_len = struct.unpack(
        "iiiiiii", raw[:28]
    )
    shared_classifier = vocab_size > 0
    vocab_size = abs(vocab_size)
    head_size = dim // n_heads
    kv_dim = (dim * n_kv_heads) // n_heads

    while dim % group_size != 0:
        group_size //= 2

    floats = np.frombuffer(raw, dtype=np.float32, offset=28)
    idx = 0

    def take(count: int) -> np.ndarray:
        nonlocal idx
        out = floats[idx:idx + count]
        assert out.size == count, f"Unexpected EOF at {idx}, needed {count}"
        idx += count
        return out

    tok_emb = take(vocab_size * dim)
    rms_att = [take(dim) for _ in range(n_layers)]
    wq = [take(dim * dim) for _ in range(n_layers)]
    wk = [take(dim * kv_dim) for _ in range(n_layers)]
    wv = [take(dim * kv_dim) for _ in range(n_layers)]
    wo = [take(dim * dim) for _ in range(n_layers)]
    rms_ffn = [take(dim) for _ in range(n_layers)]
    w1 = [take(dim * hidden_dim) for _ in range(n_layers)]
    w2 = [take(hidden_dim * dim) for _ in range(n_layers)]
    w3 = [take(dim * hidden_dim) for _ in range(n_layers)]
    rms_final = take(dim)
    # Skip legacy precomputed RoPE freq_cis_real and freq_cis_imag
    _ = take(seq_len * head_size // 2)
    _ = take(seq_len * head_size // 2)
    wcls = None if shared_classifier else take(vocab_size * dim)

    assert idx == floats.size, f"Unconsumed floats: {floats.size - idx}"

    dst_path.parent.mkdir(parents=True, exist_ok=True)
    with dst_path.open("wb") as f:
        f.write(struct.pack("I", 0x616B3432))
        f.write(struct.pack("i", 2))
        f.write(struct.pack("iiiiiii", dim, hidden_dim, n_layers, n_heads, n_kv_heads, vocab_size, seq_len))
        f.write(struct.pack("B", int(shared_classifier)))
        f.write(struct.pack("i", group_size))
        f.write(b"\0" * (256 - f.tell()))

        for w in rms_att:
            f.write(w.astype(np.float32).tobytes())
        for w in rms_ffn:
            f.write(w.astype(np.float32).tobytes())
        f.write(rms_final.astype(np.float32).tobytes())

        tensors = [tok_emb, *wq, *wk, *wv, *wo, *w1, *w2, *w3]
        if wcls is not None:
            tensors.append(wcls)

        worst_err = 0.0
        for t in tensors:
            q, s, err = quantize_q80(t, group_size=group_size)
            worst_err = max(worst_err, err)
            f.write(q.tobytes())
            f.write(s.tobytes())

    src_mb = src_path.stat().st_size / (1024 * 1024)
    dst_mb = dst_path.stat().st_size / (1024 * 1024)
    print(
        f"Quantized {src_path.name} ({src_mb:.2f} MB) -> {dst_path.name} ({dst_mb:.2f} MB) "
        f"| ratio={src_mb / dst_mb:.2f}x | group_size={group_size} | max_err={worst_err:.6f}"
    )


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python scripts/quantize_bin_to_q80.py <src_fp32.bin> <dst_q80.bin>")
        sys.exit(1)
    convert_v0_to_v2(Path(sys.argv[1]), Path(sys.argv[2]))
