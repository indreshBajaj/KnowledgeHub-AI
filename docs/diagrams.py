"""Draw the figures used in the technical workflow PDF (written to docs/images/).

Usage:
    python docs/diagrams.py            # diagrams + live reranker chart (loads local models)
    python docs/diagrams.py --no-live  # diagrams only
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Polygon  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "images"

# Palette (validated reference palette, light mode)
INK, INK2 = "#0b0b0b", "#52514e"
SURFACE = "#fcfcfb"
BLUE, BLUE_FILL = "#2a78d6", "#e3eefb"       # local application components
ORANGE, ORANGE_FILL = "#d95926", "#fde9df"   # external service (Gemini API)
GRAY, GRAY_FILL = "#7a7974", "#f0efec"       # data stores
AQUA, AQUA_FILL = "#199e70", "#dcf3ea"       # people / entry points
DROP = "#c3c2b7"

STYLES = {
    "app": (BLUE, BLUE_FILL),
    "ext": (ORANGE, ORANGE_FILL),
    "data": (GRAY, GRAY_FILL),
    "user": (AQUA, AQUA_FILL),
}

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK})


def canvas(w: float, h: float, scale: float = 0.85):
    fig, ax = plt.subplots(figsize=(w * scale, h * scale))
    fig.patch.set_facecolor(SURFACE)
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, title, sub="", kind="app", fs=9.5):
    ec, fc = STYLES[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=fc, ec=ec, lw=1.4))
    if sub:
        ax.text(x + w / 2, y + h * 0.66, title, ha="center", va="center", fontsize=fs, weight="bold")
        ax.text(x + w / 2, y + h * 0.30, sub, ha="center", va="center", fontsize=fs - 1.5, color=INK2,
                linespacing=1.25)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=fs, weight="bold")
    return (x, y, w, h)


def diamond(ax, cx, cy, w, h, text):
    ax.add_patch(Polygon([(cx, cy + h / 2), (cx + w / 2, cy), (cx, cy - h / 2), (cx - w / 2, cy)],
                         closed=True, fc="#fff6dc", ec="#c98500", lw=1.4))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=9, weight="bold")


def arrow(ax, p1, p2, label="", color=INK2, both=False, label_offset=(0, 0.12), fs=7.5, rad=0.0):
    ax.annotate("", xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle="<|-|>" if both else "-|>", color=color, lw=1.2,
                                shrinkA=2, shrinkB=2, mutation_scale=11,
                                connectionstyle=f"arc3,rad={rad}"))
    if label:
        mx, my = (p1[0] + p2[0]) / 2 + label_offset[0], (p1[1] + p2[1]) / 2 + label_offset[1]
        ax.text(mx, my, label, ha="center", va="bottom", fontsize=fs, color=INK2,
                bbox=dict(fc=SURFACE, ec="none", pad=0.6))


def legend(ax, x, y, items):
    for i, (kind, label) in enumerate(items):
        ec, fc = STYLES[kind]
        ax.add_patch(FancyBboxPatch((x + i * 2.6, y), 0.35, 0.25, boxstyle="round,pad=0.01", fc=fc, ec=ec))
        ax.text(x + i * 2.6 + 0.5, y + 0.125, label, va="center", fontsize=8, color=INK2)


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor=SURFACE)
    plt.close(fig)
    print(f"wrote docs/images/{name}")


# Edge helpers: points on box sides
def top(b): return (b[0] + b[2] / 2, b[1] + b[3])
def bottom(b): return (b[0] + b[2] / 2, b[1])
def left(b): return (b[0], b[1] + b[3] / 2)
def right(b): return (b[0] + b[2], b[1] + b[3] / 2)


# ------------------------------------------------------------------------------------------
def fig_architecture():
    fig, ax = canvas(13, 8)
    user = box(ax, 0.3, 6.3, 2.2, 1.0, "Employee", "web browser", "user")
    ui = box(ax, 3.3, 6.3, 2.8, 1.0, "Streamlit UI", "app.py", "app")
    cli = box(ax, 3.3, 4.9, 2.8, 1.0, "Terminal CLI", "scripts/ask.py", "app")
    pipe = box(ax, 7.0, 5.5, 2.8, 1.3, "RAG pipeline", "rag/pipeline.py\n+ conversation memory", "app")
    gem = box(ax, 10.5, 5.5, 2.3, 1.3, "Google Gemini API", "3.5-flash: answers\n3.5-flash-lite: rewrite", "ext")
    llm = box(ax, 10.5, 3.4, 2.3, 1.1, "LLM client", "rag/llm.py", "app")
    ret = box(ax, 7.0, 3.4, 2.8, 1.1, "Hybrid retriever", "rag/retrieval.py", "app")
    chroma = box(ax, 4.0, 1.0, 2.6, 1.2, "Chroma vector DB", "./vectorstore\ncosine HNSW", "data")
    bm25 = box(ax, 7.1, 1.0, 2.6, 1.2, "BM25 index", "in memory,\nbuilt at startup", "data")
    models = box(ax, 10.2, 1.0, 2.6, 1.2, "Local models (CPU)", "BGE-small embeddings\nMiniLM cross-encoder", "data")
    docs = box(ax, 0.3, 3.4, 2.4, 1.2, "Source documents", "data/documents\nPDF · DOCX · MD · TXT", "data")
    ing = box(ax, 0.3, 1.0, 2.6, 1.2, "Ingestion", "rag/ingestion.py\nscripts/ingest.py", "app")

    arrow(ax, right(user), left(ui), "question")
    arrow(ax, right(ui), (pipe[0], pipe[1] + 1.0))
    arrow(ax, right(cli), (pipe[0], pipe[1] + 0.3))
    arrow(ax, bottom(pipe), top(ret), "retrieve", label_offset=(0.45, -0.1))
    arrow(ax, top(llm), bottom(gem), "HTTPS", both=True, label_offset=(0.45, -0.1))
    arrow(ax, (pipe[0] + pipe[2], pipe[1] + 0.3), (llm[0], llm[1] + 0.8), "rewrite /\nanswer",
          label_offset=(0.05, -0.05))
    arrow(ax, (ret[0] + 0.4, ret[1]), (chroma[0] + chroma[2] - 0.4, chroma[1] + chroma[2] - 1.4), "vector search",
          label_offset=(-0.6, 0))
    arrow(ax, bottom(ret), top(bm25), "keyword search", label_offset=(0.0, -0.05))
    arrow(ax, (ret[0] + ret[2] - 0.3, ret[1]), (models[0] + 0.5, models[1] + models[3]), "rerank", label_offset=(0.3, 0))
    arrow(ax, bottom(docs), top(ing), "load & chunk", label_offset=(0.7, -0.1))
    arrow(ax, right(ing), left(chroma), "embed & store")
    ax.annotate("", xy=(bm25[0], bm25[1] + 0.35), xytext=(chroma[0] + chroma[2], chroma[1] + 0.35),
                arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.0, ls="--", mutation_scale=10))
    ax.text((chroma[0] + chroma[2] + bm25[0]) / 2, chroma[1] + 0.5, "chunks", ha="center", fontsize=7, color=INK2)
    legend(ax, 0.3, 0.2, [("user", "User"), ("app", "Application code"), ("data", "Local data / models"),
                          ("ext", "External service")])
    save(fig, "fig1_architecture.png")


def fig_ingestion():
    fig, ax = canvas(13, 5.6)
    w, h, y1, y2 = 2.1, 1.25, 3.6, 0.9
    xs = [0.3, 2.85, 5.4, 7.95, 10.5]
    row1 = [("1. Scan folder", "data/documents\n(recursive)"),
            ("2. Load file", "PyPDF · Docx2txt\nTextLoader (UTF-8)"),
            ("3. Normalise", "drop empty pages\nsource · type · page"),
            ("4. Split", "800 chars, 150 overlap\nheading > para > line"),
            ("5. Chunk IDs", "file::p<page>::<n>")]
    row2 = [("6. Reset collection", "full rebuild\n(delete + recreate)"),
            ("7. Embed", "BGE-small-en-v1.5\nnormalised, CPU"),
            ("8. Store", "Chroma persistent\ncollection"),
            ("9. Report", "files · pages · chunks\nper-file errors")]
    b1 = [box(ax, x, y1, w, h, t, s, "app", fs=9) for x, (t, s) in zip(xs, row1)]
    xs2 = [10.5, 7.95, 5.4, 2.85]
    b2 = [box(ax, x, y2, w, h, t, s, "data" if "Store" in t else "app", fs=9) for x, (t, s) in zip(xs2, row2)]
    for a, b in zip(b1, b1[1:]):
        arrow(ax, right(a), left(b))
    arrow(ax, bottom(b1[-1]), top(b2[0]))
    for a, b in zip(b2, b2[1:]):
        arrow(ax, left(a), right(b))
    ax.text(0.3 + w / 2, y2 + h / 2 + 0.25, "Triggered by", ha="center", fontsize=8, color=INK2, weight="bold")
    ax.text(0.3 + w / 2, y2 + h / 2 - 0.2, "scripts/ingest.py\nor sidebar\n\"Save & rebuild index\"",
            ha="center", va="center", fontsize=7.5, color=INK2)
    ax.text(6.5, 5.25, "A corrupt file is logged and skipped; it never stops the run.",
            ha="center", fontsize=8, color=INK2, style="italic")
    save(fig, "fig2_ingestion.png")


def fig_query():
    fig, ax = canvas(11, 15.5, scale=0.72)
    cx, w, h = 5.5, 6.2, 0.95
    x = cx - w / 2

    def step(y, t, s="", kind="app"):
        return box(ax, x, y, w, h, t, s, kind, fs=9.5)

    q = step(14.2, "Employee asks a question", "Streamlit chat input / CLI", "user")
    mem = step(12.8, "Load conversation memory", "last 6 exchanges (question + answer text)")
    rw = step(11.4, "Rewrite follow-up into standalone query", "gemini-3.5-flash-lite · skipped if no history", "ext")
    vec = box(ax, 0.6, 9.7, 4.4, h, "Vector search", "Chroma · BGE query embedding · top 10", "app", fs=9.5)
    kw = box(ax, 6.0, 9.7, 4.4, h, "Keyword search", "BM25 over all chunks · top 10", "app", fs=9.5)
    rrf = step(8.3, "Reciprocal Rank Fusion", "score = sum of 1 / (60 + rank)")
    rr = step(6.9, "Cross-encoder rerank", "ms-marco-MiniLM-L-6-v2 → relevance 0–1")
    flt = step(5.5, "Filter & cut", "keep relevance ≥ 0.05, top 4 chunks")
    diamond(ax, cx, 4.35, 3.2, 1.1, "Any chunks left?")
    nf = box(ax, 7.6, 2.4, 3.1, 1.0, "Not-found reply", "no LLM call", "data", fs=9)
    gen = box(ax, 0.3, 2.3, 5.2, 1.2, "Grounded answer generation",
              "gemini-3.5-flash · system rules +\n<documents> + history · streamed", "ext", fs=9.5)
    out = step(0.6, "Show answer + sources, save to memory", "[n] citations · relevance per source", "user")

    arrow(ax, bottom(q), top(mem))
    arrow(ax, bottom(mem), top(rw))
    arrow(ax, (cx - 1.2, rw[1]), top(vec))
    arrow(ax, (cx + 1.2, rw[1]), top(kw))
    arrow(ax, bottom(vec), (cx - 1.2, rrf[1] + h))
    arrow(ax, bottom(kw), (cx + 1.2, rrf[1] + h))
    arrow(ax, bottom(rrf), top(rr))
    arrow(ax, bottom(rr), top(flt))
    arrow(ax, bottom(flt), (cx, 4.9))
    arrow(ax, (cx + 1.6, 4.35), (nf[0] + nf[2] / 2, nf[1] + nf[3]), "no", label_offset=(0.5, 0.0), rad=-0.25)
    arrow(ax, (cx - 1.6, 4.35), (gen[0] + gen[2] / 2, gen[1] + gen[3]), "yes", label_offset=(-0.5, 0.0), rad=0.25)
    arrow(ax, bottom(gen), (cx - 1.0, out[1] + h))
    arrow(ax, bottom(nf), (cx + 1.0, out[1] + h))
    save(fig, "fig3_query_workflow.png")


def fig_rrf():
    fig, ax = canvas(13, 6.2)
    ax.text(1.6, 5.75, "Vector ranking", ha="center", fontsize=10, weight="bold")
    ax.text(5.0, 5.75, "BM25 ranking", ha="center", fontsize=10, weight="bold")
    ax.text(9.6, 5.75, "Fused ranking (k = 60)", ha="center", fontsize=10, weight="bold")
    vec = ["A", "B", "C", "D"]
    kw = ["B", "E", "A", "F"]
    for i, c in enumerate(vec):
        box(ax, 0.6, 4.7 - i * 1.05, 2.0, 0.8, f"#{i + 1}  chunk {c}", kind="app", fs=9)
    for i, c in enumerate(kw):
        box(ax, 4.0, 4.7 - i * 1.05, 2.0, 0.8, f"#{i + 1}  chunk {c}", kind="data", fs=9)
    scores = {}
    for lst in (vec, kw):
        for r, c in enumerate(lst, 1):
            scores[c] = scores.get(c, 0) + 1 / (60 + r)
    fused = sorted(scores.items(), key=lambda kv: -kv[1])
    for i, (c, s) in enumerate(fused):
        both = c in vec and c in kw
        b = box(ax, 7.6, 5.05 - i * 0.82, 4.0, 0.64,
                f"chunk {c}   {s:.4f}" + ("   (both lists)" if both else ""), kind="ext" if both else "app", fs=8.5)
    ax.text(3.3, 3.1, "+", ha="center", va="center", fontsize=22, color=INK2, weight="bold")
    ax.annotate("", xy=(7.45, 3.1), xytext=(6.2, 3.1),
                arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.6, mutation_scale=16))
    ax.text(6.82, 3.3, "RRF", ha="center", va="bottom", fontsize=8.5, color=INK2, weight="bold")
    ax.text(6.5, 0.5, "Chunk B: 1/(60+2) + 1/(60+1) = 0.0325, ranked first because both retrievers found it. "
                      "Scores are rank-based, so cosine similarity and BM25 never need calibrating against each other.",
            ha="center", fontsize=8, color=INK2, wrap=True)
    save(fig, "fig4_rrf.png")


def fig_sequence():
    actors = ["Employee", "Streamlit UI", "RAG pipeline", "Gemini\nflash-lite", "Hybrid\nretriever", "Gemini\nflash"]
    kinds = ["user", "app", "app", "ext", "app", "ext"]
    fig, ax = canvas(13, 8.4)
    ax.set_ylim(0.3, 8.4)
    xs = [1.0 + i * 2.2 for i in range(len(actors))]
    for x, a, k in zip(xs, actors, kinds):
        box(ax, x - 0.9, 7.4, 1.8, 0.8, a, kind=k, fs=8.5)
        ax.plot([x, x], [0.5, 7.4], color=DROP, lw=1, ls="--", zorder=0)
    msgs = [
        (0, 1, "\"Can I carry them forward?\""),
        (1, 2, "ask(question, memory)"),
        (2, 3, "history + follow-up"),
        (3, 2, "\"Can casual leaves be carried forward?\""),
        (2, 4, "retrieve(standalone query)"),
        (4, 2, "top chunks + relevance"),
        (2, 5, "rules + <documents> + history + question"),
        (5, 1, "answer tokens, streamed through the pipeline"),
        (1, 0, "answer + [n] citations + sources"),
        (1, 2, "memory.add(question, answer)"),
    ]
    y = 6.8
    for i, (a, b, label) in enumerate(msgs, 1):
        dashed = a > b
        ax.annotate("", xy=(xs[b], y), xytext=(xs[a], y),
                    arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.1, ls="--" if dashed else "-",
                                    mutation_scale=10))
        ax.text((xs[a] + xs[b]) / 2, y + 0.07, f"{i}. {label}", ha="center", va="bottom", fontsize=7.3,
                bbox=dict(fc=SURFACE, ec="none", pad=0.4))
        y -= 0.62
    save(fig, "fig5_followup_sequence.png")


def fig_rerank_live(query: str = "Can casual leaves be carried forward to next year?"):
    """Real reranker scores for every fused candidate of one query (loads local models)."""
    sys.path.insert(0, str(ROOT))
    from rag.config import settings
    from rag.retrieval import HybridRetriever, _to_unit_interval, get_reranker, reciprocal_rank_fusion

    r = HybridRetriever()
    vdocs, kdocs = r._vector_search(query), r._bm25_search(query)
    by_id = {d.metadata["chunk_id"]: d for d in vdocs + kdocs}
    fused = reciprocal_rank_fusion([[d.metadata["chunk_id"] for d in vdocs], [d.metadata["chunk_id"] for d in kdocs]],
                                   k=settings.rrf_k)
    ids = sorted(fused, key=fused.get, reverse=True)
    scores = _to_unit_interval([float(s) for s in get_reranker().predict(
        [(query, by_id[i].page_content) for i in ids])])
    rows = sorted(zip(ids, scores), key=lambda t: -t[1])

    kept = {cid for cid, s in rows[: settings.rerank_top_n] if s >= settings.min_relevance}
    labels = [f"{cid.split('::')[0].rsplit('.', 1)[0]} · chunk {cid.split('::')[-1]}" for cid, _ in rows]
    vals = [s for _, s in rows]
    fig, ax = plt.subplots(figsize=(9, 0.32 * len(rows) + 1.4))
    fig.patch.set_facecolor(SURFACE)
    ax.set_facecolor(SURFACE)
    colors = [BLUE if cid in kept else DROP for cid, _ in rows]
    lo = min(vals) / 3
    for i, (v, c) in enumerate(zip(vals, colors)):  # dot plot: log scale has no zero baseline for bars
        ax.plot([lo, v], [i, i], color="#e6e5e0", lw=1, zorder=1)
    ax.scatter(vals, range(len(rows)), s=60, c=colors, edgecolors=SURFACE, linewidths=1.5, zorder=3)
    ax.set_yticks(range(len(rows)), labels, fontsize=8, color=INK)
    ax.invert_yaxis()
    ax.set_xscale("log")
    ax.set_xlim(lo, 3)
    ax.axvline(settings.min_relevance, color=INK2, lw=1, ls="--", zorder=2)
    ax.text(settings.min_relevance * 1.1, len(rows) - 0.6, f"threshold {settings.min_relevance}",
            fontsize=8, color=INK2, va="bottom")
    for i, v in enumerate(vals):
        ax.text(v * 1.35, i, f"{v:.2f}" if v >= 0.01 else f"{v:.0e}", va="center", fontsize=7.5, color=INK2)
    ax.set_xlabel("Cross-encoder relevance (log scale)", fontsize=8.5, color=INK2)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(DROP)
    ax.tick_params(colors=INK2, labelsize=8)
    ax.grid(axis="x", color="#e6e5e0", lw=0.6)
    ax.set_axisbelow(True)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=BLUE, label="sent to Gemini"), Patch(color=DROP, label="dropped")],
              loc="center right", fontsize=8, frameon=False)
    ax.set_title(f"Query: “{query}” — {len(rows)} fused candidates", fontsize=9.5, loc="left", color=INK)
    save(fig, "fig6_rerank_scores.png")
    return query, rows, kept


if __name__ == "__main__":
    fig_architecture()
    fig_ingestion()
    fig_query()
    fig_rrf()
    fig_sequence()
    if "--no-live" not in sys.argv:
        fig_rerank_live()
