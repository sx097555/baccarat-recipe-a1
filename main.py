#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes the DIY home recipe to /output/entry.txt.
The recipe is an original inspired-by blend built from the public
notes of Baccarat Rouge 540 (saffron/jasmine top, amberwood/ambergris
heart, fir balsam/cedar/sugar cane/ambroxan/oakmoss base).

Formula check, done before writing:
- concentrate drops add up: 8+10+20+12+6+10+12+12+5+5 = 100 drops = 5 mL
- dilution: 5 mL concentrate + 20 mL perfumer's alcohol = 25 mL at 20% (EDP)
- oakmoss: 5 drops of a 10% solution in 100 drops = 0.5% of concentrate,
  x 20% dilution = 0.1% in the finished scent (the IFRA limit)
- gate: entry must be 1-1000 UTF-8 characters, not only whitespace
"""

import os

ENTRY = """BR540 at Home — 25 mL EDP (20%)
Concentrate (100 drops = 5 mL): saffron absolute 3% 8 drops, jasmine sambac absolute 10% 10, ambroxan 10% 20, amberwood (cedramber) 10% 12, ambrette seed CO2 6, fir balsam absolute 50% 10, cedarwood Virginia 12, ethyl maltol 10% 12, oakmoss absolute 10% 5, perfumer's alcohol 5. Buy: Perfumer's Apprentice, Eden Botanicals or Pell Wall.
1. Add drops to a 30 mL amber bottle, base notes first (fir balsam, cedar, oakmoss, ethyl maltol), then heart (ambroxan, amberwood, ambrette), then top (saffron, jasmine). 2. Add 20 mL perfumer's alcohol (190-proof) = 20% EDP. 3. Macerate 4 weeks, cool and dark, shake daily week 1, weekly after. Oakmoss lands at 0.1% in the finished scent (IFRA limit).
Wear: 2 sprays on pulse points, never rub. Ready when the sharp saffron edge softens and the amber-sugar warmth blooms — usually week 4. Store in amber glass, cool and dark, up to 12 months. Patch-test first; never apply undiluted absolutes."""

DROPS = [8, 10, 20, 12, 6, 10, 12, 12, 5, 5]  # must total 100


def main() -> None:
    assert sum(DROPS) == 100, f"concentrate drops must total 100, got {sum(DROPS)}"
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars, {sum(DROPS)} drops)")


if __name__ == "__main__":
    main()
