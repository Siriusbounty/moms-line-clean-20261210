#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — Sirius entry.

One line, in Bahasa Indonesia, the way she actually says it:
the fridge door, the electricity bill, and PLN.
"""

import os

LINE = "Tutup pintu kulkasnya, listrik mahal \u2014 kamu kira mama ini PLN?"
# One exact detail (PLN) beats any generic line about moms caring.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
