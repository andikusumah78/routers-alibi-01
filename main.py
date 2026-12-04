#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes one comedic line, spoken in the voice of a WiFi router
explaining why it dropped the connection at exactly the wrong moment,
to /output/entry.txt. Pure standard library, deterministic:
every run writes byte-identical output.
"""

import os

LINE = (
    "I didn't drop you — I caught the microwave flirting with the "
    "5GHz band and I needed a minute to rethink our relationship."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
