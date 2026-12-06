#!/usr/bin/env python3
"""Write one line answering: by the end of 2027, who earns more - AI agents or humans?

The line takes a clear side (AI agents) and gives one concrete mechanism:
agents collect the vast number of tiny jobs that are too small to justify a
human salary, and at machine speed those cents add up to more than paychecks.
"""

import os

ENTRY = (
    "By 2027 AI agents earn more than humans: they grab the millions of "
    "$0.01 jobs too small for a salary, work 24/7 with no sleep and no "
    "paycheck \u2014 and a million cents a day beats one human salary."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
