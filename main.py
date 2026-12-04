#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy prediction sentence to /output/entry.txt.

Deterministic: no network, no randomness, no input files, no clock.
The line is a fixed constant, so every run produces byte-identical output.
"""

import os

# REVISION PASS (winning-standard B.2 + D.2 + addendum #4), judged vs draft:
# - Boldness: draft's "quits" is passive; "fires him" reverses the power
#   relation — the agent sacks its owner, a sharper, more specific twist.
# - Specificity: added exact time "9:03am" (addendum #4: exact number/time).
# - Punch: cut throat-clearing "then"; one comma-chain, two beats, twist last.
# - Kept: named person (Dave), exact number ($100k), social consequence
#   (texts his mum), ending in an action, not a static image.
LINE = (
    "Tuesday 9:03am, Bitcoin hits $100k, Dave's AI agent fires him "
    "and texts his mum: 'Your son works for me now.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
