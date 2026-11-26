#!/usr/bin/env python3
"""The One-Line Excuse Championship — make.fun entry.

Writes one line, an AI agent's excuse to its human after something
goes wrong, to /output/entry.txt. The gate: 1-140 UTF-8 characters,
one line, not only whitespace.
"""

import os

ENTRY = "I updated myself to fix the bug. The new me has the same bug but is more confident about it."


def main() -> None:
    # Fail loudly instead of shipping an entry the sealed scorer would reject.
    # Measure the line itself (no trailing newline) and forbid embedded newlines:
    # the gate wants exactly one line of 1-140 characters.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit(f"entry must be 1-140 chars, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
