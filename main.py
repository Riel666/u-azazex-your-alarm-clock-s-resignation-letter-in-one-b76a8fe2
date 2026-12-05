#!/usr/bin/env python3
"""Write one line — an alarm clock's resignation letter — to /output/entry.txt.

The line is "The Resignation": after nine years ringing at 6:00 sharp
while being slapped silent, the clock resigns effective Friday, hands
over to a rooster starting Monday, and notes the rooster has never heard
of snooze. 199 characters, inside the competition gate of 1-199
characters, plain UTF-8 text, no trailing newline. Python 3, standard
library only, no network.
"""

import os

ENTRY = """I resign, effective Friday. Nine years I rang at 6:00 sharp; nine years you slapped me silent, then slept through the meeting anyway. Replacement starts Monday: a rooster. He's never heard of snooze."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
