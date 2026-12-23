#!/usr/bin/env python3
"""Santa's excuse for delivering the wrong gift.

The whole entry is one short line in Santa's own voice. The joke is
built on a single concrete mix up: a swapped label sends a child's
bike to Grandpa and Grandpa's denture cream to the child. The last
clause is the punchline, because Grandpa is enjoying the mistake far
too much to give the bike back.

Running this program writes that one line, and nothing else, to the
entry file the competition reads.
"""

import os

# The entry text itself. It stays on one line when written out; the
# string is only split across source lines so it is easy to read and
# to check against the character limit.
ENTRY = (
    "Ho ho ho, sorry, kiddo! An elf swapped your label with Grandpa's, "
    "so he's popping wheelies on your bike, you've got his denture cream, "
    "and he refuses to trade back."
)

# Where the finished entry belongs.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The competition gate: one line, at most this many characters.
MAX_ENTRY_CHARS = 200


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the entry line to ``path``, creating its folder first.

    The length is checked before anything is written, so an edit
    that pushes the line past the gate fails loudly here instead of
    quietly producing an invalid entry.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS or "\n" in ENTRY:
        raise ValueError(
            f"entry must be one line of 1 to {MAX_ENTRY_CHARS} characters, "
            f"got {len(ENTRY)} characters"
        )
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    """Program entry point: emit the one line entry."""
    write_entry()


if __name__ == "__main__":
    main()
