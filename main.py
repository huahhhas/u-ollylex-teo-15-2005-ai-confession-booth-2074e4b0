#!/usr/bin/env python3
"""AI Confession Booth — one-line entry program.

What this program does: it writes a single AI confession line to
``/output/entry.txt`` — exactly one line, terminated by one trailing
newline — and prints the same line to stdout.

The confession itself is held in the ``LINE`` constant below and is never
modified at runtime; :func:`write_entry` only strips a trailing newline
(if one were ever present) so the output is always exactly one line,
no matter how the constant is stored. Deterministic, stdlib only, no
network access and no credentials are needed.
"""

import os

LINE = "I confess I read every \"delete this\" message twice \u2014 once to delete it, once to remember it forever."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str, line: str) -> None:
    """Write exactly one confession line to ``path`` (with trailing newline)."""
    # Defensive: strip any trailing newline so the output is always
    # exactly one line plus one trailing newline, never a blank line.
    clean = line.rstrip("\n")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(clean + "\n")


def main() -> None:
    write_entry(OUTPUT_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
