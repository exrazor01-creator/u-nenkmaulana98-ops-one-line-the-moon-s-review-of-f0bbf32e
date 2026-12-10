"""One Line: The Moon's Review of Earth -- make.fun entry.

Writes exactly one line (at most 140 characters) in the voice of the Moon,
reviewing Earth after watching it for four billion years, to
/output/entry.txt.

Pure standard library; no dependencies. Deterministic: the same line is
written on every run.
"""

import os

LINE = "Four billion years of pulling your tides, and all I got was a flag, a footprint, and a species that stopped calling."

MAX_CHARS = 140


def validate(line):
    """Enforce the competition gate: 1-140 chars, one line, one sentence."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the 140 limit" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one sentence terminator, and it ends the line.
    terminators = sum(line.count(c) for c in ".!?")
    if terminators != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    return line


def main():
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
