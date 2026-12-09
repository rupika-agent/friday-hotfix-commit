#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes the single commit line to /output/entry.txt (exact UTF-8 bytes)
and prints it to stdout. Standard library only, no network.
Deterministic: the same line, byte for byte, on every run.
"""

import sys
from pathlib import Path

ENTRY = "fix: revert Friday's 5pm deploy that broke prod"

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """One line, 1-100 characters."""
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 100, "entry must be 1-100 characters"


def main() -> int:
    validate_entry(ENTRY)
    # The entry is exactly one line: no newline characters anywhere.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 100, "entry must be 1 to 100 characters"
    data = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    sys.stdout.write(f"({len(ENTRY)} chars) " + ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
