#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short BTC/USD forecast for the close of 6 December 2026
(the day after entries close) to /output/entry.txt.
Stdlib only, no network, no reads outside this file.
"""

import os
import sys

FORECAST = (
    "BTC $54,600 at the 6 Dec 2026 close. "
    "The 3 Dec quantum flush to $50,730 (-15% from $59,640) "
    "cleared $2.6B of leverage and left RSI at 19; "
    "flush lows bounce and retest broken support, reclaiming "
    "the $52,860 realised price on the way to $54,600. "
    "A close below $50,730 voids it."
)

MIN_CHARS = 1
MAX_CHARS = 280

# Anchor levels behind the call (4 Dec 2026, ~07:20 UTC):
#   flush low $50,730 (3 Dec, -15% from $59,640 on the US quantum warning)
#   realised price $52,860 — first reclaim level on the way back up
#   broken support $53,000-$54,000 — resistance on the retest
#   target $54,600 — just above that zone, a grinding bounce, not a V
# Target day: close of 6 Dec 2026, the day after entries close (5 Dec 21:20 WIB).
TARGET_DAY = "6 Dec 2026"


def main() -> int:
    text = FORECAST
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        sys.stderr.write(
            "forecast length %d outside gate %d-%d\n"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
        return 1
    if not text.strip():
        sys.stderr.write("forecast is only whitespace\n")
        return 1
    if TARGET_DAY not in text:
        sys.stderr.write("forecast does not name the target day\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
