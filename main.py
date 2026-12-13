#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes a single-line Yelp-style review, from the game character's
point of view, to entry.txt in $MAKEFUN_OUTPUT_DIR (or the current
directory when that variable is unset), and prints it.
"""

import os
import sys

REVIEW = (
    "★★☆☆☆ Hoarded 99 elixirs for the final boss, then died clutching "
    "all of them in case something worse waited after the credits. "
    "Nothing did. I am now loot."
)

MAX_CHARS = 200


def validate(text):
    """Raise ValueError unless text is one line of at most 200 chars."""
    if not text:
        raise ValueError("review must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "review is %d chars, limit is %d" % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        raise ValueError("review must not have leading/trailing whitespace")
    stars = sum(text.count(glyph) for glyph in ("★", "☆"))
    if stars != 5:
        raise ValueError("review must show a five-star rating scale")
    return text


def main():
    review = validate(REVIEW)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(review + "\n")
    print(review)
    return 0


if __name__ == "__main__":
    sys.exit(main())
