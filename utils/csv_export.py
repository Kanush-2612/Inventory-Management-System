"""Utility for exporting query results to CSV files."""

import csv
from pathlib import Path


def export_to_csv(rows: list[dict], filename: str) -> str:
    """Write a list of dict rows to a CSV file and return the output path.

    Args:
        rows: list of dictionaries with uniform keys (column names).
        filename: target file name, e.g. 'sales_report.csv'.

    Returns:
        The absolute path of the written file.
    """
    if not rows:
        raise ValueError("No data to export")

    output_path = Path("reports") / filename
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    return str(output_path.resolve())
