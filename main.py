#!/usr/bin/env python3
"""The Worst Sentence in a Code Review.

Writes the single worst sentence someone could hear in a code review
to /output/entry.txt — one line, no setup, no explanation.
"""

import os

SENTENCE = (
    "Your new test passes because it asserts nothing, and the test "
    "that actually caught this bug is the one you deleted in this diff."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
