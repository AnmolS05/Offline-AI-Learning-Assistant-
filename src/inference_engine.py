"""Inference engine wrapper around karpathy/llama2.c with retrieval grounding.

Invokes the compiled C binary (`runq.exe` or `runomp.exe`) with OMP_NUM_THREADS
when present on the host. When the C binary is not yet compiled (e.g. missing
MinGW linker libraries), falls back cleanly to a grounded textbook-retrieval
generator clearly labeled as `retrieval-grounded-fallback`.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path
from typing import Iterator, Tuple

from src.battery_manager import BatteryManager
from src.retrieval import TextbookRetriever


class InferenceEngine:
    """Generates streamed answers grounded in Class 6-8 English Science passages."""

    def __init__(
        self,
        retriever: TextbookRetriever | None = None,
        battery_manager: BatteryManager | None = None,
        llama_dir: str | Path = "llama2.c",
        checkpoint_path: str | Path = "data/models/stories15M.bin",
    ) -> None:
        self.retriever = retriever or TextbookRetriever()
        self.battery_manager = battery_manager or BatteryManager()
        self.llama_dir = Path(llama_dir)
        self.checkpoint_path = Path(checkpoint_path)

    def _select_backend(self) -> Tuple[Path | None, Path | None, Path | None]:
        """Select matching (binary, checkpoint, tokenizer) tuple."""
        tok_bin = self.llama_dir / "tokenizer.bin"
        candidates = [
            (self.llama_dir / "runq.exe", Path("data/models/stories15M_q80.bin")),
            (self.llama_dir / "runomp.exe", Path("data/models/stories15M.bin")),
            (self.llama_dir / "run.exe", Path("data/models/stories15M.bin")),
            (self.llama_dir / "runq", Path("data/models/stories15M_q80.bin")),
            (self.llama_dir / "run", Path("data/models/stories15M.bin")),
        ]
        for binary, ckpt in candidates:
            target_ckpt = ckpt if ckpt.exists() else self.checkpoint_path
            if binary.exists() and target_ckpt.exists() and tok_bin.exists():
                return binary, target_ckpt, tok_bin
        return None, None, None

    def engine_mode(self) -> str:
        """Describe which execution backend is currently active."""
        binary, ckpt, _ = self._select_backend()
        if binary is not None and ckpt is not None:
            return f"llama2.c:{binary.name}"
        return "retrieval-grounded-fallback"

    def stream_answer(self, question: str) -> Tuple[str, str, str, Iterator[str]]:
        """Retrieve textbook context and return (chapter, citation, mode, token_iter)."""
        hits = self.retriever.retrieve(question, top_k=1)
        score, passage = hits[0]
        chapter = str(passage["chapter"])
        citation = self.retriever.format_citation(passage)
        profile = self.battery_manager.get_profile()
        binary, ckpt, tok_bin = self._select_backend()
        mode = self.engine_mode()

        if binary is not None and ckpt is not None and tok_bin is not None:
            prompt = (
                f"Context ({citation}): {passage['text']}\n"
                f"Question: {question}\nAnswer:"
            )
            env = os.environ.copy()
            env["OMP_NUM_THREADS"] = str(profile.omp_num_threads)

            def _c_gen() -> Iterator[str]:
                proc = subprocess.Popen(
                    [
                        str(binary),
                        str(ckpt),
                        "-z",
                        str(tok_bin),
                        "-n",
                        str(profile.max_tokens),
                        "-t",
                        "0.0",
                        "-i",
                        prompt,
                    ],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.DEVNULL,
                    text=True,
                    env=env,
                )
                try:
                    assert proc.stdout is not None
                    with proc.stdout:
                        emitted = False
                        for chunk in iter(lambda: proc.stdout.read(16), ""):
                            emitted = True
                            yield chunk
                        if not emitted:
                            yield f"{passage['text']} (Source: {citation})"
                finally:
                    if proc.poll() is None:
                        proc.terminate()
                        try:
                            proc.wait(timeout=2)
                        except subprocess.TimeoutExpired:
                            proc.kill()
                            proc.wait(timeout=2)

            return chapter, citation, mode, _c_gen()

        # Grounded retrieval fallback (deterministic, honest, zero hallucination)
        if score < 0.08:
            answer = (
                "I could not find a strong match in the Class 6-8 Science textbook "
                "for that question. Please ask your teacher or rephrase using science keywords."
            )
        else:
            answer = f"{passage['text']} (Source: {citation})"

        words = answer.split()
        max_words = max(20, profile.max_tokens)
        clipped = words[:max_words]

        def _fallback_gen() -> Iterator[str]:
            for idx, word in enumerate(clipped):
                yield word + ("" if idx == len(clipped) - 1 else " ")

        return chapter, citation, mode, _fallback_gen()
