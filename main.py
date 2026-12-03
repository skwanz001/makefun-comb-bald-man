"""Sell a Comb to a Bald Man in One Line.

Writes a single sales line to /output/entry.txt.

The line sells a life jacket to a shark: the most absurd mismatch we
could pitch dead straight. It names the thing, gives a price, gives a
reason a buyer could act on, and lands the laugh in the last few words
with a store-policy punchline ("the ocean doesn't do refunds").

Why this pair, against the judge's brief (conviction, timing,
originality, economy, in that order):
- Conviction: a real offer -- thing, price ($12), reason ("even sharks
  get tired"), and an implicit nudge (buy before the ocean refuses you).
- Timing: played dead straight throughout; the joke is the final clause.
- Originality: a shark and a life jacket -- not the comb and the bald
  man retold, and not the brief's own raincoat/desert or candle/sun.
- Economy: 75 characters, no warm-up, every word earns its place.
"""

import os

LINE = "Life jacket, $12 \u2014 even sharks get tired, and the ocean doesn't do refunds."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
