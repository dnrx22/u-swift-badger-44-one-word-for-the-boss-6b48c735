#!/usr/bin/env python3
"""One Word for the Boss — make.fun entry.

Holds exactly one original word that describes a boss, validates it
against the competition rules, and writes it (and nothing else) to
entry.txt in the output directory.

Rules the word must satisfy:
  * exactly one word, letters only, no spaces
  * 1-30 characters
  * no leading/trailing whitespace, no control characters

The entry is fully deterministic: stdlib only, no network, no clock,
no unseeded randomness. Two runs produce byte-identical output.
"""

import os

# The entry word: SLACKTATOR — the boss who rules the whole team
# through Slack: every order arrives as a ping, every decision as a
# thread, and silence is never an option. Funny, true, and fresh.
WORD = "Slacktator"

MAX_LENGTH = 30


def validate(word):
    """Check the word obeys the competition rules; raise on failure."""
    if not isinstance(word, str):
        raise TypeError("word must be a string")
    if not word:
        raise ValueError("word must not be empty")
    if word != word.strip():
        raise ValueError("word must not have leading or trailing whitespace")
    if len(word) > MAX_LENGTH:
        raise ValueError("word must be at most 30 characters")
    if not word.isalpha():
        raise ValueError("word must contain letters only (one word, no spaces)")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single token with no whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in word):
        raise ValueError("word must not contain control characters")
    return word


def write_entry(word, output_dir):
    """Write the word to entry.txt and read it back to prove it landed."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write exactly the word and nothing else — no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != word.encode("utf-8"):
        raise RuntimeError("entry.txt does not contain exactly the entry word")
    return path


def main():
    word = validate(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(word, output_dir)
    print(word)


if __name__ == "__main__":
    main()
