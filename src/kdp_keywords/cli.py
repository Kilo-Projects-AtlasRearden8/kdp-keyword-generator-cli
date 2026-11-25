"""Command-line interface for the KDP keyword and category generator."""

import argparse
import sys

from .config import load_config
from .export import export_csv
from .llm import LLMError, chat_completion
from .prompt import SYSTEM_PROMPT, build_user_prompt, parse_suggestions
from .validate import validate_categories, validate_keywords


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="kdp-keywords",
        description="Suggest KDP keywords and categories from a book premise using a local OpenAI-compatible endpoint (default Ollama).",
    )
    parser.add_argument("premise", help="Book premise or blurb")
    parser.add_argument("--endpoint", default=None, help="LLM endpoint URL")
    parser.add_argument("--model", default=None, help="Model name")
    parser.add_argument(
        "--temperature", type=float, default=None, help="Sampling temperature"
    )
    parser.add_argument("--timeout", type=int, default=None, help="Request timeout seconds")
    parser.add_argument(
        "--output", "-o", default=None, help="Write suggestions to this CSV file"
    )
    parser.add_argument(
        "--no-validate",
        action="store_true",
        help="Skip KDP length/count validation warnings",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    config = load_config(
        endpoint=args.endpoint,
        model=args.model,
        temperature=args.temperature,
        timeout=args.timeout,
    )

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": build_user_prompt(args.premise)},
    ]
    try:
        text = chat_completion(messages, config)
    except LLMError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    result = parse_suggestions(text)
    keywords = result["keywords"]
    categories = result["categories"]

    if not args.no_validate:
        for issue in validate_keywords(keywords) + validate_categories(categories):
            print(f"warning: {issue.field}: {issue.message}", file=sys.stderr)

    print("KEYWORDS:")
    for keyword in keywords:
        print(f"- {keyword}")
    print("CATEGORIES:")
    for category in categories:
        print(f"- {category}")

    if args.output:
        export_csv(args.output, keywords, categories)
        print(f"wrote {args.output}", file=sys.stderr)
    return 0
