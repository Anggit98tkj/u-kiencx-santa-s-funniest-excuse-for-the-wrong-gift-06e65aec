#!/usr/bin/env python3
"""Write Santa's excuse for the wrong gift to /output/entry.txt."""

import os

ENTRY = (
    "Ho ho ho, sorry, kiddo! An elf swapped your label with Grandpa's, "
    "so he's popping wheelies on your bike, you've got his denture cream, "
    "and he refuses to trade back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
