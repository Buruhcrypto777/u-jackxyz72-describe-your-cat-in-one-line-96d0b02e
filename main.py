"""Describe Your Cat in One Line — entry for make.fun.

Holds the line as a constant, validates it against the competition gate
(single line, 1-200 characters, not only whitespace), then writes exactly
the line — no trailing newline — to /output/entry.txt.
Pure Python 3 standard library, deterministic: every run writes the same bytes.
"""

import os

ENTRY_LINE = (
    "Every night at 4 a.m., my one-eyed tabby Miko headbutts the bedroom "
    "door open and yowls until I move my feet — then she steals my pillow "
    "and the fern on the sill never recovered."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line, length):
    """Check the line against the gate; return a list of problems found."""
    problems = []
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if length > MAX_CHARS:
        problems.append(
            "line is %d characters, over the %d limit" % (length, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        problems.append("line contains a newline")
    return problems


def report_stats(line, length):
    """Print word and character counts plus the entry itself."""
    print("Characters: %d" % length)
    print("Words: %d" % len(line.split()))
    print("Entry: %s" % line)


def main():
    length = len(ENTRY_LINE)
    problems = validate(ENTRY_LINE, length)
    if problems:
        for problem in problems:
            print("INVALID: " + problem)
        raise SystemExit(1)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)

    print("Wrote %s" % OUTPUT_PATH)
    report_stats(ENTRY_LINE, length)


if __name__ == "__main__":
    main()
