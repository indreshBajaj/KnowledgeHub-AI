"""Generate the demo corpus (PDF, DOCX, Markdown and TXT) into data/documents.

Usage:
    python scripts/generate_sample_docs.py
"""

from pathlib import Path

from docx import Document
from fpdf import FPDF

from sample_content import COMPANY, DOCUMENTS

OUT_DIR = Path(__file__).resolve().parent.parent / "data" / "documents"


def write_pdf(path: Path, doc: dict) -> None:
    pdf = FPDF(format="A4")
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.set_margins(20, 18, 20)
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.multi_cell(0, 9, f"{COMPANY}\n{doc['title']}", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "I", 9)
    pdf.multi_cell(0, 6, doc["version"], new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    for heading, paragraphs in doc["sections"]:
        pdf.set_font("Helvetica", "B", 12)
        pdf.multi_cell(0, 7, heading, new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 10.5)
        for para in paragraphs:
            pdf.multi_cell(0, 5.5, para, new_x="LMARGIN", new_y="NEXT")
            pdf.ln(1.5)
        pdf.ln(2)
    pdf.output(str(path))


def write_docx(path: Path, doc: dict) -> None:
    d = Document()
    d.add_heading(f"{COMPANY} - {doc['title']}", level=0)
    d.add_paragraph().add_run(doc["version"]).italic = True
    for heading, paragraphs in doc["sections"]:
        d.add_heading(heading, level=1)
        for para in paragraphs:
            if para.startswith("- "):
                d.add_paragraph(para[2:], style="List Bullet")
            else:
                d.add_paragraph(para)
    d.save(str(path))


def write_markdown(path: Path, doc: dict) -> None:
    lines = [f"# {COMPANY} - {doc['title']}", "", f"_{doc['version']}_", ""]
    for heading, paragraphs in doc["sections"]:
        lines += [f"## {heading}", ""]
        for para in paragraphs:
            lines += [para, ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_text(path: Path, doc: dict) -> None:
    title = f"{COMPANY} - {doc['title']}".upper()
    lines = [title, "=" * len(title), doc["version"], ""]
    for heading, paragraphs in doc["sections"]:
        lines += [heading.upper(), "-" * len(heading)]
        for para in paragraphs:
            lines += [para, ""]
    path.write_text("\n".join(lines), encoding="utf-8")


WRITERS = {".pdf": write_pdf, ".docx": write_docx, ".md": write_markdown, ".txt": write_text}


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for filename, doc in DOCUMENTS.items():
        path = OUT_DIR / filename
        WRITERS[path.suffix](path, doc)
        print(f"wrote data/documents/{filename}")


if __name__ == "__main__":
    main()
