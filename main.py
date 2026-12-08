#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes the single funniest line a CAPTCHA challenge could say to a human
proving they are not a robot to /output/entry.txt.

The line (145 characters): the CAPTCHA opens with a smug "Interesting:",
recites the human's exact grid-test record -- failed the fire hydrants,
passed the buses, clicked a crosswalk with total confidence -- and lands
the sting: only a human is this wrong this fast. Machine voice throughout:
suspicious, faintly smug, fake-polite. No warm-up, no second line.
"""

import os

LINE = (
    "Interesting: you failed the fire hydrants, passed the buses, "
    "and clicked a crosswalk with total confidence. "
    "Only a human is this wrong this fast."
)


def main() -> None:
    # Gate self-check: one line, 1-200 UTF-8 characters, not blank.
    # Fail loudly instead of writing an invalid entry the scorer would zero.
    if not (1 <= len(LINE) <= 200):
        raise SystemExit("entry length %d outside 1-200" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry is not a single line")
    if not LINE.strip():
        raise SystemExit("entry is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back: the file on disk must be exactly the line we checked.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("read-back mismatch: entry.txt differs from LINE")
    print("wrote /output/entry.txt (%d characters)" % len(LINE))


if __name__ == "__main__":
    main()
