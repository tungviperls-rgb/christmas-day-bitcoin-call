#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — best-reasoned BTC forecast.

Writes a short Bitcoin analysis ending with a concrete Christmas Day 2026
price call to $MAKEFUN_OUTPUT_DIR/entry.txt and prints it to stdout.
"""

import os

ENTRY = """Bitcoin trades near $48,000 on Dec 7, down 61% from its $126,080 peak in Oct 2025. Last week it fell from $52,000 on Dec 4 to $40,800 on Dec 6, its lowest since Jan 2024, then bounced 10% on $498M of liquidations, 60% shorts. The bounce is a short squeeze, not a reversal: US spot ETFs lost $1.8B in the week to Dec 4, the second-largest weekly outflow ever, after a record $6.2B November exit, and a Fed hike is priced in this week. Thin holiday liquidity and year-end tax-loss selling keep pressure on; the AI/quantum encryption fears behind the selloff are unresolved, but the $40,800 washout likely marks the low. Call: $44,500 on Christmas Day. Range: $41,000-$48,000. Confidence: 55%. Wrong if ETF flows turn net positive for three straight sessions or BTC reclaims $52,000."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
