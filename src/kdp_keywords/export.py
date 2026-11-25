"""CSV export for keyword and category suggestions."""

import csv
from pathlib import Path


def export_csv(path: str | Path, keywords: list[str], categories: list[str]) -> None:
    """Write suggestions to a CSV file with columns: type,value."""
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["type", "value"])
        for keyword in keywords:
            writer.writerow(["keyword", keyword])
        for category in categories:
            writer.writerow(["category", category])
