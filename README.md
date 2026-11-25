# kdp-keywords

A friendly, local-first command-line tool that suggests Amazon KDP keywords and
browse categories from a book premise. It talks to a local OpenAI-compatible
endpoint (Ollama by default) — no API keys, no accounts, nothing leaves your
machine unless you send it there.

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, books and
guides, and practical tools for authors and small businesses.

## Who this is for

If you're publishing on Amazon KDP and you'd like a little help picking
keywords and categories that real readers might search for, this tool is for
you. You don't need to be a developer or an AI expert. If you can copy and paste
a book premise into a terminal, you can use this.

It's written with the same plain-English, step-by-step spirit behind Dylan
Asdale's *The Massive AI Manual* and the Asdale Dynamics hub at
dylanasdale.github.io — AI explained like a friend would, never condescending.

## What it does

You give it a short description of your book (the premise). It asks a local
language model for:

* up to 7 KDP keywords (each 50 characters or fewer)
* up to 3 Amazon browse categories

It then checks those suggestions against KDP's limits and warns you if anything
looks too long. Optionally, it writes everything to a CSV file you can open in
Excel, Google Sheets, or Numbers.

## Install

You need Python 3.10 or newer.

### Option 1: Run without installing

```bash
PYTHONPATH=src python3 -m kdp_keywords "Your book premise here"
```

### Option 2: Install the command

```bash
python3 -m pip install -e .
```

If your system refuses the install (some Python setups block it), use a virtual
environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e .
```

Once installed, the `kdp-keywords` command is available.

## Quick start

Make sure you have an OpenAI-compatible endpoint running locally. The default is
Ollama at `http://localhost:11434/v1/chat/completions`. If you have Ollama
installed and a model pulled (for example `ollama pull llama3.2`), you're ready.

```bash
kdp-keywords "A registered nurse explains artificial intelligence in plain English, step by step, for complete beginners."
```

Example output:

```
KEYWORDS:
- ai for beginners
- artificial intelligence explained
- large language models
- ai for nurses
- healthcare ai

CATEGORIES:
- Computers & Technology > Artificial Intelligence
- Self-Help > Writing & Publishing
- Medical > Nursing
```

The first run may take a moment while the model loads.

## Options

| Option | Short | What it does |
|--------|-------|--------------|
| `premise` | | Your book premise or blurb (required) |
| `--endpoint` | | LLM endpoint URL (default: Ollama) |
| `--model` | | Model name (default: `llama3.2`) |
| `--temperature` | | Sampling creativity (default: `0.4`) |
| `--timeout` | | Seconds to wait for a reply (default: `60`) |
| `--output` | `-o` | Write results to this CSV file |
| `--no-validate` | | Skip KDP length/count warnings |
| `--help` | `-h` | Show help |

## Environment variables

Instead of flags, you can set these environment variables:

* `KDP_KEYWORD_ENDPOINT`
* `KDP_KEYWORD_MODEL`
* `KDP_KEYWORD_TEMPERATURE`
* `KDP_KEYWORD_TIMEOUT`

Flags always win over environment variables, and environment variables win over
the built-in defaults.

## CSV export

Use `--output` to save results:

```bash
kdp-keywords "A memoir about night shifts and learning to code." -o my-keywords.csv
```

The CSV has two columns, `type` and `value`, with one row per keyword or
category. Open it in any spreadsheet app.

## KDP length checks

Amazon KDP has limits:

* **Keywords:** up to 7, each 50 characters or fewer (about 500 characters total)
* **Categories:** up to 3

The tool warns you (on the error stream) if a suggestion breaks one of these
limits. Warnings never block your results — you decide what to keep. Use
`--no-validate` to turn the warnings off.

## Local-first, no secrets

* No API key is required with the default Ollama endpoint.
* No personal data is stored or phoned home by this tool.
* The only thing sent over the network is the premise you type, and only to the
  endpoint you choose.

Point `--endpoint` at any OpenAI-compatible server (Ollama, LM Studio, vLLM,
etc.) to use a model of your choice.

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC (Indiana, formed October 2026) is founded by Dylan Asdale,
registered nurse turned AI author of *The Massive AI Manual*. The LLC publishes
beginner-friendly AI education, open-source tools, and author and small-business
resources. Hub: dylanasdale.github.io

## Troubleshooting

**`error: could not reach LLM endpoint ...`**

Make sure Ollama (or your chosen endpoint) is running, and that a model is
available. For Ollama:

```bash
ollama serve
ollama pull llama3.2
```

Then run the tool again. You can point `--endpoint` at a different URL if your
server lives elsewhere.
