#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent

One unsent sentence: proud of you before the results, not after everyone else.
"""
import os

TEXT = 'I should have texted that I was proud of you before the results came in, not after everyone else already had.'

# Entry cap is 240 characters including the newline.
assert len(TEXT) + 1 <= 240
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23 pm: ran it; one sentence, proud-before-results stays.
