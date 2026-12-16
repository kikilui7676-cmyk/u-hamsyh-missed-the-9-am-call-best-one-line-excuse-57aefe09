"""Write the one-line excuse for the missed 9 AM call.

The line is fixed text: same bytes on every run, no clock, no randomness.
"""

import os

# Revision pass 1: checked the beats against the brief -- apology first
# (sting), a lived 8:57 incident second, resolution last (forgiveness).
# No alarm clock, no traffic: the two lines the brief tells us to dodge.
APOLOGY = "Sorry I missed the 9"
INCIDENT = "at 8:57 my ceiling started raining into a soup pot"
COST = "and the pot needed both hands"
RESOLUTION = "it's down to a drip now, so I'm yours"


def build_entry() -> str:
    """Assemble the single line from its beats."""
    return f"{APOLOGY} — {INCIDENT}, {COST}; {RESOLUTION}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    # Revision pass 2: guard the one-line contract and a sane length so a
    # future wording tweak cannot silently break the gate.
    assert "\n" not in entry
    assert 80 <= len(entry) <= 200, len(entry)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")


if __name__ == "__main__":
    main()
