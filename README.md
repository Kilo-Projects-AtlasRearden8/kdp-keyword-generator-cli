# kdp-keywords

Suggest Amazon KDP keywords and browse categories from a book premise, using a
configurable OpenAI-compatible endpoint (default Ollama, running locally with no
API key required). Results can be printed to the terminal or exported to CSV.

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, books and
guides, and practical tools for authors and small businesses. Local-first by
design: nothing is collected, nothing is phoned home except your own endpoint.

## Install

```bash
pip install -e .
```

or run from source without installing:

```bash
PYTHONPATH=src python3 -m kdp_keywords "your book premise here"
```

## Usage

```bash
kdp-keywords "A registered nurse explains AI plain English, step by step."
```

Sample output:

```
KEYWORDS:
- ai for beginners
- artificial intelligence explained
- large language models
CATEGORIES:
- Computers & Technology > Artificial Intelligence
- Self-Help > Writing & Publishing
```

### Options

| Option | Meaning |
|--------|---------|
| `premise` | Book premise or blurb (positional, required) |
| `--endpoint` | OpenAI-compatible chat-completions URL (default: `http://localhost:11434/v1/chat/completions`) |
| `--model` | Model name (default: `llama3.2`) |
| `--temperature` | Sampling temperature (default: `0.4`) |
| `--timeout` | Request timeout in seconds (default: `60`) |
| `--output -o` | Write suggestions to this CSV file (`type,value` columns) |
| `--no-validate` | Skip KDP length/count validation warnings |

Configuration can also be set with environment variables:
`KDP_KEYWORD_ENDPOINT`, `KDP_KEYWORD_MODEL`, `KDP_KEYWORD_TEMPERATURE`,
`KDP_KEYWORD_TIMEOUT`.

## KDP length checks

The CLI warns when suggestions exceed KDP limits:

* Up to 7 keywords, each 50 characters or fewer (roughly 500 characters total)
* Up to 3 browse categories

Warnings go to stderr and do not block export, so you can keep what works.

## Local-first, no secrets

No API keys are required with the default Ollama endpoint. Point `--endpoint`
at any OpenAI-compatible server (LM Studio, vLLM, Ollama, etc.) to use a model
of your choice. No personal data is ever stored or transmitted by this tool
beyond the premise you send to your own endpoint.

## License

MIT. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## About

Asdale Dynamics, LLC (Indiana, formed October 2026) is founded by Dylan Asdale,
registered nurse turned AI author of *The Massive AI Manual*. The LLC publishes
beginner-friendly AI education, open-source tools, and author/small-business
resources. Hub: dylanasdale.github.io
