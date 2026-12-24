"""Compare the real default Llama 2 tokenizer against a custom English Science SentencePiece tokenizer.

Loads `llama2.c/tokenizer.model` directly via `sentencepiece` (32k default
vocabulary) and trains custom BPE SentencePiece models on `data/science_corpus.txt`,
reporting real measured average tokens per question and per sentence.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.science_corpus import CORPUS, EVAL_QUESTIONS, save_datasets


def _split_sentences(texts: List[str]) -> List[str]:
    """Split textbook paragraphs into individual sentences for compression evaluation."""
    sentences: List[str] = []
    for t in texts:
        for part in t.replace("!", ".").replace("?", ".").split("."):
            s = part.strip()
            if len(s) > 10:
                sentences.append(s)
    return sentences


def evaluate_tokenizers(vocab_sizes: List[int] | None = None) -> Dict[str, object]:
    """Compare real Llama 2 32k tokenizer vs custom Science BPE tokenizers."""
    import sentencepiece as spm  # type: ignore

    save_datasets(ROOT)
    data_dir = ROOT / "data"
    txt_path = data_dir / "science_corpus.txt"
    llama_model_path = ROOT / "llama2.c" / "tokenizer.model"

    questions = [str(q["question"]) for q in EVAL_QUESTIONS]
    sentences = _split_sentences([str(p["text"]) for p in CORPUS])

    sp_llama = spm.SentencePieceProcessor(model_file=str(llama_model_path))
    llama_q_avg = round(sum(len(sp_llama.encode(q, out_type=str)) for q in questions) / len(questions), 2)
    llama_s_avg = round(sum(len(sp_llama.encode(s, out_type=str)) for s in sentences) / len(sentences), 2)

    sizes = vocab_sizes or [512, 1024]
    comparisons: List[Dict[str, object]] = []
    best_model_path = data_dir / "science_spm.model"

    for size in sizes:
        prefix = str(data_dir / f"science_spm_{size}")
        spm.SentencePieceTrainer.train(
            input=str(txt_path),
            model_prefix=prefix,
            vocab_size=size,
            model_type="bpe",
            character_coverage=1.0,
            input_sentence_size=0,
            shuffle_input_sentence=False,
        )
        sp_custom = spm.SentencePieceProcessor(model_file=f"{prefix}.model")
        q_avg = round(sum(len(sp_custom.encode(q, out_type=str)) for q in questions) / len(questions), 2)
        s_avg = round(sum(len(sp_custom.encode(s, out_type=str)) for s in sentences) / len(sentences), 2)
        q_red = round(((llama_q_avg - q_avg) / max(llama_q_avg, 1e-9)) * 100.0, 2)
        s_red = round(((llama_s_avg - s_avg) / max(llama_s_avg, 1e-9)) * 100.0, 2)
        comparisons.append(
            {
                "vocab_size": size,
                "avg_tokens_per_question": q_avg,
                "question_reduction_vs_llama2_pct": q_red,
                "avg_tokens_per_sentence": s_avg,
                "sentence_reduction_vs_llama2_pct": s_red,
            }
        )
        if size == sizes[-1]:
            best_model_path.write_bytes(Path(f"{prefix}.model").read_bytes())
            (data_dir / "science_spm.vocab").write_bytes(Path(f"{prefix}.vocab").read_bytes())

    best = comparisons[-1]
    report = {
        "baseline_mode": "llama2-default-32k",
        "baseline_model_path": "llama2.c/tokenizer.model",
        "baseline_vocab_size": sp_llama.get_piece_size(),
        "baseline_avg_tokens_per_question": llama_q_avg,
        "baseline_avg_tokens_per_sentence": llama_s_avg,
        "num_questions": len(questions),
        "num_sentences": len(sentences),
        "custom_models": comparisons,
        "selected_vocab_size": best["vocab_size"],
        "selected_avg_tokens_per_question": best["avg_tokens_per_question"],
        "selected_question_reduction_pct": best["question_reduction_vs_llama2_pct"],
    }

    out_path = ROOT / "benchmarks" / "tokenizer_comparison.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    print(json.dumps(evaluate_tokenizers(), indent=2))
