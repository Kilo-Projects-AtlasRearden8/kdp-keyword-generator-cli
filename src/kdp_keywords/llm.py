"""HTTP client for OpenAI-compatible chat-completion endpoints.

Uses only the standard library (urllib) so the tool runs local-first with no
required dependencies or API keys. Ollama's default endpoint is compatible
with the OpenAI chat-completions shape.
"""

import json
import urllib.error
import urllib.request

from .config import LLMConfig


class LLMError(RuntimeError):
    """Raised when the LLM endpoint cannot be reached or returns bad data."""


def chat_completion(messages: list[dict[str, str]], config: LLMConfig) -> str:
    """POST a chat-completion request and return the assistant's message text."""
    payload = {
        "model": config.model,
        "messages": messages,
        "temperature": config.temperature,
        "stream": False,
    }
    data = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        config.endpoint,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=config.timeout) as response:
            body = response.read()
    except urllib.error.URLError as exc:
        raise LLMError(f"could not reach LLM endpoint {config.endpoint}: {exc}") from exc
    except OSError as exc:
        raise LLMError(f"LLM request failed: {exc}") from exc

    try:
        envelope = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise LLMError(f"invalid JSON from LLM endpoint: {exc}") from exc

    try:
        content = envelope["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise LLMError(f"unexpected LLM response shape: {exc}") from exc

    if not isinstance(content, str):
        raise LLMError("LLM response content was not a string")
    return content
