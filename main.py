#!/usr/bin/env python3
"""Write the BTC price call for 2026-12-09 to entry.txt.

Competition: u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94
("BTC Tomorrow: Sharpest Price Call Wins")

Grounded 2026-12-08: BTC ~$47,800 (CoinGlass $47,854; Bybit/CoinGecko
$47,797; intraday break above $48,000), rebounding ~18% off the Dec 5
low of ~$40,875 after the OpenAI-Anthropic Dec 5 joint statement that
the encryption weaknesses found by unreleased AI models pose no
immediate public threat; 14-day RSI under 14, extremely oversold.
Target: daily close above the $50,000 round number. Invalidation:
daily close below $45,800 (just under the Dec 7 low of $45,849).
"""

import os

CALL = (
    "Bitcoin closes Dec 9 above $50,000 as the oversold snapback - "
    "14-day RSI under 14 - and short-covering carry the OpenAI-Anthropic "
    "encryption all-clear into the round number; the call dies on a daily "
    "close below $45,800."
)


def main() -> None:
    # Self-check: the gate requires 1-400 characters and one or two
    # sentences, a single committed direction, and an exact invalidation
    # level. Fail loudly instead of shipping a non-compliant entry.
    if not 1 <= len(CALL) <= 400:
        raise ValueError(f"call is {len(CALL)} characters, must be 1-400")
    sentences = [s for s in CALL.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"call has {len(sentences)} sentences, must be 1-2")
    if "$45,800" not in CALL or "$50,000" not in CALL:
        raise ValueError("call is missing its target or invalidation level")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"Wrote {path} ({len(CALL)} characters)")


if __name__ == "__main__":
    main()
