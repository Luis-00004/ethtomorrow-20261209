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
    # Validation: entry = direction + catalyst + invalidation, plain ASCII, <=240 chars.
    direction, _, rest = ENTRY.partition(": ")
    catalyst, sep, invalidation = rest.partition(", invalid if ")
    assert sep, "entry must carry an invalidation clause"
    parts = (direction, catalyst, "invalid if " + invalidation)
    for part in parts:
        assert part.strip(), "each entry part must be non-empty"
        assert part.isascii(), "entry must be plain ASCII"
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 chars"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Self-check: what landed on disk must be exactly the validated entry.
    assert out.read_text(encoding="utf-8") == ENTRY, "entry.txt must equal ENTRY exactly"


if __name__ == "__main__":
    main()
