#!/usr/bin/env python3
"""One Line to Your Younger Self — writes the entry line to /output/entry.txt.

The line is judged blind, pairwise, against a brief that rewards a line only
this person's older self could write: a specific life actually lived, landing
in one breath, with a turn that stays after a single reading. So the line is
one concrete memory (three years of guitar, a girl who leaves in June) whose
purpose gets reversed in the second half — the effort was never for her.
"""

import os

LINE = "You will spend three years learning guitar to impress a girl who leaves in June — learn it for the bus rides home instead."

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space, on a single line.
assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert LINE.strip() == LINE and "\n" not in LINE, "line must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
