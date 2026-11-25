"""Tests for KDP length/count validation."""

from kdp_keywords.validate import MAX_KEYWORD_LEN, MAX_KEYWORDS, validate_categories, validate_keywords


def test_validate_keywords_ok():
    assert validate_keywords(["ai for beginners", "large language models"]) == []


def test_validate_keywords_too_many():
    keywords = [f"kw {i}" for i in range(MAX_KEYWORDS + 1)]
    issues = validate_keywords(keywords)
    assert any("at most" in issue.message for issue in issues)


def test_validate_keyword_too_long():
    issues = validate_keywords(["x" * (MAX_KEYWORD_LEN + 1)])
    assert any(issue.field == "keywords" for issue in issues)


def test_validate_keywords_total_too_long():
    keywords = ["x" * 100 for _ in range(6)]
    issues = validate_keywords(keywords)
    assert any("total" in issue.message for issue in issues)


def test_validate_categories_ok():
    assert validate_categories(["Computers & Technology > AI"]) == []


def test_validate_categories_too_many():
    issues = validate_categories(["Cat A"] * 4)
    assert any(issue.field == "categories" for issue in issues)


def test_validate_category_too_long():
    issues = validate_categories(["x" * 101])
    assert any(issue.field == "categories" for issue in issues)
