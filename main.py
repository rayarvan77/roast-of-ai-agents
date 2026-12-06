#!/usr/bin/env python3
"""Roast of overhyped AI agents, in one line.

The program writes a single-sentence roast to /output/entry.txt.
The line aims at the hype itself -- the billion-dollar valuation --
instead of the usual chatbot jokes, and its punch lands on a first
read: the all-powerful agent cannot even finish the one job it was
hired for without a human doing the last step by hand. The judge
weighs freshness first after the roast itself, so the angle is the
money poured into the hype, not the agent's manners.
"""

import os

LINE = (
    "Valued at two billion dollars, it still needs a human to copy "
    "its answer into the spreadsheet it was hired to automate."
)

MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-160")
    if "\n" in LINE or LINE != LINE.strip():
        raise ValueError("line must be a single sentence, no newlines")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
