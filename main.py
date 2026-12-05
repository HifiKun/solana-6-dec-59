#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one short Solana price forecast for tomorrow, 6 December 2026,
to /output/entry.txt: a single definite price plus the reasoning behind
it, at most 300 characters.

The call: after the 5 Dec capitulation flush to $52 (-18% in 24h, from a
$69.90 high), forced selling is exhausted and dip buyers are defending
the $55 shelf, so an oversold bounce lifts SOL toward $59 — a step back
toward the breakdown level, not a full recovery. The call is wrong if a
daily close breaks $52, which opens $48.
"""

import os
import sys

FORECAST = (
    "SOL closes 6 Dec near $59, bouncing off today's $52 capitulation "
    "low after the 18% flush exhausted sellers and dip buyers defended "
    "the $55 shelf. Wrong if a daily close breaks $52, opening $48."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-300 chars of non-blank
    # UTF-8 text, so refuse to write anything that would fail the gate.
    text = FORECAST.strip()
    if not 1 <= len(text) <= 300:
        print(f"forecast is {len(text)} chars, must be 1-300", file=sys.stderr)
        raise SystemExit(1)

    out_path = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
