import os
import csv
import pathlib
import sqlite3

DB_PATH = pathlib.Path("data/rag_store.db")
DATA_DIR = pathlib.Path("data/clean")

def chunk_text(text: str, size: int = 800, overlap: int = 100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end].strip())
        start += size - overlap
    return [c for c in chunks if c]

def build_index():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS chunks")
    cur.execute("""
        CREATE VIRTUAL TABLE chunks USING fts5(
            source,
            row_or_part,
            content
        )
    """)

    rows = []
    for path in sorted(DATA_DIR.glob("*")):
        if path.suffix.lower() in {".txt", ".md"}:
            text = path.read_text(encoding="utf-8", errors="ignore")
            for idx, part in enumerate(chunk_text(text), start=1):
                rows.append((path.name, f"part_{idx}", part))

        elif path.suffix.lower() == ".csv":
            with path.open(newline="", encoding="utf-8", errors="ignore") as f:
                reader = csv.DictReader(f)
                for idx, rec in enumerate(reader, start=1):
                    # Turn each CSV row into a readable key:value block
                    line = " | ".join(f"{k}: {v}" for k, v in rec.items() if v)
                    rows.append((path.name, f"row_{idx}", line))

    cur.executemany("INSERT INTO chunks (source, row_or_part, content) VALUES (?, ?, ?)", rows)
    conn.commit()
    conn.close()
    print(f"Indexed {len(rows)} chunks into {DB_PATH}")

if __name__ == "__main__":
    build_index()
