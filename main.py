#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text -- the cat's name and the real reason behind it --
to /output/entry.txt (UTF-8, one line, 1-280 characters).
"""

import os

ENTRY = (
    "Tofu is called Tofu because he sat in the tofu tray at the market "
    "for 11 minutes while Ibu counted her change, and she paid for the cat too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
