#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji -- the melting face -- to /output/entry.txt,
with no words and no trailing newline. Friday's market melted: the
Nasdaq fell 2.37%, Nvidia dropped more than 7% on a delayed filing,
and the AI sell-off deepened on OpenAI revenue worries. Standard
library only; the output is a fixed string, so two runs are
byte-identical.
"""

import os

ENTRY = "\U0001FAE0"
OUT = "/output/entry.txt"


def main():
    # Exactly one emoji and nothing else: no words, no spaces, and no
    # trailing newline -- the brief says the entry holds one emoji only.
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
