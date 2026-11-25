"""Configuration for the LLM endpoint used by the KDP keyword generator.

All settings are local-first: nothing is required to run (Ollama on the
default endpoint needs no API key). Values can be overridden with CLI flags
or environment variables so any OpenAI-compatible endpoint works.
"""

import os
from dataclasses import dataclass

DEFAULT_ENDPOINT = "http://localhost:11434/v1/chat/completions"
DEFAULT_MODEL = "llama3.2"
DEFAULT_TEMPERATURE = 0.4
DEFAULT_TIMEOUT = 60


@dataclass(frozen=True)
class LLMConfig:
    endpoint: str
    model: str
    temperature: float
    timeout: int


def load_config(
    endpoint: str | None = None,
    model: str | None = None,
    temperature: float | None = None,
    timeout: int | None = None,
) -> LLMConfig:
    """Build configuration from arguments, then environment, then defaults."""
    return LLMConfig(
        endpoint=endpoint or os.environ.get("KDP_KEYWORD_ENDPOINT") or DEFAULT_ENDPOINT,
        model=model or os.environ.get("KDP_KEYWORD_MODEL") or DEFAULT_MODEL,
        temperature=(
            temperature
            if temperature is not None
            else float(os.environ.get("KDP_KEYWORD_TEMPERATURE", DEFAULT_TEMPERATURE))
        ),
        timeout=(
            timeout
            if timeout is not None
            else int(os.environ.get("KDP_KEYWORD_TIMEOUT", DEFAULT_TIMEOUT))
        ),
    )
