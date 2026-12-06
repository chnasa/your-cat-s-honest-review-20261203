#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun bounty entry.

Writes a single 114-character line (tournament champion v03) to
/output/entry.txt. Deterministic: no randomness, no network, no input.
"""
from pathlib import Path

ENTRY = "Two stars. Dinner arrived four minutes late, so I knocked his glass off the table and billed him in purrs and tax."

# v03 is the panel-approved entry (full panel LAYAK, definition A, 3 Dec 2026):
# a two-star Yelp-style review — dinner four minutes late, the glass pays
# for it, and the bill comes in purrs, plus tax. Entry text must stay
# byte-identical to v03; only code/comments around it may change.
# Deterministic: the same single line is written on every run.

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
