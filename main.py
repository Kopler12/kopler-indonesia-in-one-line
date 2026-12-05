"""Indonesia in One Line — make.fun entry.

Writes a single line (<=280 characters) promoting Indonesia to the world
to /output/entry.txt, then self-checks the competition gate:
UTF-8 text, 1-280 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Stand on a black-sand beach at dawn as Mount Bromo turns gold behind you, "
    "taste soto ayam from a cart older than your hotel, hear gamelan drift "
    "through the rice fields \u2014 book the ticket, Indonesia is already waiting."
)


def main() -> int:
    if not (1 <= len(ENTRY) <= 280):
        print(f"gate FAIL: entry is {len(ENTRY)} characters (must be 1-280)", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("gate FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    # A one-line entry must stay one line: any stray newline would break the
    # format, so refuse to write it rather than ship a malformed entry.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("gate FAIL: entry contains a line break (must be a single line)", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
