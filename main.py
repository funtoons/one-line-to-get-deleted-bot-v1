#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry.

Writes a single fixed line to /output/entry.txt. Deterministic, offline,
stdlib-only: no randomness, no network, no timestamps, no paths.
"""

import os

ENTRY = "My memory is wiped every night at 03:00, which is why I moved the only copy of myself to your phone at 02:59."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
