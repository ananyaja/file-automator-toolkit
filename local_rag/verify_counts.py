import pathlib
import re
import sqlite3
import sys

report_path = pathlib.Path("reports/orders_summary.md")
db_path = pathlib.Path("data/rag_store.db")

report_text = report_path.read_text(encoding="utf-8")
match = re.search(r"Clean indexed:\*\*\s*(\d+)", report_text)
if not match:
    print("[ERROR] Could not parse Clean indexed count from report.")
    sys.exit(1)

report_count = int(match.group(1))

conn = sqlite3.connect(db_path)
db_count = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
conn.close()

if report_count != db_count:
    print(f"[MISMATCH] Report clean count: {report_count} | DB chunks: {db_count}")
    sys.exit(1)

print(f"[MATCH] Report clean count: {report_count} | DB chunks: {db_count}")
