"""Length and count checks aligned to Amazon KDP limits.

KDP limits: up to 7 keywords (each <= 50 characters, roughly 500 bytes total
for the keyword field) and up to 3 browse categories. These functions report
problems without mutating the input, so the CLI can warn while still letting
the author decide what to keep.
"""

from dataclasses import dataclass

MAX_KEYWORDS = 7
MAX_KEYWORD_LEN = 50
MAX_KEYWORD_TOTAL = 500
MAX_CATEGORIES = 3
MAX_CATEGORY_LEN = 100


@dataclass(frozen=True)
class ValidationIssue:
    field: str
    message: str


def validate_keywords(keywords: list[str]) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    if len(keywords) > MAX_KEYWORDS:
        issues.append(
            ValidationIssue(
                "keywords",
                f"at most {MAX_KEYWORDS} keywords allowed, got {len(keywords)}",
            )
        )
    for keyword in keywords:
        if len(keyword) > MAX_KEYWORD_LEN:
            issues.append(
                ValidationIssue(
                    "keywords",
                    f"keyword over {MAX_KEYWORD_LEN} characters: {keyword!r}",
                )
            )
    total = sum(len(keyword) for keyword in keywords)
    if total > MAX_KEYWORD_TOTAL:
        issues.append(
            ValidationIssue(
                "keywords",
                f"keywords total {total} characters, over {MAX_KEYWORD_TOTAL} limit",
            )
        )
    return issues


def validate_categories(categories: list[str]) -> list[ValidationIssue]:
    issues: list[ValidationIssue] = []
    if len(categories) > MAX_CATEGORIES:
        issues.append(
            ValidationIssue(
                "categories",
                f"at most {MAX_CATEGORIES} categories allowed, got {len(categories)}",
            )
        )
    for category in categories:
        if len(category) > MAX_CATEGORY_LEN:
            issues.append(
                ValidationIssue(
                    "categories",
                    f"category over {MAX_CATEGORY_LEN} characters: {category!r}",
                )
            )
    return issues
