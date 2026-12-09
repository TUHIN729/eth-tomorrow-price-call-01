#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp ETH price call for tomorrow (Thu 10 Dec 2026) to
/output/entry.txt: one committed direction, one specific checkable
catalyst, and one exact invalidation price. Self-contained: no network
calls, no reads outside the repository, no secrets.
"""

import os

ENTRY = (
    "ETH bounces higher tomorrow: a soft November CPI print at 8:30 AM ET "
    "fuels fresh rate-cut bets and lifts risk assets off oversold RSI near 28. "
    "Wrong if ETH trades below $1,400.00."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry length {len(text)} outside 1-240 chars")
    path = os.path.join(out_dir, "entry.txt")
    # Write the entry text exactly, no trailing newline, so the file's
    # character count is the entry's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("round-trip check failed: file differs from entry")
    print(f"Wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
