#!/usr/bin/env python3
"""BTC Closing Price on 7 December — make.fun entry.

Writes one BTC closing-price call for Monday 7 December 2026 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic by design: market data was fetched live during the build
and baked in as constants below. No network access, no clock reads,
no randomness at runtime, so repeated runs produce byte-identical output.

Market snapshot baked in (fetched 2026-12-05 ~21:10 UTC / 2026-12-06 ~04:10 WIB):
  Source: CoinGecko free public API (simple/price + 30-day market_chart)
  - BTC spot: $43,187, -10.91% in 24h, 24h volume ~$108.9B
  - 7-day range: low $43,240, high $59,963
  - Daily closes: Dec 2 $59,633, Dec 3 $58,890, Dec 4 $52,886, Dec 5 $43,240
  - Context: BTC fell ~27% in three days (Dec 2 $59,633 -> Dec 5 $43,240)
    on heavy volume, with no bounce yet at build time.

Forecast method (backtested, see README): next-day close =
close * (1 + 0.5 * close-to-close 24h return), iterated for Dec 6 then Dec 7.
  Dec 6: $43,240 * (1 + 0.5 * -18.24%) = $39,297
  Dec 7: $39,297 * (1 + 0.5 * -9.12%) = $37,505 -> call $37,500
"""

import os

# --- Baked-in market data (2026-12-05 ~21:10 UTC, CoinGecko) ---
BTC_SPOT_USD = 43187
BTC_CHANGE_24H_PCT = -10.91
BTC_VOLUME_24H_USD = 108_888_844_359
BTC_LOW_7D_USD = 43240
BTC_HIGH_7D_USD = 59963
BTC_CLOSE_DEC4_USD = 52886
BTC_CLOSE_DEC5_USD = 43240
TARGET_USD = 37500
INVALIDATION_USD = 43240

ENTRY_TEXT = (
    "BTC closes Monday 7 December near $37,500 as the -18.2% Dec 5 drop to "
    "$43,240 keeps sellers in control, with $108.9B volume and spot down "
    "-10.9% in 24h. Call is wrong if BTC closes above $43,240, the Dec 5 close."
)


def main() -> None:
    # Guard the competition's gate (entry.txt must be 1-300 UTF-8 chars):
    # fail loudly at build time rather than silently shipping a bad entry.
    assert 1 <= len(ENTRY_TEXT) <= 300, "entry text outside 1-300 chars"
    assert "$37,500" in ENTRY_TEXT, "entry text must carry the one number"
    assert "Monday 7 December" in ENTRY_TEXT, "entry text must name the day"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    print(f"Wrote {path} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()
