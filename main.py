"""Funniest One-Line Excuse for Being Late.

One excuse, written to /output/entry.txt as a single line with no trailing
newline, then printed with its length. Make.fun bounty entry.
"""

import os

ENTRY = (
    "Sorry I'm late. I hit every green light and had no excuse, "
    "so I drove around the block until I thought of one."
)

MAX_LEN = 200
OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def check_entry() -> None:
    assert ENTRY.strip(), "entry is blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_LEN, f"entry is {len(ENTRY)} characters, over {MAX_LEN}"
    # The punchline lands last, so the excuse must close on it.
    assert ENTRY.rstrip().endswith("one."), "the punchline must close the entry"


def main() -> None:
    check_entry()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"{len(ENTRY)} characters")


if __name__ == "__main__":
    main()
