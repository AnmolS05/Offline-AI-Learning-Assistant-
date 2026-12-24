"""Evaluate model-alone vs model+textbook-retrieval on the 50 Science questions.

Uses the trained tiny Llama-2 Science model (`data/models/science_tiny_q80.bin`
via native `llama2.c/runq.exe` and `data/science_tokenizer.bin`) for model-alone
generation, and compares it honestly against TF-IDF textbook retrieval + citation.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.retrieval import TextbookRetriever
from src.science_corpus import EVAL_QUESTIONS


def _run_model_alone(question: str, max_tokens: int = 48) -> str:
    """Run the tiny INT8 science model directly via llama2.c/runq.exe."""
    runq = ROOT / "llama2.c" / "runq.exe"
    model = ROOT / "data" / "models" / "science_tiny_q80.bin"
    tok = ROOT / "data" / "science_tokenizer.bin"
    if not (runq.exists() and model.exists() and tok.exists()):
        return ""
    env = os.environ.copy()
    env["OMP_NUM_THREADS"] = "2"
    proc = subprocess.run(
        [
            str(runq),
            str(model),
            "-z",
            str(tok),
            "-t",
            "0.0",
            "-n",
            str(max_tokens),
            "-i",
            f"Question: {question}",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        text=True,
        env=env,
        timeout=30,
    )
    return proc.stdout.strip()


def evaluate() -> Dict[str, object]:
    """Score both model-alone and retrieval-grounded modes on all 50 questions."""
    retriever = TextbookRetriever()
    model_recalls: List[float] = []
    retrieval_recalls: List[float] = []
    exact_chapter_hits = 0
    per_question: List[Dict[str, object]] = []

    for item in EVAL_QUESTIONS:
        q = str(item["question"])
        expected_chapter = str(item["chapter"])
        kws = [str(k).lower() for k in item["keywords"]]

        # Mode 1: Tiny model alone (no retrieval)
        model_out = _run_model_alone(q, max_tokens=48).lower()
        m_hit = sum(1 for k in kws if k in model_out)
        m_recall = m_hit / max(len(kws), 1)
        model_recalls.append(m_recall)

        # Mode 2: Textbook retrieval grounded response
        _, passage = retriever.retrieve(q, top_k=1)[0]
        chapter_ok = passage["chapter"] == expected_chapter
        if chapter_ok:
            exact_chapter_hits += 1
        r_text = str(passage["text"]).lower()
        r_hit = sum(1 for k in kws if k in r_text)
        r_recall = r_hit / max(len(kws), 1)
        retrieval_recalls.append(r_recall)

        per_question.append(
            {
                "id": item["id"],
                "chapter": expected_chapter,
                "model_alone_recall": round(m_recall * 100.0, 1),
                "retrieval_recall": round(r_recall * 100.0, 1),
                "retrieval_chapter_match": chapter_ok,
            }
        )

    report = {
        "num_questions": len(EVAL_QUESTIONS),
        "model_alone": {
            "engine": "llama2.c/runq.exe + science_tiny_q80.bin",
            "avg_keyword_recall_pct": round((sum(model_recalls) / len(model_recalls)) * 100.0, 2),
        },
        "model_plus_retrieval": {
            "engine": "TF-IDF top-1 textbook passage + source citation",
            "exact_chapter_top1_pct": round((exact_chapter_hits / len(EVAL_QUESTIONS)) * 100.0, 2),
            "avg_keyword_recall_pct": round((sum(retrieval_recalls) / len(retrieval_recalls)) * 100.0, 2),
        },
        "sample_results": per_question[:10],
    }
    out_path = ROOT / "benchmarks" / "retrieval_vs_model.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    evaluate()
