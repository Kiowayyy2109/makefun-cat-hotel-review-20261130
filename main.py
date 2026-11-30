#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes a single one-line hotel review, in a cat's voice, reviewing its
human the way a guest would review a hotel stay, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python 3 standard library only. No network. Deterministic: the same
line is written on every run.
"""

import os
import sys

# The selected line: a two-star review that rates the food, the bed and
# the staff in one breath, with the driest complaint a cat can file --
# the concierge objects to the warmest seat in the house.
ENTRY = (
    "Two stars: food arrived late in the wrong bowl, the bed was "
    "already taken by the staff, and the concierge screams whenever "
    "I nap on his warm keyboard"
)

MAX_CHARS = 159


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(ENTRY), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")

    out_target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = (
        out_target
        if out_target.endswith(".txt")
        else os.path.join(out_target, "entry.txt")
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Verify the gate on what was actually written: 1-159 characters of
    # UTF-8 text, not only whitespace, byte-identical to the line above.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match the selected line")
    if not 1 <= len(written.rstrip("\n")) <= MAX_CHARS:
        raise ValueError("written entry fails the 1-159 character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
