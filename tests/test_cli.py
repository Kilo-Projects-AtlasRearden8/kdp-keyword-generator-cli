"""Tests for the CLI using a mocked LLM (no endpoint, no keys)."""

import csv

import pytest

from kdp_keywords.cli import main


def run_cli(monkeypatch, argv, text="KEYWORDS:\n- kw one\nCATEGORIES:\n- Cat A > Sub\n"):
    from kdp_keywords import cli

    monkeypatch.setattr(cli, "chat_completion", lambda messages, config: text)
    out = []
    monkeypatch.setattr("sys.stdout", _Capture(out))
    err = []
    monkeypatch.setattr("sys.stderr", _Capture(err))
    code = main(argv)
    return code, "".join(out), "".join(err)


class _Capture:
    def __init__(self, sink):
        self.sink = sink

    def write(self, text):
        self.sink.append(text)
        return len(text)

    def flush(self):
        pass


def test_cli_happy_path(monkeypatch, tmp_path):
    out_csv = tmp_path / "suggestions.csv"
    code, out, err = run_cli(
        monkeypatch,
        ["A book premise about AI", "--output", str(out_csv)],
    )
    assert code == 0
    assert "KEYWORDS:" in out
    assert "- kw one" in out
    assert "CATEGORIES:" in out
    assert "- Cat A > Sub" in out
    assert f"wrote {out_csv}" in err

    with open(out_csv, newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))
    assert rows[0] == ["type", "value"]
    assert ["keyword", "kw one"] in rows
    assert ["category", "Cat A > Sub"] in rows


def test_cli_llm_error(monkeypatch):
    from kdp_keywords import cli
    from kdp_keywords.llm import LLMError

    monkeypatch.setattr(
        cli, "chat_completion", lambda messages, config: (_ for _ in ()).throw(LLMError("down"))
    )
    err = []
    monkeypatch.setattr("sys.stderr", _Capture(err))
    code = main(["premise"])
    assert code == 1
    assert "error: down" in "".join(err)


def test_cli_validation_warning(monkeypatch):
    text = "KEYWORDS:\n" + "\n".join(f"- {'x' * 60}" for _ in range(8)) + "\nCATEGORIES:\n"
    code, out, err = run_cli(monkeypatch, ["premise"], text=text)
    assert code == 0
    assert "warning:" in err


def test_cli_no_validate_suppresses_warnings(monkeypatch):
    text = "KEYWORDS:\n" + "\n".join(f"- {'x' * 60}" for _ in range(8)) + "\nCATEGORIES:\n"
    code, out, err = run_cli(monkeypatch, ["--no-validate", "premise"], text=text)
    assert code == 0
    assert "warning:" not in "".join(err)


def test_cli_empty_suggestions(monkeypatch):
    code, out, err = run_cli(monkeypatch, ["premise"], text="KEYWORDS:\nCATEGORIES:\n")
    assert code == 0
    assert "KEYWORDS:" in out
    assert "CATEGORIES:" in out

