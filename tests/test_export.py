"""Tests for CSV export."""

import csv
from pathlib import Path

from kdp_keywords.export import export_csv


def test_export_csv_writes_rows(tmp_path):
    path = tmp_path / "out.csv"
    export_csv(path, ["kw one", "kw two"], ["Cat A > Sub"])
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))
    assert rows == [
        ["type", "value"],
        ["keyword", "kw one"],
        ["keyword", "kw two"],
        ["category", "Cat A > Sub"],
    ]
