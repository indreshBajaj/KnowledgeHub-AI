# KnowledgeHub-AI (Advanced RAG)

A chat assistant that answers employee questions about internal policies (leave, travel, IT security, benefits, code of conduct, remote work and more). Every answer comes only from your company documents and cites its sources.

## How it works

```
question ─► query rewrite (Gemini Flash-Lite; uses chat memory to resolve follow-ups)
         ─► hybrid retrieval:  Chroma vector search (BGE embeddings)  +  BM25 keyword search
         ─► Reciprocal Rank Fusion
         ─► cross-encoder rerank (ms-marco MiniLM) ─► drop chunks below MIN_RELEVANCE
         ─► nothing relevant?  → "not found" reply, no LLM call
         ─► Gemini answers from the top chunks only, with [n] citations (streamed)
```

| Stage | Why it's there |
|---|---|
| Hybrid search | Vector search catches paraphrases; BM25 catches exact terms (policy names, form numbers, acronyms). |
| RRF | Merges the two rankings without having to calibrate their scores against each other. |
| Reranker | A cross-encoder reads the query and each chunk together, which is far more precise than embedding similarity. |
| Relevance threshold | Stops the model from answering out-of-scope questions with weakly related text. |
| Query rewriting | "What about for managers?" becomes a standalone query before retrieval. |
| Grounded prompt | Answers use only the excerpts and cite them. Excerpts are treated as data, not instructions. |

Embeddings and reranking run locally on CPU. The models download from Hugging Face on first run (about 200 MB) and are cached after that. Only the final answer and the query rewrite call the Google Gemini API.

## Project layout

```
app.py                     Streamlit chat UI
rag/config.py              All settings (overridable via .env)
rag/ingestion.py           Load PDF/DOCX/MD/TXT → chunk → index
rag/vectorstore.py         Embeddings + persistent Chroma store
rag/retrieval.py           BM25 + vector + RRF + cross-encoder rerank
rag/llm.py                 Gemini: query rewrite + cited answer streaming
rag/pipeline.py            End-to-end flow + conversation memory
scripts/generate_sample_docs.py   Builds a demo corpus (fictional company)
scripts/ingest.py          Rebuilds the index from data/documents
scripts/ask.py             Terminal Q&A / retrieval debugging
tests/test_core.py         Offline unit tests
docs/Technical_Workflow_Documentation.pdf   Technical workflows, config, runbook (with diagrams)
docs/diagrams.py, docs/build_pdf.py         Regenerate the figures and the PDF
```

## Setup (Windows, PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

copy .env.example .env        # then set GEMINI_API_KEY in .env
```

## Run

```powershell
python scripts/generate_sample_docs.py   # optional: demo documents in data/documents
python scripts/ingest.py                 # build the index
streamlit run app.py                     # open http://localhost:8501
```

To use your own documents, put PDF, DOCX, MD or TXT files in `data/documents/` and run `scripts/ingest.py` again. You can also upload them from the app sidebar and click **Save & rebuild index**. A rebuild replaces the whole index.

Debugging from the terminal:

```powershell
python scripts/ask.py --retrieve-only "laptop encryption"    # see what retrieval returns (no API call)
python scripts/ask.py "How many casual leaves do I get?"
python -m pytest -q                                          # offline tests
```

## Configuration

Every setting in [rag/config.py](rag/config.py) can be overridden in `.env` (see [.env.example](.env.example)). The most useful ones:

| Variable | Default | Notes |
|---|---|---|
| `LLM_MODEL` | `gemini-3.5-flash` | Model that writes answers. |
| `REWRITE_MODEL` | `gemini-3.5-flash-lite` | Fast model for rewriting follow-up questions. |
| `ANSWER_THINKING_LEVEL` | `medium` | `minimal`/`low` for speed; `high` for harder, multi-document questions. |
| `RERANK_TOP_N` | `4` | Chunks passed to Gemini. |
| `MIN_RELEVANCE` | `0.05` | Raise it if out-of-scope questions get weak answers. Lower it if valid questions return "not found". |
| `CHUNK_SIZE` / `CHUNK_OVERLAP` | `800` / `150` | Characters. Re-run ingestion after changing. |
| `MEMORY_WINDOW` | `6` | Past exchanges sent with each request. |

## Notes and limits

- **Data handling:** document excerpts and questions are sent to the Google Gemini API to produce answers. Check this against your organisation's data-classification policy before you index confidential material.
- Scanned (image-only) PDFs have no text layer and will be skipped. Run OCR on them first.
- The index is local (`vectorstore/`) and single-user. For multi-user deployment, run Chroma as a server and add authentication in front of the app.
- The demo corpus describes a fictional company. Its policy figures are illustrative only.
