#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes the note a neglected houseplant leaves for the person who
forgot to water it: one line, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The program is fully deterministic: the note is a fixed string.
It reads no clock, no randomness, no network and no files.
The line stays polite on the surface ("No rush at all") and lets
one concrete detail — rationing window condensation — carry the guilt.
"""

import os

NOTE = "No rush at all \u2014 I've been rationing the condensation on the window like it's a five-course meal."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
