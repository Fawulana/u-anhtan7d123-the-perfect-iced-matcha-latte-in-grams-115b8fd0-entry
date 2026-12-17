#!/usr/bin/env python3
"""Write one short iced matcha latte recipe (in grams) to entry.txt.

Deterministic and offline: the recipe is a fixed string, written as UTF-8
to $MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable
is not set.
"""

import os

RECIPE = """Iced Matcha Latte
4g ceremonial matcha, 60g water at 75°C, 10g honey, 180g cold whole milk, 120g ice

1. Sift matcha in a bowl; whisk with 20g of the water to a smooth paste, then whisk in the rest and honey, quick W strokes for 20 seconds, until foamy.
2. Fill a 400ml glass with ice, add milk.
3. Pour matcha slowly over ice to layer green over milk; stir and drink.
Tip: Never boiling — above 80°C ceremonial matcha turns bitter; 75°C and 1:45 matcha:milk keep it vivid as ice melts.
"""


def main() -> None:
    assert 1 <= len(RECIPE) <= 500, "entry.txt must be 1-500 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
