#!/usr/bin/env python3
"""Write one line to a past self before that regretted trade."""

import os

LINE = (
    "Past me, thumb off Long: it's 2:59 a.m., that 150x BTC trade dies "
    "on a 0.7% dip, and your last $50 becomes a liquidation email, "
    "unpaid rent, and a week of instant noodles you call 'discipline.'"
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
