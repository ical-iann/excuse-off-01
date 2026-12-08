#!/usr/bin/env python3
"""The One-Line Excuse-Off entry.

Writes a single deadpan excuse about breaking production to
/output/entry.txt. The line names a real production component (the cache),
blames a Friday-style 4:59 deploy, and stays within the 1-180 character,
one-line gate. The output is deterministic: every run writes the exact
same bytes, with no trailing newline.
"""

import os

LINE = "Production is down because the cache remembered everything except how to forget — so I deployed at 4:59 to give it something new to remember."


def main() -> None:
    """Create /output if needed and write the excuse line to entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
