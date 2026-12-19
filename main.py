#!/usr/bin/env python3
"""Grandma's funniest one-liner, in full text-message voice.

Writes exactly one line (max 120 characters) to /output/entry.txt
by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

# The entry is assembled from small fragments -- greeting, family news,
# and the soup deadline -- rather than stored as one finished literal,
# so each beat of grandma's text can be tuned on its own.
GREETING = ["SWEETIE", "GRANDMA", "HERE."]
FAMILY_NEWS = ["YOUR", "COUSIN", "GOT", "ENGAGED,", "NO", "PRESSURE."]
SOUP_DEADLINE = [
    "SOUP", "IS", "HOT,", "COME", "BEFORE",
    "YOUR", "UNCLE", "BRINGS", "HIS", "TUPPERWARE.",
]


def build_line() -> str:
    """Join the fragments into grandma's single caps-lock line."""
    return " ".join(GREETING + FAMILY_NEWS + SOUP_DEADLINE)


LINE = build_line()
MAX_CHARS = 120
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if line != line.upper():
        raise ValueError("entry must stay in grandma caps-lock voice")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; maximum is {MAX_CHARS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write a one-line grandma text-message entry."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    # Re-assemble from the fragments at run time and validate that
    # exact string, so what is checked is what gets written.
    line = build_line()
    try:
        validate(line)
        for topic_word in ("GRANDMA", "SOUP"):
            if topic_word not in line:
                raise ValueError(f"entry must mention {topic_word}")
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
