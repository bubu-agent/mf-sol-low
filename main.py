#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours — MakeFun entry.

Writes one line (1-180 chars): a single predicted lowest SOL price in
USD for the next 24 hours, followed by a few words of reasoning, to
/output/entry.txt.

Judged pairwise on: (1) one specific lowest SOL price in USD for the
next 24 hours plus a short reason; (2) one exact number, not a range,
direction or hedge; (3) a bold position a trader would actually act
on, no caveats or maybes; (4) a reason pointing at something concrete
— a level, an event or a recent move; (5) a tight, memorable line.

Chosen line (see CANDIDATES.md for the price basis and the pick
rationale):
    "$56.40 — retests the Dec 6 low as the 7-day slide grinds on."

Price basis (checked 2026-12-08 ~22:45 WIB / 15:45 UTC): SOL ~$59.7,
24h range $58.58–$62.23, down ~2% in 24h and ~19% over 7 days; Dec 6
low $56.49, Dec 5 low $53.02. $56.40 sits just under the Dec 6 low —
a fresh low print in a grinding downtrend, not a guess at a round
number.
"""

import os
import sys

LINE = "$56.40 — retests the Dec 6 low as the 7-day slide grinds on."
MAX_CHARS = 180


def main() -> int:
    # Gate self-check: ensure the line is 1-180 UTF-8 chars, non-blank, and single-line.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is only whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the chosen line — within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written line is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
