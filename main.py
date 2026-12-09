#!/usr/bin/env python3
"""Write one Friday 5 PM production hotfix commit message to /output/entry.txt.

Stdlib only, no network, deterministic: the line is a constant.
"""

import os

ENTRY = "hotfix: checkout is back; 5 PM deploy is not"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
