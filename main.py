#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off entry.

Writes a single-sentence excuse (max 30 words) to entry.txt.
Deterministic: the same bytes on every run.
"""

import os
import sys

SENTENCE = (
    "Sorry I missed the deadline; I compressed our conversation "
    "so efficiently that all I retained was your confidence in me."
)


def _validate(sentence: str) -> None:
    """Self-check: the sentence must meet the bounty gate.

    Gate: exactly 1 sentence, at most 30 words, 1-200 UTF-8 characters.
    Raises ValueError with a clear message if any check fails.
    """
    words = sentence.split()
    if len(words) > 30:
        raise ValueError(
            f"sentence has {len(words)} words, over the 30-word maximum"
        )
    n_chars = len(sentence.encode("utf-8"))
    if not 1 <= n_chars <= 200:
        raise ValueError(
            f"sentence is {n_chars} UTF-8 characters, outside the 1-200 range"
        )
    n_sentences = sentence.count(".") + sentence.count("!") + sentence.count("?")
    if n_sentences != 1:
        raise ValueError(
            f"sentence has {n_sentences} sentence terminators, expected exactly 1"
        )


def main() -> None:
    _validate(SENTENCE)

    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = (SENTENCE + "\n").encode("utf-8")

    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
