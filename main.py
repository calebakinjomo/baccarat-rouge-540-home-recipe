#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe -- make.fun entry (program/v1).

Writes a single original inspired-by DIY recipe to /output/entry.txt.
Deterministic: the entry is a fixed string, so every run writes identical bytes.
"""

import os

ENTRY = """BACR 540 — HOME RECIPE (inspired-by, 100 ml EDP at 20%)
CONCENTRATE — 400 drops (~20 ml) in a 30 ml amber bottle, base→heart→top, swirl 30 s after each layer; 10% = in alcohol:
BASE: fir balsam 60, cedarwood Virginia 50, ambroxan 40, labdanum 40, oakmoss 10% 30.
HEART: hedione 50, amberwood 10% 30, jasmine absolute 10% 25.
TOP: saffron infusion 40 — steep 0.5 g threads in 10 ml alcohol a week ahead; ethyl maltol 35.
MACERATE: cap, keep dark 4 weeks; shake gently every 2–3 days. The sharp fir softens and the amber-sugar warmth blooms.
DILUTE: add 80 ml perfumer's alcohol (190 proof). Chill 48 h, filter through a coffee filter, rest 1 week.
WEAR & STORE: 2–3 sprays on pulse points; patch-test your inner arm first. Flammable — keep away from flame, mix in ventilated air. Store cool, dark, upright; best within 12 months.
READY WHEN: one spray lasts 6+ hours and the dry-down smells warm amber-sugar, not sharp fir. Buy aroma materials from a perfumery supplier, not candle fragrance oils."""


def main():
    # Gate check, mirroring the scorer: 1-1000 chars, not only whitespace.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry invalid: {len(ENTRY)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
