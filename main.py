#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single original line of plain text to /output/entry.txt.
Python standard library only; deterministic; no network access.
"""

import os

LINE = "Gold pays no yield, yet Bitcoin's 16.5% 1-day crash to $44,600 \u2014 survival comes first; central banks buying 1,000 tonnes a year back gold."


def main() -> None:
    if not (1 <= len(LINE) <= 140):
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-140")
    if not LINE.strip():
        raise SystemExit("line must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check: the file on disk must be byte-identical to the line.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise SystemExit("verification failed: /output/entry.txt differs from LINE")


if __name__ == "__main__":
    main()
