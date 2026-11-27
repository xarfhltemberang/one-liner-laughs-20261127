#!/usr/bin/env python3
"""One-Liner Laughs entry: writes a single original one-line joke to entry.txt.

Python 3 standard library only. No network, no randomness, no dependencies.
"""

import os

ENTRY = "I started a band called 404 — our first gig sold out, but nobody could find the venue."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must have no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
