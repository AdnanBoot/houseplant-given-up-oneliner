#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

A houseplant that has given up speaks, deadpan and resigned.
Prints the one line and writes it to /output/entry.txt
(UTF-8, one line, 1-160 characters). Python 3.13 stdlib only.
"""

import os

LINE = (
    "You moved me four times this year and each spot had less light "
    "than the last, so I have stopped trying."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-160 characters,
    # one line, not only white space. Fail loudly here, never silently.
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
