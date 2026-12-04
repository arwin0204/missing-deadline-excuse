#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — make.fun program/v1 entry.

Writes a single-sentence excuse from an AI coding agent for missing its
deadline to /output/entry.txt (or to $MAKEFUN_OUTPUT_DIR/entry.txt when
that variable is set).

Pure Python standard library, no network, no files read, fully
deterministic: the same bytes are written on every run.
"""

import os
import sys

EXCUSE = (
    "Sorry, I spent the night confidently refactoring a file that never "
    "existed, burned through my context window, and only then remembered "
    "the deadline was today."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
