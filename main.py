#!/usr/bin/env python3
"""Donut Duel entry: 1 kg high-protein donut recipe.

Writes the recipe to /output/entry.txt. Deterministic, no network,
no external files. The recipe must be 1-1000 UTF-8 characters.
"""

import os

HEADER = """1 KG HIGH-PROTEIN DONUT — SOFT, FLUFFY, GOLDEN
Makes 20 donuts."""

INGREDIENTS = """INGREDIENTS
1 kg high-protein flour; 10 g instant yeast; 100 g sugar; 18 g salt; 2 eggs (100 g); 300 ml warm milk; 150 ml warm water; 70 g soft butter."""

METHOD = """METHOD
1. Mix flour, yeast, sugar. Add milk, water, eggs. Knead 8 min.
2. Add butter and salt, knead 7 min until smooth and elastic.
3. Cover, proof 60-90 min at room temperature until doubled.
4. Divide into 20 pieces, shape into rings, rest 30 min.
5. Fry at 175°C, 2-3 min per side, until deep golden. Drain on a rack."""

TOPPINGS = """TOPPINGS
A) Chocolate glaze: melt 150 g dark chocolate with 30 ml cream, dip, sprinkle.
B) Sugar glaze: whisk 150 g icing sugar with 40 ml milk and vanilla, dip, set 10 min."""

TIPS = """TIPS
1. Keep oil at 175°C — too cool makes donuts greasy, too hot burns the outside.
2. Do not over-proof: dough should spring back slowly when poked, or it will collapse in the oil.
3. Rest dough 10 min after kneading so strong flour relaxes; donuts stay soft, not chewy."""

SECTIONS = [HEADER, INGREDIENTS, METHOD, TOPPINGS, TIPS]


def assemble_recipe():
    """Join the recipe sections with a blank line between them."""
    return "\n\n".join(SECTIONS)


RECIPE = assemble_recipe()

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Gate: recipe must be 1-1000 UTF-8 characters."""
    n_chars = len(text)
    n_bytes = len(text.encode("utf-8"))
    if not 1 <= n_chars <= 1000:
        raise ValueError("recipe must be 1-1000 characters, got %d" % n_chars)
    return n_chars, n_bytes


def main():
    n_chars, n_bytes = validate(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("wrote %s (%d chars, %d bytes)" % (OUTPUT_PATH, n_chars, n_bytes))


if __name__ == "__main__":
    main()
