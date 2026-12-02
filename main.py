#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire -- make.fun entry.

Writes the one line that sells sunscreen to a vampire to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line was written for this bounty from scratch: it addresses the
vampire directly, names the sunscreen, and sells it on the one thing
the vampire actually misses -- daylight life, starting with brunch.
"""

import os

# The entry: one line, at most 199 characters, selling sunscreen to a vampire.
LINE = (
    "Your real curse isn't immortality, vampire \u2014 it's missing brunch. "
    "One bottle of sunscreen, and Saturday at noon is yours again."
)

MAX_CHARS = 199


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d characters, over the %d cap" % (len(line), MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
