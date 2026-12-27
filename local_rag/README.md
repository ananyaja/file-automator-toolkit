# local_rag — Cleaning, Quarantine & Local FTS5 Search

A small, standard-library Python utility for turning raw CSV orders into three verifiable artifacts: a clean local search index (`SQLite FTS5`), a quarantine log of rejected rows, and a summary report guarded by an exit-code check.

> **Note:** This covers the **R (Retrieval)** step and data-quality gate only. There is no LLM call here—if you later pass retrieved rows into a model, it becomes full RAG.

## Folder Structure

```text
local_rag/
├── data/
│   ├── clean/orders.csv          # Source CSV input (keep DB files out of here)
│   ├── quarantine/bad_orders.csv # Rejected rows with explicit reason codes
│   └── rag_store.db              # SQLite FTS5 index of approved rows only
├── reports/
│   └── orders_summary.md         # Totals, quarantine rate, and reason counts
├── index_local.py                # Validates rows, quarantines bad data, indexes clean rows
├── ask_local.py                  # Queries rag_store.db using FTS5
└── verify_count.py               # Exits 1 if report count, DB count, or quarantine reasons drift
```

## File Responsibilities

- **`orders.csv`** — Holds incoming source rows untouched.
- **`bad_orders.csv`** — Logs rejected rows and why they failed so dirty data never disappears silently.
- **`rag_store.db`** — Stores only approved rows in a searchable local index for fast lookups and exact counts.
- **`orders_summary.md`** — Summarizes totals, clean vs. quarantined counts, and failure reasons.
- **`verify_count.py`** — Final consistency brake; exits `0` when counts and quarantine reasons agree, `1` on mismatch or missing reasons.

## How This Connects to Excel, Python, and SQL

Using the same messy order dataset across different tools:

| **Tool** | **Best For** | **What You See** |
| --- | --- | --- |
| **Excel** | Quick visual inspection and small pivot checks | Blank cities or `N/A` cells spotted directly by eye |
| **Python** | Automated, repeatable cleaning and quarantine rules | Clean vs. rejected rows split consistently on every run |
| **SQL (SQLite)** | Exact counts, grouping, and structured lookups | `SELECT COUNT(*)`, totals, and summaries without manual loops |
| **Local FTS5 Search** | Keyword lookup across cleaned text/rows | Instant match of where a term or order appears (RAG-ready) |

## Quick Run & Gate Check

Bash

```shell
python3 index_local.py
python3 verify_count.py
echo "Exit code: $?"
```

- `Exit code: 0` means the report count, SQLite row count, and quarantine reason checks agreed. It does not guarantee your validation rules catch every possible edge case—review the rules whenever the input schema changes.
