"""Christmas Day Bitcoin call entry.

Writes one short English BTC outlook to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output). The text
weighs the December leverage flush against record ETF outflows and
a tightening Fed, then commits to a Christmas Day price, a range,
and a stated confidence.

Assumptions and invalidation: the call rests on no fresh ETF
capitulation and no hawkish surprise beyond the priced 25bp hike;
a break below the $41,300 weekend low voids the call.
"""

import os

ENTRY = (
    "On Dec 7 BTC traded near $47,800, up 8.6% after a weekend low near "
    "$41,300, yet down over 21% on the week. The bounce follows a leverage "
    "flush: open interest on four major exchanges fell $3.65B on Dec 4-5 to "
    "$14.49B, lowest since Dec 2024, so forced selling looks spent. Against "
    "that, US spot ETFs lost $1.80B from Nov 30 to Dec 4, their second-worst "
    "week ever (IBIT $1.54B); until flows turn, rallies meet institutional "
    "supply. Macro is tight: October PCE inflation was 3.8%, the Fed is "
    "expected to hike 25bp on Dec 9 to 4.00-4.25%, and Nov CPI lands Dec 10. "
    "I assume no ETF capitulation and no hawkish surprise beyond the priced "
    "hike; either, or a break below $41,300, voids this call. Christmas Day "
    "call: BTC $51,500, range $45,000-$57,000, 55% confidence the close "
    "lands inside it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
