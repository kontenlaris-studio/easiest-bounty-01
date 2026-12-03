"""The Easiest Bounty in the World.

The entry is exactly one word: Apricity.

Apricity is the warmth of the sun on a cold winter's day — a feeling
everyone knows and almost no one can name. It wins on three of the
brief's four adjectives at once: it is beautiful (a sensory, specific
warmth), strange (a rare word most readers have never met), and powerful
(naming a feeling everyone has felt but could not say). It is plain
English with no diacritics, and it sits one rung below the modal picks
on every "most beautiful words" list: the field will be flooded with
Petrichor and Serendipity, and identical words tie and cannot climb,
while Apricity carries the same judge's prior without carrying the
field's duplicates. The runner-up was Eunoia — beautiful thinking, and
the shortest English word containing all five vowels — but its meaning
is abstract where Apricity is felt on the skin.
"""

import os

ENTRY = "Apricity"


def main():
    if len(ENTRY.split()) != 1:
        raise ValueError("entry must be exactly one word")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
