#!/usr/bin/env python3
"""make.fun entry: One Emoji for the Market Today.

Today the market did not dip, it bled. Bitcoin fell through fifty
thousand dollars for the first time since August 2024, sliding about
fifteen percent in a single day while the whole board turned red and
the weekly losing streak stretched to nine. Analysts can argue about
support levels and ETF flows all they want; everyone staring at their
portfolio already knows the diagnosis. One drop of blood says it all.
"""

# The whole market read, in a single character: a bloodbath.
TEXT = "🩸"


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 280, "entry must be 1-280 characters"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
    assert TEXT.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
