# STATUS

## What was built

`kdp-keywords` — a local-first Python CLI that suggests Amazon KDP keywords and
browse categories from a book premise, using a configurable OpenAI-compatible
endpoint (default Ollama, no API key required).

Package layout:

- `src/kdp_keywords/cli.py` — argparse CLI:
  `kdp-keywords "premise" [--endpoint] [--model] [--temperature] [--timeout]
  [--output FILE] [--no-validate]`
- `src/kdp_keywords/config.py` — configuration from CLI flags, then environment
  variables (`KDP_KEYWORD_ENDPOINT`, `KDP_KEYWORD_MODEL`,
  `KDP_KEYWORD_TEMPERATURE`, `KDP_KEYWORD_TIMEOUT`), then defaults (Ollama
  `http://localhost:11434/v1/chat/completions`, model `llama3.2`, temperature
  0.4, timeout 60s)
- `src/kdp_keywords/llm.py` — stdlib `urllib` client for OpenAI-compatible chat
  completions; `LLMError` on connection failure, bad JSON, or unexpected
  response shape
- `src/kdp_keywords/prompt.py` — system prompt and parser for the
  `KEYWORDS:` / `CATEGORIES:` reply format
- `src/kdp_keywords/validate.py` — KDP-aligned checks: max 7 keywords, each
  <= 50 chars, total <= 500 chars; max 3 categories, each <= 100 chars
- `src/kdp_keywords/export.py` — CSV export with `type,value` columns
- `src/kdp_keywords/__main__.py` — `python -m kdp_keywords` support
- `tests/` — 21 tests, all mocked; no network, no API keys
- `pyproject.toml` — no dependencies, console script `kdp-keywords`
- `README.md` — polished, beginner-friendly quick start and troubleshooting
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `.gitignore` — excludes caches, venvs, build artifacts
- `STATUS.md` — this file

## How to run

From source (no install needed):

```bash
PYTHONPATH=src python3 -m kdp_keywords "A nurse explains AI in plain English, step by step."
```

Install and use the entrypoint:

```bash
python3 -m pip install -e .        # or: pip wheel . --no-build-isolation --no-index
kdp-keywords "your book premise" --output suggestions.csv
```

Example output:

```
KEYWORDS:
- ai for beginners
CATEGORIES:
- Computers & Technology > Artificial Intelligence
```

Validation warnings print to stderr; `--no-validate` disables them. `--output`
writes `type,value` CSV. Point `--endpoint` at any OpenAI-compatible server
(Ollama, LM Studio, vLLM).

## Verification results

- `pytest tests` — 21 passed (mocked endpoint, no network, no keys)
- `python3 -m kdp-keywords --help` — CLI entrypoint works
- `python3 -m pip wheel . --no-deps --no-build-isolation --no-index` — wheel
  builds offline (Python 3.13, setuptools 84.2.1)
- Wheel installed into a clean venv; `kdp-keywords --help` and package import
  both OK (venv removed afterward, gitignored)
- `LICENSE` line 3: `Copyright (c) 2026 Asdale Dynamics, LLC` (exact)
- `README.md` credits Asdale Dynamics, LLC; includes quick start, options table,
  env vars, CSV export, KDP limits, local-first notes, and troubleshooting
- Git: initialized, two plain commits, nothing pushed, no remote created

## Known gaps

- End-to-end generation against a real Ollama server was not exercised here
  (no local Ollama instance); all LLM tests use a mocked endpoint.
- The parser is heuristic: it collects `- ` lines under `KEYWORDS:` /
  `CATEGORIES:` headings. Model output outside that format yields empty lists.
- Warnings are reported but suggestions are not auto-truncated to KDP limits.
- No authorization-header support: endpoints requiring API keys are not
  supported (intentional; none needed for default Ollama).
