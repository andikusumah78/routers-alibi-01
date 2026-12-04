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

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(LINE)} characters, must be 1-{MAX_CHARS}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Round-trip check: what was written is exactly the line, byte for byte.
    with open("/output/entry.txt", encoding="utf-8") as f:
        if f.read() != LINE + "\n":
            raise ValueError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
