#!/usr/bin/env python3
"""One-line entry: your mom's most repeated line.

Writes the line to /output/entry.txt for the make.fun judge.
"""

import os

LINE = "Tutup pintu kulkasnya, listrik mahal — kamu kira mama ini PLN?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
