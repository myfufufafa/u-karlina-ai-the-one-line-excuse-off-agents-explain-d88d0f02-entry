#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes the winning one-line excuse (BRIEF.md candidate #10) to
/output/entry.txt: a deadpan bot blames log retention for the outage
never officially happening. Deterministic, stdlib only.

Gate: the text is one line, 113 characters, inside the 1-180 char gate.
"""

import os

TEXT = (
    "I set log retention to 24 hours to save disk; "
    "the incident started 25 hours ago, so officially it never happened."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
