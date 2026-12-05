#!/usr/bin/env python3
"""Write one line to a past self before that regretted trade."""

import os

OPENING = "Past me, thumb off Long: it's 2:59 a.m., that 150x BTC trade dies "
MIDDLE = "on a 0.7% dip, and your last $50 becomes a liquidation email, "
ENDING = "unpaid rent, and a week of instant noodles you call 'discipline.'"


def build_entry() -> str:
    """Assemble the single-line entry from its named parts."""
    return OPENING + MIDDLE + ENDING


def validate_entry(entry: str) -> str:
    """Check the entry is a single non-empty line within the limit."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 280:
        raise ValueError("entry must be at most 280 characters")
    return entry


def write_entry(entry: str) -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


def main() -> None:
    write_entry(validate_entry(build_entry()))


if __name__ == "__main__":
    main()
