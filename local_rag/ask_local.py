import re
import sqlite3

DB_PATH = "data/rag_store.db"

def search(query: str, limit: int = 4):
    # Clean punctuation so FTS5 syntax doesn't break on /, -, :, etc.
    safe_terms = re.findall(r"\w+", query)
    if not safe_terms:
        return []
    fts_query = " ".join(f'"{term}"' for term in safe_terms)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        SELECT source, row_or_part, content
        FROM chunks
        WHERE chunks MATCH ?
        ORDER BY rank
        LIMIT ?
        """,
        (fts_query, limit),
    )
    results = cur.fetchall()
    conn.close()
    return results

def build_prompt(question: str, hits: list):
    if not hits:
        return "Not found in indexed sources."
    context = "\n\n".join(f"[{src} :: {loc}]\n{txt}" for src, loc, txt in hits)
    return (
        "Answer using ONLY the context below. "
        "If the answer is not in the context, say: Not found.\n"
        "Cite the [source :: loc] tags.\n\n"
        f"CONTEXT:\n{context}\n\n"
        f"QUESTION: {question}"
    )

# Test directly in Colab instead of using sys.argv:
question = "data cleaning"  # <-- put your own search keyword here
hits = search(question)
print(build_prompt(question, hits))
