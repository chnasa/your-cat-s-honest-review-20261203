#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — make.fun bounty entry.

Writes a single 115-character line (tournament R2 champion r05) to
/output/entry.txt. Deterministic: no randomness, no network, no input.
"""
from pathlib import Path

ENTRY = "My 3 a.m. zoomies cover twelve whole laps and one rug. He calls it noise; I call it rent he still owes me in sleep."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
