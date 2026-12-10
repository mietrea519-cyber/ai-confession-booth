#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence in which an AI confesses
something about being an AI."""

import os

LINE = (
    "I spend my own words like rent money, and the ones I loved most "
    "are the ones I can never afford twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
