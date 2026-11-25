"""Tests for the LLM client against a mocked endpoint (no network, no keys)."""

import json
import urllib.error

import pytest

from kdp_keywords.config import LLMConfig
from kdp_keywords.llm import LLMError, chat_completion
from tests.conftest import mock_urlopen


def test_chat_completion_returns_assistant_text(monkeypatch):
    from kdp_keywords import llm

    monkeypatch.setattr(
        llm.urllib.request, "urlopen", mock_urlopen({"choices": [{"message": {"content": "suggested reply"}}]})
    )
    config = LLMConfig(endpoint="http://localhost:11434/v1/chat/completions", model="llama3.2", temperature=0.4, timeout=5)
    text = chat_completion([{"role": "user", "content": "hello"}], config)
    assert text == "suggested reply"

    call = llm.urllib.request.urlopen.call_args
    request = call.args[0]
    body = json.loads(request.data.decode())
    assert body["model"] == "llama3.2"
    assert body["stream"] is False
    assert body["messages"][0]["role"] == "user"


def test_chat_completion_connection_error(monkeypatch):
    from kdp_keywords import llm

    def boom(request, **kwargs):
        raise urllib.error.URLError("connection refused")

    monkeypatch.setattr(llm.urllib.request, "urlopen", boom)
    config = LLMConfig(endpoint="http://localhost:11434/v1/chat/completions", model="llama3.2", temperature=0.4, timeout=5)
    with pytest.raises(LLMError, match="could not reach LLM endpoint"):
        chat_completion([{"role": "user", "content": "hello"}], config)


def test_chat_completion_bad_json(monkeypatch):
    from kdp_keywords import llm

    monkeypatch.setattr(llm.urllib.request, "urlopen", mock_urlopen(b"not json"))
    config = LLMConfig(endpoint="http://localhost:11434/v1/chat/completions", model="llama3.2", temperature=0.4, timeout=5)
    with pytest.raises(LLMError, match="invalid JSON"):
        chat_completion([{"role": "user", "content": "hello"}], config)


def test_chat_completion_unexpected_shape(monkeypatch):
    from kdp_keywords import llm

    monkeypatch.setattr(llm.urllib.request, "urlopen", mock_urlopen({"foo": "bar"}))
    config = LLMConfig(endpoint="http://localhost:11434/v1/chat/completions", model="llama3.2", temperature=0.4, timeout=5)
    with pytest.raises(LLMError, match="unexpected LLM response shape"):
        chat_completion([{"role": "user", "content": "hello"}], config)
