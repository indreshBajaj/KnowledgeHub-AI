"""Build (or rebuild) the vector index from data/documents.

Usage:
    python scripts/ingest.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from rag.ingestion import build_index  # noqa: E402


def main() -> None:
    stats = build_index()
    print(f"Indexed {len(stats['files'])} files, {stats['pages']} pages -> {stats['chunks']} chunks")
    for name in stats["files"]:
        print(f"  - {name}")
    for err in stats["errors"]:
        print(f"  ! {err}")


if __name__ == "__main__":
    main()
