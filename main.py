#!/usr/bin/env python3
"""One Funny Line — make.fun entry (V1).

Writes one funny line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set).

Standard library only, no network, deterministic: every run writes the
same bytes.
"""

import os

# Gate: the entry must be UTF-8 text of 1 to 200 characters (code points).
MAX_CHARS = 200

ENTRY = (
    "The lift broke, so I took the stairs \u2014 all fourteen floors \u2014 "
    "and arrived just in time for my own leaving party."
)

# The line is one setup (broken lift, fourteen floors of stairs) with one
# payoff that reframes it (the climb ends at the climber's own leaving party).
assert 1 <= len(ENTRY) <= MAX_CHARS, "entry outside the 1-200 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
