#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes a single one-line excuse to /output/entry.txt.
Pure standard library, deterministic, no network access.
"""

import os

EXCUSE = (
    "I read all three paragraphs, felt everything, and my brain "
    "responded with the emotional range of a vending machine."
)


def main():
    line = EXCUSE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 chars,
    # not only whitespace, exactly one line.
    assert 1 <= len(line) <= 280, "excuse must be 1-280 characters"
    assert "\n" not in line, "excuse must be a single line"
    assert line.strip(), "excuse must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
