#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

A program that writes the single text message a thirsty houseplant
sends its owner after a week without water, to entry.txt.

Deterministic: no input, no network, no randomness. The line is fixed.
"""

import os

TEXT = "I've started eating my own lower leaves. They taste like betrayal. And dust. Mostly dust."


def main():
    line = TEXT.strip()
    words = line.split()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 140, "entry must be 1-140 characters"
    assert len(words) <= 20, "entry must be at most 20 words"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Read back what was written and confirm it is exactly the gated line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt does not match the gated line"


if __name__ == "__main__":
    main()
