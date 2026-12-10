#!/usr/bin/env python3
"""Write the donut recipe for "Donut Duel: Recipes Go Head to Head" to
/output/entry.txt.

The recipe is "Classic Glazed Yeast Donuts": exact ingredient amounts in
grams and cups, a step-by-step method with times and temperatures, and a
vanilla glaze, written so a beginner can cook from it. 984 characters,
inside the competition gate of 1-1000 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Classic Glazed Yeast Donuts — makes 12.

DOUGH: 500 g (4 cups) all-purpose flour, 240 ml (1 cup) warm milk (40°C / 105°F), 7 g (2¼ tsp) instant yeast, 50 g (¼ cup) sugar, 6 g (1 tsp) fine salt, 2 large eggs, 60 g (4 tbsp) softened unsalted butter.

GLAZE: 120 g (1 cup) powdered sugar, 3 tbsp milk, ½ tsp vanilla extract, 1 pinch salt.

1. Stir the yeast and 1 tsp of the sugar into the warm milk. Rest 5 minutes until foamy.
2. Mix flour, sugar and salt. Add the milk mixture and eggs; knead 8 minutes until smooth and elastic. Knead in the butter, 2 more minutes.
3. Cover and rise 60 minutes in a warm spot until doubled in size.
4. Roll the dough 1.2 cm (½ inch) thick. Cut 12 rings with an 8 cm cutter and a 3 cm hole. Rest on a floured tray 30 minutes until puffy.
5. Heat oil to 175°C (350°F). Fry 2–3 at a time, 60–90 seconds per side, until deep golden. Drain on paper towels.
6. Whisk the glaze until smooth. Dip each warm donut, let it set 10 minutes, and eat the same day."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
