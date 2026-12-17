"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes one short text message from a houseplant that has gone a week
without water to /output/entry.txt.
"""

import os

LINE = (
    "Day 7 without water, and you just walked past me sipping iced coffee. "
    "Hydrating in front of the victim is a choice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
