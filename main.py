"""
Bitcoin Price Call: One Number, One Case
(u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

Writes one short forecast text to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable). The forecast text is
280 characters, inside the 1-280 character gate the program asserts
before writing. The target hour is 21:00 WIB (14:00 UTC) on 5 December 2026.

Reasoning (as of 4 Dec 2026, ~03:30 UTC, BTC ~$52,500):
- Bitcoin flushed ~13% on 3 Dec to an intraday low near $50,711 on panic
  selling triggered by NSA/Cloudflare cryptography warnings, the lowest
  since August 2024.
- The $50,000 psychological support held, daily RSI dropped under 20
  (deeply oversold), and spot ETF flows were still positive on 2 Dec
  (+$190.2M), so the forced-selling leg is exhausting rather than
  accelerating.
- From an oversold flush that holds $50,000, the normal path is a
  mean-reversion bounce toward the nearest resistance shelf, $53,000
  (first resistance) to $55,250 (next resistance). $54,120 sits inside
  that shelf, just above its midpoint, allowing a bounce that stalls
  below the top of the shelf instead of a full V-shaped recovery.
- Invalidation: a daily close under $50,000 breaks the support the
  whole call rests on.
"""

import os

FORECAST = (
    "Bitcoin trades $54,120 at 21:00 WIB, 5 Dec 2026. The 3 Dec panic "
    "flush to $50,711 left RSI under 20 with $50,000 support held, so "
    "forced selling exhausts and price mean-reverts toward the "
    "$53,000-$55,250 resistance shelf, stalling mid-shelf. A close "
    "under $50,000 breaks the call."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 280, f"forecast must be 1-280 chars, got {len(text)}"
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        path = OUTPUT_FILE
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(text)


if __name__ == "__main__":
    main()
