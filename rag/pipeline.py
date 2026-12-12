"""End-to-end RAG flow: memory -> query rewrite -> hybrid retrieval + rerank -> grounded answer."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass, field

from .config import settings
from .llm import AnswerStream, rewrite_query
from .retrieval import HybridRetriever, RetrievedChunk

NOT_FOUND_MESSAGE = (
    "I couldn't find anything about that in the company documents I have access to. "
    "Try rephrasing, or contact HR or the IT helpdesk for help."
)


@dataclass
class RAGResponse:
    question: str
    search_query: str
    chunks: list[RetrievedChunk]
    stream: AnswerStream | None = None  # None when nothing relevant was retrieved
    _static_text: str = field(default="", repr=False)

    @property
    def found(self) -> bool:
        return self.stream is not None

    def text_stream(self) -> Iterator[str]:
        if self.stream is None:
            yield self._static_text
        else:
            yield from self.stream

    @property
    def answer(self) -> str:
        return self.stream.text if self.stream is not None else self._static_text


class ConversationMemory:
    """Keeps the last N user/assistant exchanges as plain text (without retrieved context)."""

    def __init__(self, window: int | None = None) -> None:
        self.window = window if window is not None else settings.memory_window
        self.turns: list[dict] = []

    def add(self, question: str, answer: str) -> None:
        self.turns += [{"role": "user", "content": question}, {"role": "assistant", "content": answer}]

    def recent(self) -> list[dict]:
        return self.turns[-2 * self.window:] if self.window > 0 else []

    def clear(self) -> None:
        self.turns.clear()


class RAGPipeline:
    def __init__(self, retriever: HybridRetriever | None = None) -> None:
        self.retriever = retriever or HybridRetriever()

    def ask(self, question: str, memory: ConversationMemory) -> RAGResponse:
        history = memory.recent()
        search_query = rewrite_query(question, history)
        chunks = self.retriever.retrieve(search_query)
        if not chunks:
            # Nothing relevant: answer directly, without spending an LLM call.
            return RAGResponse(question, search_query, [], None, NOT_FOUND_MESSAGE)
        return RAGResponse(question, search_query, chunks, AnswerStream(question, chunks, history))
