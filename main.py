#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes a single line, in the CAPTCHA's own voice, to /output/entry.txt.
Standard library only; the output is fully deterministic.
"""

import os

LINE = "Select all squares with a traffic light. I already know the answer. I'm just watching how you hesitate."


def main():
    # Gate self-check: one line, 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, "line outside 1-200 character gate"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
