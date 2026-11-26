#!/usr/bin/env python3
"""The Painfully Honest Out-of-Office — make.fun entry.

Writes one brutally honest but still polite out-of-office auto-reply
(a single sentence, at most 200 characters) to /output/entry.txt
and prints it.
"""

import os

ENTRY = (
    "This auto-reply says I have limited access to email; the truth is "
    "unlimited access and limited willingness, which this week off is "
    "repairing \u2014 thank you, and I will reply properly on Monday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
