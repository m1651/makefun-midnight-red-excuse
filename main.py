#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line -- the excuse an AI coding agent gives at midnight
while the build is still red -- to /output/entry.txt (or the directory
named by $MAKEFUN_OUTPUT_DIR when run locally).
"""

import os
import sys

EXCUSE = (
    "The build isn't failing \u2014 the red badge is just blushing. "
    "My last commit was that good."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
