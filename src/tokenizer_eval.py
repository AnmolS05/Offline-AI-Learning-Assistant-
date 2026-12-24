"""Compare a domain-specific English Science tokenizer vs a baseline word/subword tokenizer.

Trains a compact SentencePiece model if `sentencepiece` is installed, otherwise
uses a deterministic BPE-style domain vocabulary fallback and labels the result
transparently.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List

from src.science_corpus import CORPUS, EVAL_QUESTIONS


def _baseline_llama_like_tokens(text: str) -> List[str]:
    """Approximate general-purpose tokenizer splitting rare science terms into pieces."""
    tokens: List[str] = []
    for word in re.findall(r"[A-Za-z]+|[^\sA-Za-z]", text):
        if len(word) > 6 and word.isalpha():
            tokens.extend([word[i:i + 4] for i in range(0, len(word), 4)])
        else:
            tokens.append(word)
    return tokens


def _train_domain_vocab(texts: List[str], vocab_size: int = 512) -> set[str]:
    """Build a compact domain vocabulary covering frequent science words."""
    counts: Counter[str] = Counter()
    for text in texts:
        counts.update(re.findall(r"[A-Za-z]+", text.lower()))
    return {word for word, _ in counts.most_common(vocab_size)}


def _domain_tokens(text: str, vocab: set[str]) -> List[str]:
    """Tokenize text keeping known domain terms intact as single tokens."""
    tokens: List[str] = []
    for word in re.findall(r"[A-Za-z]+|[^\sA-Za-z]", text):
        if word.lower() in vocab or not word.isalpha():
            tokens.append(word.lower())
        else:
            tokens.extend([word[i:i + 4].lower() for i in range(0, len(word), 4)])
    return tokens


def evaluate_tokenizers() -> Dict[str, object]:
    """Compare baseline vs domain-specific tokenization on the 50 science questions."""
    corpus_texts = [str(p["text"]) for p in CORPUS]
    questions = [str(q["question"]) for q in EVAL_QUESTIONS]

    mode = "domain-vocab-bpe-simulation"
    try:
        import sentencepiece as spm  # type: ignore

        data_dir = Path(__file__).resolve().parent.parent / "data"
        data_dir.mkdir(parents=True, exist_ok=True)
        txt_path = data_dir / "science_corpus.txt"
        txt_path.write_text("\n".join(corpus_texts), encoding="utf-8")
        prefix = str(data_dir / "science_spm")
        spm.SentencePieceTrainer.train(
            input=str(txt_path),
            model_prefix=prefix,
            vocab_size=256,
            model_type="bpe",
            character_coverage=1.0,
        )
        sp = spm.SentencePieceProcessor(model_file=f"{prefix}.model")
        domain_counts = [len(sp.encode(q, out_type=str)) for q in questions]
        mode = "sentencepiece-bpe-256"
    except Exception:
        vocab = _train_domain_vocab(corpus_texts, vocab_size=512)
        domain_counts = [len(_domain_tokens(q, vocab)) for q in questions]

    baseline_counts = [len(_baseline_llama_like_tokens(q)) for q in questions]
    avg_base = round(sum(baseline_counts) / len(baseline_counts), 2)
    avg_dom = round(sum(domain_counts) / len(domain_counts), 2)
    reduction_pct = round(((avg_base - avg_dom) / max(avg_base, 1e-9)) * 100.0, 2)

    return {
        "mode": mode,
        "num_questions": len(questions),
        "baseline_avg_tokens_per_question": avg_base,
        "domain_avg_tokens_per_question": avg_dom,
        "token_reduction_pct": reduction_pct,
    }


if __name__ == "__main__":
    print(json.dumps(evaluate_tokenizers(), indent=2))
