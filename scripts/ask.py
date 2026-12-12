"""Ask questions from the terminal (useful for quick checks without the UI).

Usage:
    python scripts/ask.py "How many casual leaves do I get?"
    python scripts/ask.py --retrieve-only "laptop encryption"   # no Gemini call
    python scripts/ask.py                                       # interactive chat
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rag.pipeline import ConversationMemory, RAGPipeline  # noqa: E402
from rag.retrieval import HybridRetriever  # noqa: E402


def show_retrieval(retriever: HybridRetriever, query: str) -> None:
    for i, c in enumerate(retriever.retrieve(query), start=1):
        print(f"[{i}] {c.citation}  relevance={c.relevance:.3f}  "
              f"vector_rank={c.vector_rank}  bm25_rank={c.bm25_rank}")
        print("    " + c.document.page_content[:160].replace("\n", " ") + "...")


def answer(pipeline: RAGPipeline, memory: ConversationMemory, question: str) -> None:
    response = pipeline.ask(question, memory)
    if response.search_query != question:
        print(f"(search query: {response.search_query})")
    for text in response.text_stream():
        print(text, end="", flush=True)
    print()
    for i, c in enumerate(response.chunks, start=1):
        print(f"  [{i}] {c.citation} (relevance {c.relevance:.2f})")
    memory.add(question, response.answer)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?")
    parser.add_argument("--retrieve-only", action="store_true", help="show retrieved chunks; skip Gemini")
    args = parser.parse_args()

    retriever = HybridRetriever()
    if retriever.chunk_count == 0:
        sys.exit("Index is empty - run `python scripts/ingest.py` first.")

    if args.retrieve_only:
        show_retrieval(retriever, args.question or input("Query: "))
        return

    pipeline, memory = RAGPipeline(retriever), ConversationMemory()
    if args.question:
        answer(pipeline, memory, args.question)
        return
    while (q := input("\nYou: ").strip()) not in {"", "exit", "quit"}:
        answer(pipeline, memory, q)


if __name__ == "__main__":
    main()
