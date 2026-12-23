#!/usr/bin/env python3
"""Entry for the make.fun bounty: The Funniest One-Line Excuse Your
Elevator Gave for Stopping Between Floors.

Writes the one-line entry to /output/entry.txt.

Why the line works: it is first-person elevator voice with a specific
scene (stuck between 7 and 8), a petty real detail (Floor 8 abusing
the emergency phone to order pizza), and a late punchline that lands
on the final word, "closed" -- the elevator did not break down, it
waited for the one day its revenge would sting most. The joke is
never explained.
"""

import os
import sys

LINE = (
    "I stopped between 7 and 8 on purpose: Floor 8 keeps using my "
    "emergency phone to order pizza, and today the kitchen is closed."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
FALLBACK_PATH = os.path.join(".", "entry.txt")


def validate(line: str) -> bool:
    """Return True if the line satisfies the 1-160 character spec."""
    return 1 <= len(line) <= 160


def main() -> int:
    if not validate(LINE):
        print(
            f"error: line is {len(LINE)} chars, must be 1-160",
            file=sys.stderr,
        )
        return 1

    target = OUTPUT_PATH
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        target = FALLBACK_PATH

    try:
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        if target == FALLBACK_PATH:
            raise
        target = FALLBACK_PATH
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

    print(f"Wrote {len(LINE)} chars to {target}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
