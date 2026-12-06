#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out - make.fun entry.

Writes a single line of plain text (137 characters, no trailing
newline) to /output/entry.txt.

The line was written from market data checked on 6 December 2026:
gold near $3,795/oz, about 28% below its January 2026 record, while
central banks bought a net 321 tonnes in Q3 2026 (World Gold Council)
and gold ETFs added 211 tonnes to record holdings; the 10-year TIPS
real yield sat near 2.86% after the Fed's September hike. Bitcoin,
meanwhile, traded near $43,000, down about 50% in a year after record
November ETF outflows and a $3.9 billion liquidation cascade.
"""

import os

ENTRY = (
    "Gold, a year out: central banks bought 321t Q3, 28% off peak "
    "\u2014 a price-blind bid. Risk: real yields 2.86%; "
    "one more hike breaks the floor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
