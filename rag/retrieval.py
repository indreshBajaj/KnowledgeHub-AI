"""Hybrid retrieval: semantic (Chroma) + keyword (BM25) -> Reciprocal Rank Fusion -> cross-encoder rerank."""

from __future__ import annotations

import logging
import math
import re
from dataclasses import dataclass
from functools import lru_cache

from langchain_core.documents import Document
from rank_bm25 import BM25Okapi
from sentence_transformers import CrossEncoder

from .config import settings
from .vectorstore import get_vectorstore, load_all_chunks

logger = logging.getLogger(__name__)

_TOKEN_RE = re.compile(r"[a-z0-9]+")
# Small stop-word list so BM25 scores are driven by meaningful terms.
_STOPWORDS = frozenset(
    "a an and are as at be by can do does for from how i in is it my of on or our the "
    "to was we what when where which who why will with you your".split()
)


def tokenize(text: str) -> list[str]:
    return [t for t in _TOKEN_RE.findall(text.lower()) if t not in _STOPWORDS]


@dataclass
class RetrievedChunk:
    document: Document
    rrf_score: float
    relevance: float | None = None   # cross-encoder score in [0, 1]; None before reranking
    vector_rank: int | None = None   # 1-based rank in semantic results (None = not retrieved)
    bm25_rank: int | None = None     # 1-based rank in keyword results

    @property
    def chunk_id(self) -> str:
        return self.document.metadata.get("chunk_id", "")

    @property
    def citation(self) -> str:
        meta = self.document.metadata
        page = meta.get("page") or 0
        return f"{meta.get('source', 'unknown')}" + (f", p. {page}" if page else "")


def reciprocal_rank_fusion(rankings: list[list[str]], k: int) -> dict[str, float]:
    """Combine several ranked id lists. score(id) = sum over lists of 1 / (k + rank)."""
    scores: dict[str, float] = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rank)
    return scores


@lru_cache(maxsize=1)
def get_reranker() -> CrossEncoder:
    return CrossEncoder(settings.reranker_model, device="cpu")


def _to_unit_interval(scores: list[float]) -> list[float]:
    """Cross-encoders may return probabilities or raw logits depending on the library version."""
    if all(0.0 <= s <= 1.0 for s in scores):
        return scores
    return [1.0 / (1.0 + math.exp(-s)) for s in scores]


class HybridRetriever:
    """Holds the BM25 index in memory; call `refresh()` after re-ingesting documents."""

    def __init__(self) -> None:
        self._store = get_vectorstore()
        self._chunks: list[Document] = []
        self._bm25: BM25Okapi | None = None
        self.refresh()

    @property
    def chunk_count(self) -> int:
        return len(self._chunks)

    def refresh(self) -> None:
        self._store = get_vectorstore()
        self._chunks = load_all_chunks()
        self._bm25 = BM25Okapi([tokenize(c.page_content) for c in self._chunks]) if self._chunks else None
        logger.info("Retriever loaded %d chunks", len(self._chunks))

    # --- individual retrievers -------------------------------------------------
    def _vector_search(self, query: str) -> list[Document]:
        return self._store.similarity_search(query, k=settings.vector_k)

    def _bm25_search(self, query: str) -> list[Document]:
        if self._bm25 is None:
            return []
        tokens = tokenize(query)
        if not tokens:
            return []
        scores = self._bm25.get_scores(tokens)
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        return [self._chunks[i] for i in ranked[: settings.bm25_k] if scores[i] > 0]

    # --- full pipeline -----------------------------------------------------------
    def retrieve(self, query: str) -> list[RetrievedChunk]:
        """Return the top reranked chunks whose relevance clears `settings.min_relevance`."""
        if not self._chunks:
            return []

        vector_docs = self._vector_search(query)
        bm25_docs = self._bm25_search(query)

        by_id: dict[str, Document] = {}
        for doc in vector_docs + bm25_docs:
            by_id.setdefault(doc.metadata["chunk_id"], doc)
        vector_ids = [d.metadata["chunk_id"] for d in vector_docs]
        bm25_ids = [d.metadata["chunk_id"] for d in bm25_docs]

        fused = reciprocal_rank_fusion([vector_ids, bm25_ids], k=settings.rrf_k)
        candidates = [
            RetrievedChunk(
                document=by_id[cid],
                rrf_score=score,
                vector_rank=vector_ids.index(cid) + 1 if cid in vector_ids else None,
                bm25_rank=bm25_ids.index(cid) + 1 if cid in bm25_ids else None,
            )
            for cid, score in sorted(fused.items(), key=lambda kv: kv[1], reverse=True)
        ]
        return self.rerank(query, candidates)

    def rerank(self, query: str, candidates: list[RetrievedChunk]) -> list[RetrievedChunk]:
        if not candidates:
            return []
        raw = get_reranker().predict([(query, c.document.page_content) for c in candidates])
        for cand, score in zip(candidates, _to_unit_interval([float(s) for s in raw])):
            cand.relevance = score
        candidates.sort(key=lambda c: c.relevance or 0.0, reverse=True)
        kept = [c for c in candidates if (c.relevance or 0.0) >= settings.min_relevance]
        return kept[: settings.rerank_top_n]
