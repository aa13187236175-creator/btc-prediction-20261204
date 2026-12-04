#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow entry.

Writes one short BTC/USD forecast for the close of 6 December 2026
(the day after entries close), with the reasoning behind the number,
to /output/entry.txt.
"""

import os

TEXT = (
    "BTC closes Dec 6 at $53,900. The Dec 3 crash to $50,730 flushed "
    "leverage and RSI hit 19, so a bounce is due \u2014 but $54,759 caps it "
    "and weekend flows fade fast. Expect a slow grind toward $53,000, not "
    "a V-shape recovery. Wrong if $55,000 breaks with volume: then "
    "$57,000 is next."
)

# The gate allows 1 to 280 characters; fail loudly instead of writing
# an entry the scorer would refuse.
MAX_CHARS = 280


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
