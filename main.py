"""Funniest One-Line Excuse for Being Late.

Writes the winning line to /output/entry.txt (creating /output first) and
prints it to stdout.
"""

import os

ENTRY = "Sorry I'm late. A pigeon landed on my shoulder and I didn't want to be rude."

MAX_LEN = 200

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def check_entry() -> None:
    assert ENTRY.strip(), "entry is blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_LEN, f"entry is {len(ENTRY)} characters, over {MAX_LEN}"


def main() -> None:
    check_entry()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
