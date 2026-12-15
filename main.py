#!/usr/bin/env python3
"""One-line excuse for the missed 9 AM call.

The whole entry is a single sentence, assembled from the pieces of the
morning it describes so the timestamps stay easy to audit: the incident
at 8:54, the rescue finished at 9:07 -- seven minutes too late.
"""

import os
from pathlib import Path

APOLOGY = "Sorry"
# 8:54 is six minutes before the call: close enough to sting, too
# late to fix. 9:07 is the proof the 9 AM call was already lost.
INCIDENT = "my kid superglued his hand to the fridge at 8:54"
RESCUE = "olive oil and three lies freed him by 9:07"


def excuse_line() -> str:
    return f"{APOLOGY} — {INCIDENT}; {RESCUE}."


def output_directory() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path(__file__).resolve().parent / "output"


def check_gate(line: str) -> None:
    """Enforce the bounty gate before anything touches disk."""
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    size = len(line.encode("utf-8"))
    if not 1 <= size <= 120:
        raise ValueError(f"entry is {size} UTF-8 bytes; gate allows 1-120")


def main() -> None:
    line = excuse_line()
    check_gate(line)
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")
    print(entry_path)


if __name__ == "__main__":
    main()
