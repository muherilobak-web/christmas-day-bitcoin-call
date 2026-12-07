#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes the forecast text to $MAKEFUN_OUTPUT_DIR/output/entry.txt.
Deterministic, no file reads, no network access.
"""

import os

ENTRY_TEXT = """Bitcoin trades $47,013, up 6.1% after a weekend low of $40,953, its lowest since January 2024, on an AI-threatens-encryption selloff. Daily closes: Dec 4 $45,500, Dec 5 $43,079, Dec 6 $47,201. U.S. spot Bitcoin ETFs lost $1.8B net in the week to Dec 5, including $535.7M on Dec 5 alone — the largest weekly outflow since Feb 24, 2025 — the institutional leg of the capitulation, so the bounce has room.

Buyers defended ~$41,000, lifting price ~15% in ~36 hours. Supply is tight: the April 2024 halving cut the block reward to 3.125 BTC.

Wrong if: a daily close below $43,079 (Dec 5 close) breaks the bounce structure, or another week of spot-ETF net outflows above $1B before Christmas.

Call: $52,000 on Christmas Day 2026 (Dec 25), range $48,000-$56,000, confidence 60%."""


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    target_dir = os.path.join(out_dir, "output")
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
