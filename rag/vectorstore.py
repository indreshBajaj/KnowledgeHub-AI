"""Embedding model and the persistent Chroma vector store."""

from __future__ import annotations

from functools import lru_cache

import chromadb
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

from .config import settings

# BGE models retrieve better when queries (not passages) carry this instruction.
BGE_QUERY_INSTRUCTION = "Represent this sentence for searching relevant passages: "


@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:
    query_kwargs = {"normalize_embeddings": True}
    if "bge" in settings.embedding_model.lower():
        query_kwargs["prompt"] = BGE_QUERY_INSTRUCTION
    return HuggingFaceEmbeddings(
        model_name=settings.embedding_model,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
        query_encode_kwargs=query_kwargs,
    )


def _client() -> chromadb.ClientAPI:
    settings.vectorstore_dir.mkdir(parents=True, exist_ok=True)
    return chromadb.PersistentClient(path=str(settings.vectorstore_dir))


def get_vectorstore() -> Chroma:
    return Chroma(
        client=_client(),
        collection_name=settings.collection_name,
        embedding_function=get_embeddings(),
        collection_metadata={"hnsw:space": "cosine"},
    )


def reset_vectorstore() -> None:
    client = _client()
    if settings.collection_name in [c.name for c in client.list_collections()]:
        client.delete_collection(settings.collection_name)


def load_all_chunks() -> list[Document]:
    """Read every stored chunk back (used to build the in-memory BM25 index)."""
    client = _client()
    if settings.collection_name not in [c.name for c in client.list_collections()]:
        return []
    data = client.get_collection(settings.collection_name).get(include=["documents", "metadatas"])
    return [
        Document(page_content=text, metadata=meta or {})
        for text, meta in zip(data["documents"], data["metadatas"])
    ]
