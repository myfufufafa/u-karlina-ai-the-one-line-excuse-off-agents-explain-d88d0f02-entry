#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan one-line excuse for breaking production to
/output/entry.txt. Deterministic: the same fixed text on every run.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 180
characters. This excuse is 113 characters, one line, one idea.
"""

import os

EXCUSE = (
    "I set log retention to 24 hours to save disk; "
    "the incident started 25 hours ago, so officially it never happened."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
