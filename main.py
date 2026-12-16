#!/usr/bin/env python3
"""Write the Kitchen Candle entry text to /output/entry.txt.

The recipe below is an original inspired-by blend built only from the
public scent notes. All weights are in grams and the fragrance maths
is spelled out in the text itself so a first-time maker can check it
before melting anything.
"""

import os

ENTRY_TEXT = """My own inspired-by blend from the public notes for Bath & Body Works Mahogany Teakwood — not their proprietary formula, just my kitchen take.
One 200ml jar: 170g soy-coconut wax + 17g fragrance (10% load) = 187g pour. Split: 9g rich mahogany + black teakwood fragrance oil, 5g dark oak fragrance oil, 3g frosted lavender fragrance oil (9+5+3=17g). One 2g CD-12 cotton wick with tab.
1) Stick wick dead-center in a clean, warmed jar; hold straight with a clothespin.
2) Melt wax in a double boiler to ~75°C; never direct flame.
3) Off heat, cool to ~60°C, add all fragrance, stir slowly 2 minutes.
4) Pour slowly at ~55°C, tap out bubbles, rest undisturbed 24h. Trim wick to 5mm, lid on.
Cure 10 days before first burn — woods deepen, lavender softens.
Burn on a heatproof surface, max 4 hours, never unattended, away from drafts, curtains, kids and pets. Stop when 1cm wax remains."""


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
