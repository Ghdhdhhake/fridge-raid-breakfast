#!/usr/bin/env python3
"""Entry for make.fun's "Fridge Raid Breakfast: The $5 Student
Recipe Contest".

The contest asks for one complete recipe for a 10-minute,
high-protein breakfast a student can cook from a basic fridge: a
catchy name, an ingredient list with amounts, numbered steps in
order and a rough protein figure per serving, inside 1000
characters. A judge model compares the recipes two at a time on how
tasty the result sounds, how practical it is for a student with one
pan and a hob, and how clearly the recipe is written.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (1-1000 characters)
before anything is written, so a bad edit fails loudly here instead
of at judging time.
"""

import os

# The recipe: a power scramble on toast with oats on the side —
# one pan, ten minutes, about 32g of protein, and the only washing
# up is the pan. 517 characters.
ENTRY = (
    "THE FRIDGE-RAID POWER SCRAMBLE (10 min, ~32g protein)\n"
    "Ingredients: 2 eggs; 1/2 cup rolled oats; 1/2 cup Greek yogurt; "
    "1 slice bread; a handful of frozen mixed veg; a sprinkle of "
    "grated cheese; salt, pepper, hot sauce.\n"
    "1. Microwave the oats with 1/2 cup water for 2 minutes, then "
    "stir in the yogurt.\n"
    "2. Scramble the eggs in a hot oiled pan, 2 minutes, tossing in "
    "the frozen veg halfway.\n"
    "3. Toast the bread; pile the eggs on top, cheese melting over "
    "them.\n"
    "4. Eat the oats on the side with hot sauce. Wash one pan, done."
)


def main() -> None:
    # Gate: the contest counts characters exactly.
    assert 0 < len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
