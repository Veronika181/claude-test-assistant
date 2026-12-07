"""Příkazová řádka: python -m test_assistant stories/vignette-purchase.md --format gherkin"""

import argparse
import sys
from pathlib import Path

from test_assistant.export import to_gherkin, to_markdown
from test_assistant.generator import generate_test_cases
from test_assistant.quality import quality_problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate test cases from a user story with Claude.")
    parser.add_argument("story", type=Path, help="Markdown/text file with the user story")
    parser.add_argument("--format", choices=["markdown", "gherkin", "json"], default="markdown")
    parser.add_argument("--out", type=Path, help="Write to a file instead of stdout")
    args = parser.parse_args()

    story = args.story.read_text(encoding="utf-8")
    suite = generate_test_cases(story)

    if args.format == "gherkin":
        text = to_gherkin(suite)
    elif args.format == "json":
        text = suite.model_dump_json(indent=2)
    else:
        text = to_markdown(suite)

    if args.out:
        args.out.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)

    for problem in quality_problems(story, suite):
        print(f"WARNING: {problem}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
