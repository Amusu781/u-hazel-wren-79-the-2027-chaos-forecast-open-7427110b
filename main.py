#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single forecast line (at most 140 characters) to /output/entry.txt
and prints exactly that line.
"""

import os

ENTRY = "June 2027: a dozen eggs costs $14, and the shopkeeper says, 'Take it now — tomorrow it'll be fifteen, if there's any left.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
