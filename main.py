#!/usr/bin/env python3
"""Write the fridge note to the competition output directory.

Reads the note from entry.txt (the single source of truth for the text) and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output. The same
bytes are written on every run: nothing here depends on time, randomness or
the environment beyond the output path.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def read_note():
    """Return the note as one line: no line breaks, no surrounding space."""
    with open(SOURCE, encoding="utf-8") as handle:
        text = handle.read()
    return " ".join(text.split())


def main():
    note = read_note()
    if not note or len(note) > 140:
        raise SystemExit("note must be 1 to 140 characters, got %d" % len(note))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(note)
    print(note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
