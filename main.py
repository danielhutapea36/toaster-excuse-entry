#!/usr/bin/env python3
"""One-line toaster excuse entry.

Writes exactly one line of English (<=160 chars, first-person toaster
voice, no quotes, no title) to /output/entry.txt.
Stdlib only; deterministic.
"""

import os

LINE = "You cranked me to seven, wandered off to scroll your phone, and now I am the villain for doing exactly what seven means."


def main():
    # Enforce the competition's own shape: one line, 1-160 chars, no quotes.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, "line violates entry rules"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
