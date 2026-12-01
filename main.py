#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes one line (at most 140 characters): a complaint a pet cat or dog
would make about its human, to /output/entry.txt (or output/entry.txt
when /output is not writable).
"""

import os

ENTRY = "You moved my sunny spot to plug in your laptop, so now I sunbathe on the cold side of the rug like a peasant."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. The complaint is a particular animal's day: the
# sunny spot was moved for a laptop charger, so the pet sunbathes on the
# cold side of the rug "like a peasant" — the punchline is the peasant
# framing, not the usual walks, dinner or vacuum lines.
assert 1 <= len(ENTRY) <= 140, "entry outside the sealed 1-140 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
