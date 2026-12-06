"""Entry generator for make.fun competition 434: The Worst Sentence in a Code Review.

Writes exactly one line -- the single worst sentence someone could hear in
a code review -- to /output/entry.txt. Standard library only, deterministic.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

SENTENCE = (
    "I'm closing this PR: the test you deleted was the only thing proving "
    "this diff worked, so rewrite it from scratch and don't touch that test again."
)


def validate():
    """Check the written entry: exactly one line, 1-280 chars, not blank."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    assert len(lines) == 1, f"expected exactly 1 line, got {len(lines)}"
    line = lines[0]
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= 280, f"entry length {len(line)} out of range 1-280"
    return line


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    validate()


if __name__ == "__main__":
    main()
