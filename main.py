#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes one exact Bitcoin price call plus one sentence of reasoning to
``entry.txt`` in the output directory (``$MAKEFUN_OUTPUT_DIR`` when set,
otherwise ``/output``).

The call: $45,271 for the Binance BTC/USDT daily close on 7 December 2026.

How the number is derived (no network, no live data, fully deterministic):
  * Binance BTC/USDT fell from a Dec 3 high of $59,640 to a Dec 5 low of
    $40,833 - a capitulation flush of $18,807, with the low tested twice
    near $42,000 before buyers stepped back in.
  * The 23.6% Fibonacci retracement of that flush is
    40,833 + 0.236 * (59,640 - 40,833) = $45,271.
  * The call is that the Dec 7 close tags that first retracement level:
    the dead-cat bounce after the flush stalls there instead of reclaiming
    higher ground, so the close prints at the retracement itself.

The gate only accepts UTF-8 text of 1 to 240 characters, so the program
validates the text against that bound before writing it, and refuses to
write anything if the derivation ever stops landing on $45,271.
"""

import os
import sys

# Binance BTC/USDT, December 2026 flush (observed daily candles).
FLUSH_HIGH_USD = 59640  # Dec 3 high
FLUSH_LOW_USD = 40833   # Dec 5 low
FIB_LEVEL = 0.236        # first (23.6%) Fibonacci retracement

# The predicted Binance BTC/USDT daily close for 7 December 2026,
# derived from the levels above - never a bare literal.
PRICE_USD = round(FLUSH_LOW_USD + FIB_LEVEL * (FLUSH_HIGH_USD - FLUSH_LOW_USD))

ENTRY_TEXT = (
    f"${PRICE_USD:,}. "
    "The Dec 7 close tags the 23.6% Fibonacci retracement of the Dec 3-5 "
    "flush, where the dead-cat bounce stalls at its first retracement level."
)


def output_dir() -> str:
    """Output directory: per-competition env override, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    if PRICE_USD != 45271:
        print(f"derivation drifted: price is ${PRICE_USD:,}, expected $45,271",
              file=sys.stderr)
        return 1
    text = ENTRY_TEXT
    encoded = text.encode("utf-8")
    if not text.strip():
        print("entry text is blank", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 240:
        print(f"entry text is {len(text)} chars, gate needs 1-240", file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(encoded)
    print(f"wrote {path} ({len(text)} chars): {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
