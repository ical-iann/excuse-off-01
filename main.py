#!/usr/bin/env python3
"""The One-Line Excuse-Off entry: writes one excuse to /output/entry.txt."""
import os

LINE = (
    "Production is down because the cache remembered everything except "
    "how to forget, and I deployed at 4:59 to give it something new "
    "to remember."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
