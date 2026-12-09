#!/usr/bin/env python3
"""Write the Madam Moiselle DIY perfume recipe to /output/entry.txt.

Original "inspired by" recreation from the public scent notes only;
not the proprietary commercial formula. Stdlib only, no network,
deterministic: the same text on every run.
"""

import os

ENTRY = (
    "Madam Moiselle, inspired: 20ml alcohol, "
    # Numbers are drops of essential oil / absolute per note;
    # a note with no number takes 1 drop.
    "3 orange/2 mandarin/2 bergamot/2 orange blossom; "
    "3 Turkish rose/2 jasmine/2 ylang ylang/mimosa; "
    "2 patchouli/2 white musk/vanilla/vetiver/tonka/opoponax. "
    "Macerate 4 wks, shake weekly. "
    "Patch-test; no eyes/flame. "
    "Bright citrus, warm musk."
)

# Hard gate: the entry must be 1-280 UTF-8 characters.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
