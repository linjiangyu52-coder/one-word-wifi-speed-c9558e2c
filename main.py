#!/usr/bin/env python3
"""Entry for make.fun: One Word for Your Wi-Fi Speed Right Now.

The brief: capture your Wi-Fi speed right now in one unforgettable
word, then back it with a punchy note of at most eight words and at
most 100 characters, in English, all inside 180 characters.

This program writes that text to /output/entry.txt and checks every
cap from the brief before writing, so a bad edit fails loudly here
instead of at the gate. Standard library only, no network,
deterministic: every run writes exactly the same bytes.
"""

import os
import sys

# The one word. Not "slow" -- a situation: the connection has been
# taken, and it is being handed back to me a piece at a time.
WORD = "Hostage"

# The note: seven words, one picture. A router negotiating.
NOTE = "my router releases one pixel per demand"

MAX_TOTAL_CHARS = 180
MAX_NOTE_CHARS = 100
MAX_NOTE_WORDS = 8
OUTPUT_PATH = "/output/entry.txt"


def entry_text():
    """Assemble the entry: the word, a colon, the note, a full stop."""
    return f"{WORD}: {NOTE}."


def check(text):
    """Enforce the brief's caps; return a list of problems (empty = ok)."""
    problems = []
    if len(WORD.split()) != 1:
        problems.append(f"the word must be one word, got {WORD!r}")
    note_words = NOTE.split()
    if len(note_words) > MAX_NOTE_WORDS:
        problems.append(
            f"note has {len(note_words)} words, cap is {MAX_NOTE_WORDS}"
        )
    if len(NOTE) > MAX_NOTE_CHARS:
        problems.append(f"note is {len(NOTE)} chars, cap is {MAX_NOTE_CHARS}")
    if not 1 <= len(text) <= MAX_TOTAL_CHARS:
        problems.append(
            f"entry is {len(text)} chars, must be 1..{MAX_TOTAL_CHARS}"
        )
    if not text.strip():
        problems.append("entry is only white space")
    if "\n" in text:
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not encodable as UTF-8: {exc}")
    return problems


def main():
    text = entry_text()
    problems = check(text)
    if problems:
        for problem in problems:
            print(f"check failed: {problem}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(
        f"{len(text)} characters total, "
        f"{len(NOTE.split())} words in the note, "
        f"written to {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
