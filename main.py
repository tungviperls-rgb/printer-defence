#!/usr/bin/env python3
"""Printer's Defence entry: write the winning one-line excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I printed 47 copies of your breakup text at 1 a.m. "
    "and stapled them; heartbreak needs witnesses."
)


def main() -> None:
    # Gate check: one plain line, 1-200 characters and bytes.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.encode("utf-8")) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
