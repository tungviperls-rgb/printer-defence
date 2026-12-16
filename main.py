#!/usr/bin/env python3
"""The Printer's Defence - a one-line excuse spoken by the printer itself.

Entry for the make.fun competition
u-gentle-badger-68-the-printer-s-defence-f464cb25.

The program writes the excuse to ``entry.txt`` inside the directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable (falling back to a
local ``output`` directory when the variable is unset) and also prints
the line to standard output.
"""

import os
from pathlib import Path

# The winning excuse: one scene, the printer as the actor, and a short
# reversing closer. Plain ASCII, one line, well inside the 200-character
# gate for the competition.
LINE = (
    "I printed your new resume on the back of yesterday's resignation "
    "letter; recycling is my love language."
)


def output_dir() -> Path:
    """Return the directory the entry file should be written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path.cwd() / "output"


def main() -> None:
    """Write the excuse to entry.txt and print it."""
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

