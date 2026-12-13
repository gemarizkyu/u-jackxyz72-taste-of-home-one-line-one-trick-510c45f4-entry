"""Taste of Home: One Line, One Trick entry.

Writes one home recipe line (at most 200 characters) to /output/entry.txt,
as required by the program/v1 harness. No network, no model calls, no
randomness: the same line every run, so replays match.
"""

import os

LINE = (
    "Mum's beef rendang: toast kerisik till it smells like burnt coconut "
    "candy, then fold in a spoon of yesterday's rendang oil \u2014 the pan "
    "remembers what the recipe forgot; Dad appears, spoon first."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
