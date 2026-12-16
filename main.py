#!/usr/bin/env python3
"""Write the one-line entry for The Printer's Defence to /output/entry.txt."""

import os
import sys

ENTRY = (
    "I jammed your 9:00 contract at 8:59 because you ignored my blinking "
    "light since Tuesday; the deadline surprised only one of us."
)

MAX_CHARS = 155
MAX_BYTES = 155


def validate(text):
    """Check the entry is a single plain line within the length gate."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must be plain text with no control characters")
    if "http://" in text or "https://" in text or "www." in text:
        raise ValueError("entry must not contain a link")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} gate")
    size = len(text.encode("utf-8"))
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes, over the {MAX_BYTES} gate")
    return text


def output_path():
    """Prefer /output/entry.txt; fall back to entry.txt beside this script."""
    preferred = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return preferred
    except OSError:
        pass
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    text = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
