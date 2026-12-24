"""Train a tiny Llama-2-architecture Class 6-8 English Science model in PyTorch.

Reuses `llama2.c/model.py` (`Transformer`, `ModelArgs`) and `llama2.c/export.py`
(`version2_export` / `legacy_export`) plus our custom `data/science_spm.model`
SentencePiece tokenizer. Also exports `data/science_tokenizer.bin` so `runq.exe`
and `run.exe` can run the trained model natively in pure C!
"""

from __future__ import annotations

import json
import struct
import sys
import time
from pathlib import Path

import numpy as np
import sentencepiece as spm  # type: ignore
import torch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "llama2.c"))

from export import legacy_export, version2_export  # type: ignore
from model import ModelArgs, Transformer  # type: ignore
from src.science_corpus import CORPUS, EVAL_QUESTIONS, save_datasets


def export_tokenizer_bin(sp: spm.SentencePieceProcessor, out_path: Path) -> None:
    """Export a SentencePiece model to the binary format read by llama2.c."""
    tokens = []
    scores = []
    for i in range(sp.get_piece_size()):
        t = sp.id_to_piece(i)
        s = sp.get_score(i)
        t = t.replace("\u2581", " ")
        b = t.encode("utf-8")
        tokens.append(b)
        scores.append(float(s))

    max_token_length = max(len(t) for t in tokens)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("wb") as f:
        f.write(struct.pack("I", max_token_length))
        for b, s in zip(tokens, scores):
            f.write(struct.pack("fI", s, len(b)))
            f.write(b)


def build_training_tokens(sp: spm.SentencePieceProcessor) -> torch.Tensor:
    """Encode expanded textbook passages into a single token stream."""
    chunks = []
    bos = sp.bos_id()
    eos = sp.eos_id()
    for p in CORPUS:
        ids = [bos] + sp.encode(str(p["text"])) + [eos]
        chunks.extend(ids)
    for q in EVAL_QUESTIONS:
        ids = [bos] + sp.encode(f"Question: {q['question']}") + [eos]
        chunks.extend(ids)
    return torch.tensor(chunks, dtype=torch.long)


def train_and_export(steps: int = 120, batch_size: int = 8, seq_len: int = 96) -> dict:
    """Train a tiny CPU-friendly Llama-2 model and export FP32 + INT8 Q8_0."""
    torch.manual_seed(42)
    save_datasets(ROOT)

    spm_path = ROOT / "data" / "science_spm.model"
    sp = spm.SentencePieceProcessor(model_file=str(spm_path))
    vocab_size = sp.get_piece_size()

    tok_bin_path = ROOT / "data" / "science_tokenizer.bin"
    export_tokenizer_bin(sp, tok_bin_path)

    data = build_training_tokens(sp)
    assert data.numel() > seq_len + 1, "Corpus too short for sequence length"

    args = ModelArgs(
        dim=128,
        n_layers=4,
        n_heads=4,
        n_kv_heads=4,
        vocab_size=vocab_size,
        multiple_of=32,
        max_seq_len=seq_len,
        dropout=0.05,
    )
    model = Transformer(args)
    n_params = sum(p.numel() for p in model.parameters())

    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-3)
    losses = []
    t0 = time.perf_counter()
    model.train()

    for step in range(1, steps + 1):
        ix = torch.randint(0, data.numel() - seq_len - 1, (batch_size,))
        x = torch.stack([data[i:i + seq_len] for i in ix])
        y = torch.stack([data[i + 1:i + seq_len + 1] for i in ix])
        optimizer.zero_grad(set_to_none=True)
        model(x, y)
        loss = model.last_loss
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
        losses.append(float(loss.item()))
        if step == 1 or step % 30 == 0 or step == steps:
            print(f"[train] step {step:3d}/{steps} | loss={loss.item():.4f}")

    elapsed_s = round(time.perf_counter() - t0, 2)
    model.eval()

    models_dir = ROOT / "data" / "models"
    models_dir.mkdir(parents=True, exist_ok=True)
    fp32_path = models_dir / "science_tiny_fp32.bin"
    q80_path = models_dir / "science_tiny_q80.bin"

    legacy_export(model, str(fp32_path))
    version2_export(model, str(q80_path), group_size=32)

    pt_path = models_dir / "science_tiny.pt"
    torch.save({"model_args": args.__dict__, "model_state_dict": model.state_dict()}, pt_path)

    fp32_mb = round(fp32_path.stat().st_size / (1024 * 1024), 3)
    q80_mb = round(q80_path.stat().st_size / (1024 * 1024), 3)

    summary = {
        "vocab_size": vocab_size,
        "dim": args.dim,
        "n_layers": args.n_layers,
        "n_heads": args.n_heads,
        "max_seq_len": args.max_seq_len,
        "n_params": n_params,
        "training_tokens": int(data.numel()),
        "steps": steps,
        "initial_loss": round(losses[0], 4),
        "final_loss": round(losses[-1], 4),
        "train_elapsed_s": elapsed_s,
        "fp32_size_mb": fp32_mb,
        "q80_size_mb": q80_mb,
        "compression_ratio": round(fp32_mb / max(q80_mb, 1e-9), 2),
        "tokenizer_bin": str(tok_bin_path.relative_to(ROOT)),
    }
    out_path = ROOT / "benchmarks" / "science_model_training.json"
    out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    train_and_export()
