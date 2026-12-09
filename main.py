#!/usr/bin/env python3
"""Madam Moiselle DIY perfume recipe entry.

Writes one short DIY recipe (1-280 chars) to /output/entry.txt.
An original 'inspired by' recreation from the public notes.
"""

import os

ENTRY = (
    "Madam Moiselle DIY: 2 drops each orange, mandarin, bergamot, "
    "orange blossom, Turkish rose, jasmine, ylang ylang, mimosa, "
    "patchouli, vanilla, vetiver, tonka, white musk, opoponax in "
    "10ml perfumer's alcohol. Shake; rest 3 wks dark; strain. "
    "Patch-test; never neat; avoid eyes/flame."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
