"""Lightweight offline TF-IDF textbook retriever for Class 6-8 Science.

Uses only the Python standard library to retrieve the most relevant textbook
passages along with grade, chapter, and page citations.
"""

from __future__ import annotations

import math
import re
from collections import Counter
from typing import Dict, List, Tuple

from src.science_corpus import CORPUS

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "in", "on", "of", "to", "for",
    "and", "or", "by", "with", "from", "that", "this", "what", "which", "who",
    "how", "why", "when", "where", "do", "does", "did", "can", "it", "its",
    "give", "name", "two", "three", "state", "our", "we", "you", "your", "be",
}


def tokenize_text(text: str) -> List[str]:
    """Lowercase, strip punctuation, and filter common stopwords."""
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [t for t in tokens if t not in STOPWORDS and len(t) > 1]


class TextbookRetriever:
    """In-memory TF-IDF cosine-similarity retriever over the science corpus."""

    def __init__(self, passages: List[Dict[str, object]] | None = None) -> None:
        self.passages = passages or CORPUS
        self.doc_tokens: List[List[str]] = [
            tokenize_text(f"{p['chapter']} {p['topic']} {p['text']}")
            for p in self.passages
        ]
        self.doc_count = len(self.doc_tokens)
        self.idf: Dict[str, float] = {}
        df: Counter[str] = Counter()
        for tokens in self.doc_tokens:
            for token in set(tokens):
                df[token] += 1
        for token, freq in df.items():
            self.idf[token] = math.log((1 + self.doc_count) / (1 + freq)) + 1.0
        self.doc_vectors = [self._vectorize(tokens) for tokens in self.doc_tokens]

    def _vectorize(self, tokens: List[str]) -> Dict[str, float]:
        counts = Counter(tokens)
        total = max(len(tokens), 1)
        return {tok: (cnt / total) * self.idf.get(tok, 1.0) for tok, cnt in counts.items()}

    @staticmethod
    def _cosine(vec_a: Dict[str, float], vec_b: Dict[str, float]) -> float:
        if not vec_a or not vec_b:
            return 0.0
        dot = sum(val * vec_b.get(key, 0.0) for key, val in vec_a.items())
        norm_a = math.sqrt(sum(v * v for v in vec_a.values()))
        norm_b = math.sqrt(sum(v * v for v in vec_b.values()))
        if norm_a == 0.0 or norm_b == 0.0:
            return 0.0
        return dot / (norm_a * norm_b)

    def retrieve(self, query: str, top_k: int = 2) -> List[Tuple[float, Dict[str, object]]]:
        """Return the top_k matching textbook passages with similarity scores."""
        q_vec = self._vectorize(tokenize_text(query))
        scored = [
            (self._cosine(q_vec, d_vec), passage)
            for d_vec, passage in zip(self.doc_vectors, self.passages)
        ]
        scored.sort(key=lambda item: item[0], reverse=True)
        return scored[:top_k]

    def format_citation(self, passage: Dict[str, object]) -> str:
        """Format a human-readable textbook source citation."""
        return f"Class {passage['grade']} Science, Ch. '{passage['chapter']}', p. {passage['page']}"
