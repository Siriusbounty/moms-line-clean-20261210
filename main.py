#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — Sirius entry.

One line, word for word the way she says it: the fridge-door
warning, delivered at every age, in Bahasa Indonesia.
"""

import io
import os

LINE = "Tutup pintu kulkasnya, listrik mahal \u2014 kamu kira mama ini PLN?"
# One exact detail (PLN) beats any generic line about moms caring.


def main():
    os.makedirs("/output", exist_ok=True)
    with io.open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
