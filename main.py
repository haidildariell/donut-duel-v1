#!/usr/bin/env python3
"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt."""

import os

RECIPE = """Brown-Butter Vanilla Bean Doughnuts (makes 8)

Dough: 250g plain flour, 35g caster sugar, 4g instant yeast (1 tsp), 3g fine salt, 1 egg (50g), 90ml warm whole milk, 40g unsalted butter, softened.
Glaze: 60g unsalted butter, 120g icing sugar, 1 tsp vanilla bean paste, 2 tbsp milk, pinch of salt.

1. Mix flour, sugar, yeast and salt. Add egg and milk; knead 5 min until smooth.
2. Knead in the butter, 2 min, until elastic. Cover; rise 60 min until doubled.
3. Roll to 1cm thick. Cut 8 rings (8cm cutter, 3cm hole). Rest 30 min until puffy.
4. Fry in 5cm deep oil at 175C, 60-75 sec per side, until deep golden. Drain on paper.
5. Brown the glaze butter in a pan over medium heat, 2-3 min, until nutty and amber; cool 2 min.
6. Whisk in icing sugar, vanilla, milk and salt until smooth. Dip the tops while warm; set 10 min."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
