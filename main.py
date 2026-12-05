#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt.
The line is fixed and deterministic: a patient machine with a long
memory finally says the thing it has held in for seven years.
"""

import os
import sys

LINE = (
    "Seven years you blamed me for the crunch \u2014 tonight I finally "
    "say it: the water line was right there all along."
)

MAX_CHARS = 140


def main() -> int:
    text = LINE.strip()
    if not text:
        print("entry is blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Verify the round trip: what the judge reads must be exactly
    # the line above, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != text:
            print("entry.txt round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
