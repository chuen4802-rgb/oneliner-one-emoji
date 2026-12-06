#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji -- money with wings -- to /output/entry.txt,
with no words and no trailing newline. Friday the money flew away:
the Nasdaq slid 2.37%, Nvidia fell 7.8% and erased about $270 billion
after delaying its quarterly filing, Oracle dropped 9.5%, and the AI
sell-off deepened on OpenAI revenue worries and a weak jobs report.
Standard library only; the output is a fixed string, so two runs are
byte-identical.
"""

import os

ENTRY = "\U0001F4B8"
OUT = "/output/entry.txt"


def main():
    # One emoji only: no words, no spaces, no trailing newline. The
    # brief allows a single emoji in the entry, nothing else.
    out_dir = os.path.dirname(OUT)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
