#!/usr/bin/env python3
"""Write one git commit message for a Friday 5 PM production hotfix.

The message is a single commit subject line: imperative mood, names what
broke (the Friday 5 PM deploy took production down) and that it is fixed,
in as few hard words as possible. It is written deterministically to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

MESSAGE = "Fix Friday 5 PM deploy that took prod down"


def main() -> int:
    if not (1 <= len(MESSAGE) <= 100) or not MESSAGE.strip():
        print("error: commit message must be 1-100 non-blank characters",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(MESSAGE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
