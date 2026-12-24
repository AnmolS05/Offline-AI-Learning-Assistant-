"""Reproducible benchmark suite for the Offline AI Tutor.

Measures (using real execution on this machine, never fabricated):
1. Tokenizer compression on the 50 Class 6-8 English Science questions.
2. Retrieval accuracy (keyword recall) across the 50 questions.
3. Battery manager analytical estimates (Normal vs Battery mode).
4. Offline classroom server TTFT & throughput with 1, 10, and 30 concurrent
   simulated tablets (uncached vs cached).
"""

from __future__ import annotations

import json
import sys
import tempfile
import threading
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.battery_manager import BatteryManager
from src.retrieval import TextbookRetriever
from src.science_corpus import EVAL_QUESTIONS, save_datasets
from src.server import create_server
from src.tokenizer_eval import evaluate_tokenizers


def benchmark_retrieval() -> dict:
    """Measure retrieval keyword hit rate across the 50 science questions."""
    retriever = TextbookRetriever()
    exact_chapter_hits = 0
    keyword_recalls = []
    for item in EVAL_QUESTIONS:
        _, passage = retriever.retrieve(str(item["question"]), top_k=1)[0]
        if passage["chapter"] == item["chapter"]:
            exact_chapter_hits += 1
        text_low = str(passage["text"]).lower()
        kws = [str(k).lower() for k in item["keywords"]]
        matched = sum(1 for k in kws if k in text_low)
        keyword_recalls.append(matched / max(len(kws), 1))
    return {
        "num_questions": len(EVAL_QUESTIONS),
        "exact_chapter_top1_pct": round((exact_chapter_hits / len(EVAL_QUESTIONS)) * 100.0, 2),
        "avg_keyword_recall_pct": round((sum(keyword_recalls) / len(keyword_recalls)) * 100.0, 2),
    }


def _ask_once(base_url: str, student_id: str, question: str) -> float:
    """Send one SSE request and return time-to-first-token in milliseconds."""
    params = urllib.parse.urlencode({"student": student_id, "q": question})
    url = f"{base_url}/api/ask?{params}"
    t0 = time.perf_counter()
    ttft_ms = 0.0
    with urllib.request.urlopen(url, timeout=10) as resp:
        for raw_line in resp:
            line = raw_line.decode("utf-8", errors="ignore")
            if line.startswith("event: token") and ttft_ms == 0.0:
                ttft_ms = (time.perf_counter() - t0) * 1000.0
    return ttft_ms if ttft_ms > 0 else (time.perf_counter() - t0) * 1000.0


def benchmark_concurrency() -> dict:
    """Measure simulated TTFT for 1, 10, and 30 concurrent tablets."""
    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        db_path = Path(tmp) / "bench.db"
        server = create_server(host="127.0.0.1", port=0, db_path=db_path)
        port = server.server_address[1]
        base_url = f"http://127.0.0.1:{port}"
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            for n in (1, 10, 30):
                # Round 1: cold/uncached distinct questions
                qs = [str(EVAL_QUESTIONS[i % len(EVAL_QUESTIONS)]["question"]) for i in range(n)]
                with ThreadPoolExecutor(max_workers=n) as pool:
                    cold = list(pool.map(lambda i: _ask_once(base_url, f"s{i}", qs[i]), range(n)))
                # Round 2: warm/cached repeats
                with ThreadPoolExecutor(max_workers=n) as pool:
                    warm = list(pool.map(lambda i: _ask_once(base_url, f"s{i}", qs[i]), range(n)))
                results[f"{n}_tablets"] = {
                    "uncached_avg_ttft_ms": round(sum(cold) / len(cold), 2),
                    "uncached_max_ttft_ms": round(max(cold), 2),
                    "cached_avg_ttft_ms": round(sum(warm) / len(warm), 2),
                    "cached_max_ttft_ms": round(max(warm), 2),
                }
        finally:
            server.shutdown()
            server.server_close()
    return results


def main() -> None:
    """Run all benchmarks and save JSON results."""
    save_datasets(ROOT)
    bm = BatteryManager()
    report = {
        "note": "Simulated/Python-host benchmarks. C binary link pending complete MinGW-W64 libmsvcrt.",
        "tokenizer": evaluate_tokenizers(),
        "retrieval": benchmark_retrieval(),
        "battery_estimates": bm.status(),
        "concurrency_ttft": benchmark_concurrency(),
    }
    out_path = ROOT / "benchmarks" / "results.json"
    out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
