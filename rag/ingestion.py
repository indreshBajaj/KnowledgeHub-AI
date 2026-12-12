"""Document ingestion: load -> chunk -> embed -> store in a local Chroma vector database."""

from __future__ import annotations

import logging
from pathlib import Path

from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader, TextLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from .config import settings
from .vectorstore import get_vectorstore, reset_vectorstore

logger = logging.getLogger(__name__)

# File extension -> LangChain loader factory
LOADERS = {
    ".pdf": lambda p: PyPDFLoader(str(p)),
    ".docx": lambda p: Docx2txtLoader(str(p)),
    ".md": lambda p: TextLoader(str(p), encoding="utf-8"),
    ".txt": lambda p: TextLoader(str(p), encoding="utf-8"),
}
SUPPORTED_EXTENSIONS = tuple(LOADERS)


def load_documents(folder: Path | None = None) -> tuple[list[Document], list[str]]:
    """Load every supported file in `folder`. Returns (documents, errors)."""
    folder = folder or settings.documents_dir
    if not folder.exists():
        raise FileNotFoundError(f"Documents folder not found: {folder}")

    documents: list[Document] = []
    errors: list[str] = []
    for path in sorted(folder.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in LOADERS:
            continue
        try:
            pages = LOADERS[path.suffix.lower()](path).load()
        except Exception as exc:  # a corrupt file should not stop the whole ingestion
            errors.append(f"{path.name}: {exc}")
            logger.exception("Failed to load %s", path)
            continue
        for page in pages:
            if not page.page_content.strip():
                continue
            page.metadata = {
                "source": path.name,
                "file_type": path.suffix.lower().lstrip("."),
                # PyPDFLoader gives a 0-based page; other formats have no pages.
                "page": int(page.metadata["page"]) + 1 if "page" in page.metadata else 0,
            }
            documents.append(page)
    return documents, errors


def split_documents(documents: list[Document]) -> list[Document]:
    """Split documents into overlapping chunks, preferring paragraph and sentence boundaries."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
        separators=["\n## ", "\n\n", "\n", ". ", " ", ""],
        add_start_index=True,
    )
    chunks = splitter.split_documents(documents)
    for i, chunk in enumerate(chunks):
        chunk.metadata["chunk_id"] = f"{chunk.metadata['source']}::p{chunk.metadata['page']}::{i}"
    return chunks


def build_index(folder: Path | None = None) -> dict:
    """Rebuild the vector index from scratch. Returns ingestion statistics."""
    documents, errors = load_documents(folder)
    if not documents:
        raise ValueError(
            f"No readable documents found in {folder or settings.documents_dir}. "
            f"Supported formats: {', '.join(SUPPORTED_EXTENSIONS)}"
        )
    chunks = split_documents(documents)

    reset_vectorstore()
    store = get_vectorstore()
    store.add_documents(chunks, ids=[c.metadata["chunk_id"] for c in chunks])

    files = sorted({d.metadata["source"] for d in documents})
    return {"files": files, "pages": len(documents), "chunks": len(chunks), "errors": errors}
