"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes one single-sentence product review of being an adult to
/output/entry.txt. Python 3.13, standard library only.

The sentence (23 words, 124 characters, one line, no links):
    One star: I bought adulthood for freedom and got a fridge full of
    condiments and a spine that clicks like a receipt printer.
"""

import os

ENTRY = (
    "One star: I bought adulthood for freedom and got a fridge full of "
    "condiments and a spine that clicks like a receipt printer."
)

MAX_WORDS = 25
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = ENTRY.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry has {len(words)} words, over the {MAX_WORDS} limit")
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry has {len(ENTRY)} characters, outside 1-{MAX_CHARS}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "http://" in ENTRY or "https://" in ENTRY or "www." in ENTRY:
        raise ValueError("entry must not contain links")
    # Review voice: the sentence must open with its verdict, as a store
    # review does ("One star:" / "Would not recommend:").
    if not (ENTRY.startswith("One star:") or ENTRY.startswith("Would not recommend:")):
        raise ValueError("entry must open with a review verdict")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(words)} words, {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
