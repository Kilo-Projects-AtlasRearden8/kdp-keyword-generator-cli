"""Prompt templates and response parsing for KDP keyword/category suggestions."""

SYSTEM_PROMPT = """You are a helpful assistant that suggests Amazon KDP keywords and browse categories for a book.

Given a book premise, suggest:
- Up to 7 KDP keywords (each 50 characters or fewer, plain-English buyer search terms)
- Up to 3 Amazon browse categories (e.g. "Computers & Technology > Artificial Intelligence")

Reply in exactly this format, with no preamble, no extra sections, and no markdown code fences:

KEYWORDS:
- keyword one
- keyword two

CATEGORIES:
- Category > Subcategory
- Category > Subcategory > Subcategory

Rules:
- Keywords must be 50 characters or fewer.
- At most 7 keywords and 3 categories.
- When unsure, suggest fewer valid entries rather than invalid ones.
"""


def build_user_prompt(premise: str) -> str:
    return f"""Book premise:
{premise.strip()}

Suggest KDP keywords and browse categories for this book."""


def parse_suggestions(text: str) -> dict[str, list[str]]:
    """Parse the model's reply into keyword and category lists.

    Robust to blank lines and minor formatting noise: lines beginning with
    "- " under the KEYWORDS / CATEGORIES sections are collected.
    """
    sections: dict[str, list[str]] = {"keywords": [], "categories": []}
    current: str | None = None

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        upper = line.upper()
        if upper == "KEYWORDS:" or upper.startswith("KEYWORDS"):
            current = "keywords"
            continue
        if upper == "CATEGORIES:" or upper.startswith("CATEGORIES"):
            current = "categories"
            continue
        if line.startswith("- ") and current is not None:
            item = line[2:].strip()
            if item:
                sections[current].append(item)

    return sections
