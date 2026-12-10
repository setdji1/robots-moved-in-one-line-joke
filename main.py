#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt (1-240 UTF-8 characters, one line).
"""

import os

JOKE = (
    "My smart kettle now refuses to boil before 7 a.m. — it cited "
    "'work-life balance', so I make my morning tea like a hostage negotiator."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
