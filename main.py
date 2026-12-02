#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
$ENTRY_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only. Deterministic: the same sentence on every run.
"""

import os
import sys

SENTENCE = (
    "One star: adulthood is paying rent for a bed you only use "
    "to recover from the job paying for it."
)

MAX_CHARS = 160
MAX_WORDS = 25


def main() -> int:
    text = SENTENCE

    # Gate checks, enforced on every run.
    if not text or not text.strip():
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if len(text.split()) > MAX_WORDS:
        print(f"error: entry is {len(text.split())} words, over {MAX_WORDS}", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be exactly one sentence", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
