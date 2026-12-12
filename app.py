"""
Streamlit chat UI for KnowledgeHub-AI.
"""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

# Guard: stop with a clear message if launched with a Python other than the
# project's .venv (e.g. a global install that lacks the RAG dependencies).
_VENV_DIR = (Path(__file__).resolve().parent / ".venv").resolve()
if Path(sys.prefix).resolve() != _VENV_DIR:
    st.error(
        f"KnowledgeHub-AI is running on the wrong Python:\n\n`{sys.executable}`\n\n"
        "Stop this server (Ctrl+C) and start it with the project's environment:\n\n"
        "```\n.\\run.ps1\n```\n"
        "or\n\n"
        "```\n.\\.venv\\Scripts\\python.exe -m streamlit run app.py\n```"
    )
    st.stop()

from google.genai import errors as genai_errors

from rag.config import settings
from rag.ingestion import SUPPORTED_EXTENSIONS, build_index
from rag.llm import LLMConfigError
from rag.pipeline import ConversationMemory, RAGPipeline

st.set_page_config(page_title="KnowledgeHub-AI", page_icon="📚", layout="wide")


@st.cache_resource(show_spinner="Loading embedding and reranking models...")
def get_pipeline() -> RAGPipeline:
    return RAGPipeline()


def init_state() -> None:
    st.session_state.setdefault("memory", ConversationMemory())
    st.session_state.setdefault("messages", [])  # what the UI shows, incl. sources


def render_sources(sources: list[dict], search_query: str | None = None) -> None:
    if not sources:
        return
    with st.expander(f"Sources ({len(sources)})"):
        if search_query:
            st.caption(f"Search query: _{search_query}_")
        for i, src in enumerate(sources, start=1):
            st.markdown(f"**[{i}] {src['citation']}** — relevance {src['relevance']:.2f}")
            st.caption(src["preview"])


# --- sidebar -----------------------------------------------------------------
def sidebar(pipeline: RAGPipeline) -> None:
    with st.sidebar:
        st.header("Knowledge base")
        st.metric("Indexed chunks", pipeline.retriever.chunk_count)

        uploads = st.file_uploader(
            "Add documents", type=[e.lstrip(".") for e in SUPPORTED_EXTENSIONS], accept_multiple_files=True
        )
        if st.button("Save & rebuild index", type="primary", use_container_width=True):
            settings.documents_dir.mkdir(parents=True, exist_ok=True)
            for f in uploads or []:
                (settings.documents_dir / f.name).write_bytes(f.getbuffer())
            with st.spinner("Indexing documents..."):
                try:
                    stats = build_index()
                except (FileNotFoundError, ValueError) as exc:
                    st.error(str(exc))
                else:
                    pipeline.retriever.refresh()
                    st.success(f"Indexed {len(stats['files'])} files → {stats['chunks']} chunks")
                    for err in stats["errors"]:
                        st.warning(err)

        if st.button("Clear conversation", use_container_width=True):
            st.session_state.memory.clear()
            st.session_state.messages = []
            st.rerun()

        with st.expander("Settings"):
            st.caption(
                f"Answer model: `{settings.llm_model}` (thinking: {settings.answer_thinking_level})  \n"
                f"Rewrite model: `{settings.rewrite_model}`  \n"
                f"Embeddings: `{settings.embedding_model}`  \n"
                f"Reranker: `{settings.reranker_model}`  \n"
                f"Retrieval: vector k={settings.vector_k}, BM25 k={settings.bm25_k}, "
                f"top-n={settings.rerank_top_n}, min relevance={settings.min_relevance}  \n"
                f"Memory: last {settings.memory_window} exchanges"
            )


# --- main ----------------------------------------------------------------------
def main() -> None:
    init_state()
    pipeline = get_pipeline()
    sidebar(pipeline)

    st.title("📚 KnowledgeHub-AI")
    st.caption("Ask about leave, travel, IT security, benefits, conduct and other company policies.")

    if pipeline.retriever.chunk_count == 0:
        st.info("The knowledge base is empty. Add documents in the sidebar and click **Save & rebuild index**.")

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            render_sources(msg.get("sources", []), msg.get("search_query"))

    question = st.chat_input("Ask a question about company policies...")
    if not question:
        return

    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching documents..."):
                response = pipeline.ask(question, st.session_state.memory)
            answer = st.write_stream(response.text_stream())
        except LLMConfigError as exc:
            st.error(str(exc))
            return
        except genai_errors.ClientError as exc:
            if exc.code in (401, 403):
                st.error("Gemini API authentication failed. Check GEMINI_API_KEY in your .env file.")
            elif exc.code == 429:
                st.error("The Gemini API quota or rate limit was reached. Please wait a moment and try again.")
            else:
                st.error(f"Gemini API error ({exc.code}): {exc.message}")
            return
        except genai_errors.ServerError as exc:
            st.error(f"The Gemini service is temporarily unavailable ({exc.code}). Please try again shortly.")
            return

        sources = [
            {
                "citation": c.citation,
                "relevance": c.relevance or 0.0,
                "preview": c.document.page_content[:300] + ("..." if len(c.document.page_content) > 300 else ""),
            }
            for c in response.chunks
        ]
        search_query = response.search_query if response.search_query != question else None
        render_sources(sources, search_query)

    answer_text = answer if isinstance(answer, str) else response.answer
    st.session_state.memory.add(question, answer_text)
    st.session_state.messages.append(
        {"role": "assistant", "content": answer_text, "sources": sources, "search_query": search_query}
    )


main()
