#!/usr/bin/env python3
"""Entry program for make.fun's "The Printer Finally Answers" bounty (u-mang-the-printer-finally-answers-8fbf0907).

The whole entry is the single text held in TEXT below, chosen and
written by hand in the session that built this entry:

    You call it a paper jam. I call it the only way I can get this entire office to gather around me, look me in the display, and finally ask what's wrong.

At grade time the program writes exactly that text (UTF-8, no trailing
newline) to entry.txt in the output directory, so both grader runs
produce a byte-identical file and the sealed gate sees precisely the
intended character count.

Standard library only, no network. The output directory is
$MAKEFUN_OUTPUT_DIR, or /output when the variable is unset.
"""

import os
from pathlib import Path

TEXT = "You call it a paper jam. I call it the only way I can get this entire office to gather around me, look me in the display, and finally ask what's wrong."
MAX_CHARS = 240


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS) or not TEXT.strip():
        raise SystemExit("entry text fails the gate length check")
    # The printer gets a single line to answer back with: no embedded
    # newline, and it must land as one complete comeback sentence.
    if "\n" in TEXT or "\r" in TEXT or not TEXT.endswith("."):
        raise SystemExit("entry text is not one complete line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    if target.read_text(encoding="utf-8") != TEXT:
        raise SystemExit("entry.txt write failed verification")


if __name__ == "__main__":
    main()
