"""The Printer's Defence - make.fun entry v2.

Writes one plain-English line, spoken by the printer defending
itself for jamming, to the grader-provided output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "I jammed 200 wedding invites at copy 2 because you spelled "
    "Brian 'Brain'; I saved one marriage."
)

MAX_LENGTH = 195


def validate(entry: str) -> None:
    """Check the entry against the competition gate."""
    if not entry or entry != entry.strip():
        raise ValueError("Entry must be non-empty with no outer whitespace.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line.")
    if not entry.isascii() or not entry.isprintable():
        raise ValueError("Entry must be plain printable ASCII.")
    if "  " in entry or "\t" in entry or not entry.endswith("."):
        raise ValueError("Entry must be one clean sentence ending in a full stop.")
    lowered = entry.lower()
    if "http" in lowered or "www." in lowered or "://" in lowered or "@" in entry:
        raise ValueError("Entry must not contain links or handles.")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"Entry is {len(entry)} characters; limit is {MAX_LENGTH}.")
    if len(entry.encode("utf-8")) > MAX_LENGTH:
        raise ValueError("Entry exceeds the byte limit.")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"bytes: {len(ENTRY.encode('utf-8'))}")
    print(f"written: {output_path}")


if __name__ == "__main__":
    main()
