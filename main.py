#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins - entry writer.

Writes a single price call (1-2 sentences, <=240 chars) to /output/entry.txt.
Python stdlib only, deterministic - no network, no randomness, no time input.
"""

from pathlib import Path

ENTRY = (
    "Long ETH into tomorrow: a soft November core CPI print of 0.2% or below "
    "sparks a relief rally to $1,500, invalid if ETH closes the day below $1,400."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
