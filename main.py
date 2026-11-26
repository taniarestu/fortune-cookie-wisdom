#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers.

A make.fun program/v1 entry: writes one original fortune-cookie line
for a software developer to /output/entry.txt.

Standard library only, no network access, fully deterministic: the
same line is written on every run.
"""

import os

ENTRY = "Every legacy system was once a Friday deploy that worked."


def main() -> None:
    """Write the entry text to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
