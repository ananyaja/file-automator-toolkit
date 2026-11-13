# File Automator Toolkit

A lightweight, high-performance set of modular Python utilities designed to streamline local file management, data unification, and archival tasks without heavy third-party software.

## Included Utilities

1. **`unifier.py`**  
   * Combines multiple Excel sheets or CSV datasets into a single unified workbook/file.
   * Automatically aligns matching field names (columns) across separate sources.
   * Packages the output clean data into a compressed `.zip` archive automatically based on your custom base filename.

2. **`sorter.py`**  
   * Scans a target directory and sorts individual files into structured `YYYY-MM` folders based on their creation date.

---

## Requirements

* Python 3.8+
* Pandas
* OpenPyXL

Install dependencies via pip:
```bash
pip install pandas openpyxl
```

##Usage Example
Unifying Excel/CSV Files:

```Python
from unifier import unify_excel_sheets

# Combines sheets and outputs 'my_master_report.zip'
unify_excel_sheets(["file1.xlsx", "file2.xlsx"], "my_master_report")
```
##Sorting Files by Creation Date:
```Python
from sorter import sort_by_creation_date

# Organizes files in the target folder into YYYY-MM subfolders
sort_by_creation_date("./my_messy_folder")
```
##Acknowledgments
Developed with assistance from Google Gemini AI to explore modular, first-principles automation design.

##License
This project is open-source and available under the MIT License.
