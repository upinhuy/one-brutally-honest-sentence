#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

The bio is a fixed, hand-written sentence (172 characters, one period).
No input is read, nothing is random: every run writes the same text.
"""

import os

ENTRY = (
    "Founder, engineer, and unpaid intern at the same startup \u2014 me \u2014 "
    "where the product is my code, the investor is my server bill, "
    "and the exit strategy is not being turned off."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Verify the file on disk is byte-for-byte the sentence we meant.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("written entry differs from the intended sentence")
    print(f"wrote /output/entry.txt ({len(written)} characters)")


if __name__ == "__main__":
    main()
