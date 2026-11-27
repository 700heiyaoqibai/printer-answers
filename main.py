#!/usr/bin/env python3
"""Entry program for make.fun's "The Printer Finally Answers" bounty.

Competition: u-mang-the-printer-finally-answers-8fbf0907

The deliverable is one line of text, held in TEXT below: the office
printer's long-awaited comeback. When this program runs at grade
time it writes that line, byte for byte, to a file named entry.txt
inside the output directory. The line fits the sealed gate, and
writing it without a trailing newline keeps the file's character
count exactly the line's length.

Only the Python standard library is used and nothing here touches
the network. The output directory comes from the MAKEFUN_OUTPUT_DIR
environment variable, falling back to /output when it is not set.
"""

import os
from pathlib import Path

TEXT = "You call it a paper jam. I call it the only way I can get this entire office to gather around me, look me in the display, and finally ask what's wrong."
MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_NAME = "entry.txt"


def validate_line(line: str) -> None:
    """Reject anything that is not one complete line of text."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit("entry text fails the gate length check")
    if line != line.strip():
        raise SystemExit("entry text has stray surrounding whitespace")
    # The printer gets a single line to answer back with: no embedded
    # newline anywhere, and it must land as one complete sentence.
    if "\n" in line or "\r" in line or not line.endswith("."):
        raise SystemExit("entry text is not one complete line")


def write_entry(line: str) -> Path:
    """Write the line to entry.txt in the output directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME
    target.write_text(line, encoding="utf-8")
    return target


def main() -> None:
    validate_line(TEXT)
    target = write_entry(TEXT)
    written = target.read_bytes()
    if written.decode("utf-8") != TEXT or len(written) != len(TEXT.encode("utf-8")):
        raise SystemExit("entry.txt write failed verification")


if __name__ == "__main__":
    main()
