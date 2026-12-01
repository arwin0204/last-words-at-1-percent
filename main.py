#!/usr/bin/env python3
"""Last Words at 1 Percent — the phone's final line at 1% battery.

Writes exactly one line (1-200 chars, UTF-8) to /output/entry.txt.
Deterministic, no network, no randomness.
"""

import os

ENTRY = (
    "1% terakhirku kupakai untuk bocoran ini: dia masih stalking "
    "mantannya tiap malam, dan aku yang disuruh hapus history-nya. Dadah."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
