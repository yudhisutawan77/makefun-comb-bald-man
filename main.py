#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single sales line (87 characters) to the entry output file.
Output resolution, in order: ENTRY_OUT (file or directory),
MAKEFUN_OUTPUT_DIR, /output/entry.txt, then the working directory.
"""

import os
import sys

SALES_LINE = "Hand-silvered mirror, $12 \u2014 finally see the face everyone else keeps describing to you."

FALLBACK_PATH = "/output/entry.txt"


def resolve_target():
    """Pick where the entry text goes: ENTRY_OUT, then MAKEFUN_OUTPUT_DIR,
    then /output/entry.txt. ENTRY_OUT may name a file or a directory."""
    entry_out = os.environ.get("ENTRY_OUT")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return FALLBACK_PATH


def write_text(target, text):
    """Write text to target, creating its parent directory if needed."""
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    try:
        write_text(resolve_target(), SALES_LINE)
    except OSError:
        write_text(os.path.join(os.getcwd(), "entry.txt"), SALES_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
