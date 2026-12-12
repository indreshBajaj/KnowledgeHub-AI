"""Central configuration. Every value can be overridden through environment variables / .env."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


def _env(name: str, default: str) -> str:
    return os.getenv(name, default)


@dataclass(frozen=True)
class Settings:
    # Paths
    documents_dir: Path = field(default_factory=lambda: PROJECT_ROOT / _env("DOCUMENTS_DIR", "data/documents"))
    vectorstore_dir: Path = field(default_factory=lambda: PROJECT_ROOT / _env("VECTORSTORE_DIR", "vectorstore"))
    collection_name: str = _env("COLLECTION_NAME", "employee_knowledge")

    # Chunking
    chunk_size: int = int(_env("CHUNK_SIZE", "800"))
    chunk_overlap: int = int(_env("CHUNK_OVERLAP", "150"))

    # Local models (downloaded from Hugging Face on first run, then cached)
    embedding_model: str = _env("EMBEDDING_MODEL", "BAAI/bge-small-en-v1.5")
    reranker_model: str = _env("RERANKER_MODEL", "cross-encoder/ms-marco-MiniLM-L-6-v2")

    # Retrieval
    vector_k: int = int(_env("VECTOR_K", "10"))          # candidates from semantic search
    bm25_k: int = int(_env("BM25_K", "10"))              # candidates from keyword search
    rrf_k: int = int(_env("RRF_K", "60"))                # Reciprocal Rank Fusion constant
    rerank_top_n: int = int(_env("RERANK_TOP_N", "4"))   # chunks passed to the LLM
    # Chunks whose reranker relevance (0-1) is below this are dropped. If none survive,
    # the app answers "not found" without calling the LLM.
    min_relevance: float = float(_env("MIN_RELEVANCE", "0.05"))

    # LLM (Google Gemini). The API key is read from GEMINI_API_KEY in rag/llm.py.
    llm_model: str = _env("LLM_MODEL", "gemini-3.5-flash")
    rewrite_model: str = _env("REWRITE_MODEL", "gemini-3.5-flash-lite")
    answer_thinking_level: str = _env("ANSWER_THINKING_LEVEL", "medium")    # minimal | low | medium | high
    rewrite_thinking_level: str = _env("REWRITE_THINKING_LEVEL", "minimal")
    max_answer_tokens: int = int(_env("MAX_ANSWER_TOKENS", "8000"))

    # Memory: how many previous user/assistant exchanges are sent to the LLM
    memory_window: int = int(_env("MEMORY_WINDOW", "6"))


settings = Settings()
