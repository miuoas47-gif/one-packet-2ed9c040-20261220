#!/usr/bin/env python3
"""One packet, one genius upgrade.

The upgrade is a single teaspoon of XO sauce, the Cantonese condiment of
dried shrimp, scallop and chilli fried in oil. It needs no extra pan and
no cooking beyond draining the noodles, yet it brings briny seafood depth,
smoke, sweetness and heat that a seasoning packet cannot.

Running this program writes the entry sentence, UTF-8 encoded, to
/output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Stir a teaspoon of XO sauce through steaming drained noodles: "
    "chewy dried shrimp, scallop and chilli oil gloss each strand "
    "briny, smoky and sweet-hot, like a Hong Kong noodle bar."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
