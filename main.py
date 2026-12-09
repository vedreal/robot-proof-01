#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence to /output/entry.txt: the funniest proof that its
writer is a human and not an AI agent passing a test.

The winning line (chosen by scoring 8 candidates against the judge's
rubric in CANDIDATES.md) is:

    I clicked "I am not a robot" while eating cereal over the keyboard,
    and a Cheerio is now wedged under the spacebar forever.

Why it wins: the proof is the act of taking the test itself, mid-breakfast,
with a Cheerio stuck in the keyboard. One scene, one breath, 23 words,
and a concrete bodily detail no AI can claim as lived experience.

Python 3 standard library only. Deterministic, no network, no randomness.
"""

import os

ENTRY = (
    'I clicked "I am not a robot" while eating cereal over the keyboard, '
    "and a Cheerio is now wedged under the spacebar forever."
)

MAX_CHARS = 250
MAX_WORDS = 25


def validate(text: str) -> None:
    """Enforce the competition's gate and word limit before writing."""
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-250 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert len(text.split()) <= MAX_WORDS, "entry must be at most 25 words"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be a single sentence"
    )


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
