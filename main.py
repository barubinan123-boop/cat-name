#!/usr/bin/env python3
"""Make.fun bounty entry: Your Cat's Name and Why It's Called That: One Line.

Writes the cat's real name and the real reason behind it as one line of
plain text to /output/entry.txt (UTF-8, 1-280 characters).
"""

import os

ENTRY = "Nongtot got the name Nongtot for sitting in the doorway, living out the old Sundanese warning: 'ulah cicing di lawang panto, bisi nongtot bool' — don't sit in the doorway, or your butt sticks out."


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
