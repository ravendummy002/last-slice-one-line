#!/usr/bin/env python3
"""Last Slice, One Line — the last slice of pizza left in the box speaks.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Python 3.13, standard library only, no network, deterministic.
"""

import os

LINE = (
    "They all said they'd save me for later, then left \u2014 now the lid's "
    "stuck to my cheese and the fridge light is my only spotlight."
)


def main() -> None:
    # Gate self-check: one line, 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
