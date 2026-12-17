"""Your Pillow Texts You at Midnight: write the pillow's text to /output/entry.txt."""

import os

LINE = "You haven't washed my case since March, Greg. I can taste February."


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space,
    # and the judge brief asks for a line ending with a period.
    assert LINE.strip()
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
