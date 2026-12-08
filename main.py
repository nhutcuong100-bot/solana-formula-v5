#!/usr/bin/env python3
"""The Daily Solana Research Formula — evidence-ledger workflow.

Writes a single entry text (1-600 chars) to /output/entry.txt.
No network access at run time: the text is the formula itself.
"""

import os

ENTRY = (
    "06:00 UTC pulls SOL price, volume, funding, DEX flows from CoinGecko, "
    "Birdeye, Helius into a SQLite evidence ledger: source, time, value, "
    "confidence. Alert fires only when two independent sources confirm the "
    "same direction in 60 min; missing source = no-data, never "
    "confirmation. Trigger: SOL \u00b13%/1h, or funding flips with volume 2x "
    "7-day median. Dedup by evidence key, max 3/day; urgent via Telegram, "
    "rest by email. Retry twice with backoff; 30/min; $2/day cap. "
    "23:00 UTC nightly: score yesterday's alerts by hit rate, shift "
    "thresholds \u00b110% tomorrow. Failures page loudly, never silently."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
