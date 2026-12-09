#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun
u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.

Writes one mouth-watering plain-text sentence describing the single
best real-world upgrade that turns a packet of instant noodles into
a restaurant-grade bowl, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, no network, no clock, no randomness: running it twice
writes identical bytes. The line is written with no trailing newline,
so the file holds exactly the line and nothing else.
"""

import os
import sys

# One upgrade, one sentence: a spoonful of peanut butter whisked into
# the broth with a squeeze of lime turns 50-cent noodles into a creamy
# satay ramen worth ten times the packet.
LINE = "Whisk a spoonful of peanut butter and a squeeze of lime into the broth, and your 50-cent noodles turn into a creamy satay ramen worth ten times the packet."


def main() -> int:
    if not 1 <= len(LINE) <= 180:
        print(f"error: line is {len(LINE)} characters, must be 1-180",
              file=sys.stderr)
        return 1
    if LINE.strip() == "" or "\n" in LINE:
        print("error: line must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(dest, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: output does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
