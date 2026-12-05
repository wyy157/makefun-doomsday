#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — make.fun entry.

Writes one line to /output/entry.txt: the day the world ends,
with a short funny reason. The day and the reason fit each
other — the world ends the day the last person who knows how
the office printer works finally retires. Tuesday, March 2,
2027 really is a Tuesday.
"""

import os

TEXT = "The world ends Tuesday, March 2, 2027, when the last person who knows how the office printer works finally retires."
MAX_CHARS = 200  # the gate allows 1 to 200 characters


def entry_text():
    text = TEXT.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit("line is outside the 200-character limit")
    if "\n" in text:
        raise SystemExit("line must be a single line")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
