# File Automator Toolkit

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Dependencies](https://img.shields.io/badge/Dependencies-pandas%20%7C%20openpyxl-informational.svg)](#requirements)
[![Status](https://img.shields.io/badge/Status-Active%20Prototype-yellow.svg)](#scope--non-goals)

A lightweight, modular set of Python utilities for local file management, tabular data unification, and archival tasks without heavy third-party software.

## Included Utilities

1. **`unifier.py`**
  - Combines multiple Excel (`.xlsx`) sheets or CSV (`.csv`) datasets into a single unified dataset/workbook.
  - Aligns matching column names across input sources.
  - Packages the resulting output into a `.zip` archive using your base output name.
2. **`sorter.py`**
  - Scans a target directory and organizes files into `YYYY-MM` subfolders based on creation date.

## Requirements

- **Python:** 3.8+
- **Core packages:** `pandas` and `openpyxl` (pinned in [requirements.txt](requirements.txt))

```shell
pip install -r requirements.txt
```

## Quick Start

```shell
# 1. Create and activate a virtual environment
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run your Python entry script or REPL
python -c "from unifier import unify_excel_sheets; unify_excel_sheets(['file1.xlsx', 'file2.xlsx'], 'my_master_report')"
```

## Folder Tree

```
file-automator-toolkit/
├── README.md
├── requirements.txt
├── unifier.py
├── sorter.py
├── samples/
│   ├── file1.xlsx
│   └── file2.xlsx
└── output/
    ├── my_master_report.zip
    └── sorted/
        └── 2026-12/
```

## Outputs

| **Artifact** | **Produced By** | **Format** | **Description** |
| --- | --- | --- | --- |
| Unified archive | `unifier.py` | `.zip` | Compressed bundle containing the merged tabular output |
| Date buckets | `sorter.py` | `YYYY-MM/` | Subfolders grouping files by creation month |
| Audit log (optional) | CLI / script | `.csv` / `.sqlite` | Record of processed files, row counts, and skipped items |

## Sample Results (Illustrative)

| **Operation** | **Inputs** | **Output** | **Row / File Count** | **Status** |
| --- | --- | --- | --- | --- |
| Unify sheets | `file1.xlsx`, `file2.xlsx` | `my_master_report.zip` | 1,420 rows (2 sheets) | Merged & archived |
| Sort by date | `./my_messy_folder` | `./my_messy_folder/2026-12/` | 38 files moved | Completed |

## Scope & Non-Goals

- **In Scope:** Deterministic local batch merging of CSV/Excel files, `.zip` packaging, creation-date folder sorting, and reproducible CLI/script workflows.
- **Non-Goals:** Multi-user cloud storage sync, real-time streaming ETL, heavy BI dashboards, or distributed cluster orchestration.

### Limitations

- **Mismatched columns:** Column alignment assumes consistent headers; renamed, missing, or extra columns can introduce `NaN` gaps or unexpected schema drift.
- **Empty sheets or files:** Blank worksheets, header-only files, or inconsistent merged-cell layouts may fail or produce zero-row entries without pre-checks.
- **OS creation-timestamp differences:** File "creation date" behavior varies across operating systems and filesystems (for example, Linux metadata often differs from Windows/macOS birth times or copy/move operations), so `YYYY-MM` buckets can shift after transfers.

## Notes & Articles

- **Overview:** [Automating Excel & Spreadsheet Consolidation with Python](https://shortnminimalist.blogspot.com/2026/12/python-file-automation-unify-excel-sheets.html) — high-level context on why `unify_excel_sheets` separates batch merging and `.zip` packaging from downstream analysis.

## Credits

- **AI Assistance:** Developed with support from Gemini and complementary AI coding/research tools for drafting, structuring, and iteration.
- **Foundations & Research:** Gratitude to the mathematicians, computer scientists, relational-database pioneers, and open-source maintainers whose work underpins Python, tabular data processing, compression, and modern computing.

## License

This repository's code is licensed under the MIT License—see [LICENSE](LICENSE) for details.
