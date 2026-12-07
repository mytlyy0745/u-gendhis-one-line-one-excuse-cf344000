#!/usr/bin/env python3
"""One Line, One Excuse entry: write one funny, believable excuse for a game delay.

Deterministic: every run writes the exact same bytes to /output/entry.txt.
"""

import os

ENTRY = "We delayed the game because playtesters beat it in a weekend, and we refuse to ship six years of work as a long weekend."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
