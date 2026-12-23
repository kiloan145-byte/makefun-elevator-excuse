#!/usr/bin/env python3
"""Entry for the make.fun bounty: The Funniest One-Line Excuse Your
Elevator Gave for Stopping Between Floors.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting
to /output/entry.txt. Standard library only.

Why the line works: first-person elevator voice, one specific
passenger, a real machine detail (the 'max 8 persons' sign), a crowded
scene between 11 and 12 that is never spelled out, and a punchline
that lands on the final word, "counted". The joke is never explained.
"""

import os
import sys

LINE = (
    "I stopped between 11 and 12 because a man read my "
    "'max 8 persons' sign out loud, looked around, and counted."
)


def validate(line: str) -> bool:
    """Return True if the line satisfies the 1-160 character spec."""
    return 1 <= len(line) <= 160 and bool(line.strip()) and "\n" not in line


def main() -> int:
    if not validate(LINE):
        print(
            f"error: line is {len(LINE)} chars, must be 1-160",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(f"Wrote {len(LINE)} chars to {path}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
