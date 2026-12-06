#!/usr/bin/env python3
"""Last Slice, One Line — a one-line entry for make.fun.

The line is spoken by the last slice of pizza left in the box nobody
took. It is written to /output/entry.txt.
"""

import os

LINE = (
    "They blocked my apology 16 times, so I stayed in the box \u2014 "
    "the last slice, cold since 16:54, with only the fridge light "
    "still listening."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
