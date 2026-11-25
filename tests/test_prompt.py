"""Tests for prompt building and response parsing."""

from kdp_keywords.prompt import build_user_prompt, parse_suggestions


def test_build_user_prompt_contains_premise():
    prompt = build_user_prompt("A nurse learns AI like a friend would.")
    assert "A nurse learns AI like a friend would." in prompt


def test_parse_suggestions_basic():
    text = """KEYWORDS:
- ai for beginners
- large language models

CATEGORIES:
- Computers & Technology > Artificial Intelligence
- Self-Help > Writing
"""
    result = parse_suggestions(text)
    assert result["keywords"] == ["ai for beginners", "large language models"]
    assert result["categories"] == [
        "Computers & Technology > Artificial Intelligence",
        "Self-Help > Writing",
    ]


def test_parse_suggestions_tolerates_noise():
    text = "Here are ideas:\nKEYWORDS:\n- keyword one\nCATEGORIES:\n- Cat A > Sub\n- Cat B > Sub\n"
    result = parse_suggestions(text)
    assert result["keywords"] == ["keyword one"]
    assert result["categories"] == ["Cat A > Sub", "Cat B > Sub"]


def test_parse_suggestions_empty():
    assert parse_suggestions("") == {"keywords": [], "categories": []}
