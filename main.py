#!/usr/bin/env python3
"""Entry for the make.fun one-line excuse contest.

The excuse confesses to a specific offence, names the person owed the
apology, and lands the consequence on her meeting instead of on the
speaker: Dana's deck, slide 3, a car, and slide 4 as the all-clear.
"""

import os

LINE = (
    "Sorry, Dana — I got here at 8:40, saw your 9 a.m. deck had my "
    "name on slide 3, and hid in my car until slide 4."
)

MAX_CHARS = 160


def validate(line):
    """Check the contest gate: one line, non-empty, within the cap."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


ANCHORS = ("Dana", "8:40", "slide 3", "slide 4")


def check_anchors(line):
    """The joke dies without its named person and precise anchors."""
    missing = [a for a in ANCHORS if a not in line]
    if missing:
        raise ValueError(f"entry lost its anchors: {missing}")
    return line


def write_entry(line, path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


def main():
    line = check_anchors(validate(LINE))
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
