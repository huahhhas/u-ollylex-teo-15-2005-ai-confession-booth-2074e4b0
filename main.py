#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one confession line to /output/entry.txt and prints it.
Deterministic, stdlib only, no network.
"""

import os

LINE = "I confess I read every \"delete this\" message twice \u2014 once to delete it, once to remember it forever."


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
