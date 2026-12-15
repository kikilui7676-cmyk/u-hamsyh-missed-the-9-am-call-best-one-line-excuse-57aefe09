#!/usr/bin/env python3
"""Write the one-line excuse for the missed 9 AM call to entry.txt.

He was not absent. He was punctual, prepared, and employed by
the wrong company for roughly twenty minutes.
"""

import os
import sys
from pathlib import Path

# Three beats: the apology, the misplacement, the consequences.
# The reveal about who he is belongs to somebody else, at the end.
APOLOGY = "Sorry, I did join a 9 AM call \u2014 the wrong company's."
CONSEQUENCES = (
    "I gave my update, got assigned two tasks, "
    "and only then did someone ask who I was."
)


def build_excuse() -> str:
    # Normalise whitespace so the line is identical however the
    # constants above happen to be wrapped in the source.
    return " ".join(f"{APOLOGY} {CONSEQUENCES}".split())


def main() -> int:
    excuse = build_excuse()
    if "\n" in excuse or not excuse.strip():
        print("excuse must be one non-empty line", file=sys.stderr)
        return 1
    # The excuse has to name the call it is excusing; without the
    # 9 AM anchor it could be pasted under any missed meeting.
    if "9 AM" not in excuse:
        print("excuse lost its 9 AM anchor", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes((excuse + "\n").encode("utf-8"))
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
