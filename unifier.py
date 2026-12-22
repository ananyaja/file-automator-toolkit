"""
Unifier: Combine CSV and Excel (.xlsx) files into a unified dataset
and package the output into a .zip archive.
"""

from pathlib import Path
import tempfile
import zipfile
import pandas as pd


def _load_table(path: Path) -> list[pd.DataFrame]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        df = pd.read_csv(path)
        df["_source_file"] = path.name
        return [df]
    if suffix in {".xlsx", ".xls"}:
        sheets = pd.read_excel(path, sheet_name=None)
        frames = []
        for sheet_name, df in sheets.items():
            copied = df.copy()
            copied["_source_file"] = path.name
            copied["_source_sheet"] = sheet_name
            frames.append(copied)
        return frames
    raise ValueError(f"Unsupported file type: {path}")


def unify_excel_sheets(
    sources: str | Path | list[str | Path],
    base_filename: str,
    output_dir: str | Path = "output",
    include_csv: bool = True,
    include_xlsx: bool = True,
) -> Path:
    """
    Combine Excel (.xlsx) and/or CSV (.csv) files from a directory or list
    into a unified dataset, then write <base_filename>.zip in output_dir.
    """
    if isinstance(sources, (str, Path)):
        src_path = Path(sources)
        files = sorted(
            p for p in src_path.iterdir()
            if p.is_file() and p.suffix.lower() in {".csv", ".xlsx", ".xls"}
        )
    else:
        files = [Path(p) for p in sources]

    frames: list[pd.DataFrame] = []
    for file_path in files:
        if file_path.exists():
            frames.extend(_load_table(file_path))

    if not frames:
        raise FileNotFoundError("No valid .csv or .xlsx files found to unify.")

    unified_df = pd.concat(frames, ignore_index=True)

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    zip_path = out_dir / f"{base_filename}.zip"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
            if include_csv:
                csv_path = tmp_dir / "unified_data.csv"
                unified_df.to_csv(csv_path, index=False)
                zipf.write(csv_path, arcname="unified_data.csv")
            if include_xlsx:
                xlsx_path = tmp_dir / "unified_data.xlsx"
                unified_df.to_excel(xlsx_path, index=False, engine="openpyxl")
                zipf.write(xlsx_path, arcname="unified_data.xlsx")

    return zip_path


def unify_and_zip(input_dir: str, base_filename: str) -> Path:
    """Backwards-compatible wrapper for older callers."""
    return unify_excel_sheets(
        sources=input_dir,
        base_filename=base_filename,
        output_dir=".",
        include_csv=True,
        include_xlsx=False,
    )


if __name__ == "__main__":
    print("Unifier utility ready.")
