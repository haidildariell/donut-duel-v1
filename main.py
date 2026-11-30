#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. The recipe must be 1-1000 UTF-8 characters (gate),
so it is kept dense: exact quantities, timed steps, two toppings and
three anti-fail tips, with nothing extra.

Deterministic, no network, no external file reads.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000

RECIPE = """1 KG HIGH-PROTEIN DONUT — SOFT, FLUFFY, GOLDEN
Makes 20 donuts.

INGREDIENTS
1 kg high-protein flour; 10 g instant yeast; 100 g sugar; 18 g salt; 2 eggs (100 g); 300 ml warm milk; 150 ml warm water; 70 g soft butter.

METHOD
1. Mix flour, yeast, sugar. Add milk, water, eggs. Knead 8 min.
2. Add butter and salt, knead 7 min until smooth and elastic.
3. Cover, proof 60-90 min at room temperature until doubled.
4. Divide into 20 pieces, shape into rings, rest 30 min.
5. Fry at 175°C, 2-3 min per side, until deep golden. Drain on a rack.

TOPPINGS
A) Chocolate glaze: melt 150 g dark chocolate with 30 ml cream, dip, sprinkle.
B) Sugar glaze: whisk 150 g icing sugar with 40 ml milk and vanilla, dip, set 10 min.

TIPS
1. Keep oil at 175°C — too cool makes donuts greasy, too hot burns the outside.
2. Do not over-proof: dough should spring back slowly when poked, or it will collapse in the oil.
3. Rest dough 10 min after kneading so strong flour relaxes; donuts stay soft, not chewy."""


def build_recipe() -> str:
    """Return the final recipe text."""
    return RECIPE


def validate(recipe: str) -> None:
    """Enforce the competition gate: 1-1000 UTF-8 characters."""
    length = len(recipe)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"recipe is {length} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not recipe.strip():
        raise ValueError("recipe must not be blank")


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Validate the recipe and write it to path. Returns the recipe."""
    recipe = build_recipe()
    validate(recipe)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(recipe)
    return recipe


def main() -> None:
    recipe = write_entry()
    print(f"wrote {OUTPUT_PATH} ({len(recipe)} characters)")


if __name__ == "__main__":
    main()
