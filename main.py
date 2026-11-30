#!/usr/bin/env python3
"""One Word for Monday — writes the entry word to /output/entry.txt.

Entry word: "Munday" — an archaic English word for Monday. It reads as a
real day name, is easy to say and remember after hearing it once, and slides
into any sentence where "Monday" would go ("See you Munday").
"""

import os

WORD = "Munday"


def validate(word: str) -> str:
    """Gate: 1-16 chars per the brief (sealed scorer allows 1-20), exactly
    one word, no whitespace anywhere, no control characters."""
    if not isinstance(word, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(word) <= 16:
        raise ValueError("entry must be 1-16 characters")
    if word.strip() != word or not word.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must contain no whitespace at all")
    if any(ord(ch) < 0x20 for ch in word):
        raise ValueError("entry must contain no control characters")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return word


def main() -> None:
    word = validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
