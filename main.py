"""Donut Duel: Recipes Go Head to Head — make.fun bounty entry.

Writes a complete glazed-donut recipe (max 1000 chars) to
/output/entry.txt: exact amounts, timed method with temperatures,
and a glaze a beginner can actually make tonight.
"""

import os

RECIPE = """Fluffy Glazed Donuts (makes 12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g salt, 240ml warm milk (40C), 2 eggs, 60g soft butter, 1 tsp vanilla.
1. Whisk flour, sugar, yeast and salt. Add milk, eggs, vanilla; knead 5 min. Work in butter; knead 8 min more until smooth, elastic and pulling from the bowl.
2. Cover; rise 1 hour, until doubled. Poke test: a finger dent springs back halfway.
3. Roll 1.5cm thick on a floured counter. Cut 8cm rings, 3cm holes (glass + bottle cap work). Rest on a floured tray 30 min until puffy; skip this and they fry up dense.
4. Heat 5cm neutral oil to 175C (a dough scrap sizzles and browns in 60 sec). Fry 3-4 at a time, 60-75 sec per side, deep golden. Drain on a rack 2 min. Hotter oil burns outside, raw inside; cooler makes them greasy.
Glaze: whisk 200g icing sugar, 4 tbsp milk, 1 tsp vanilla, pinch of salt until pourable. Dip warm donuts, let drip, set 10 min. Best within 4 hours; revive leftovers 8 sec in the microwave."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(RECIPE)


if __name__ == "__main__":
    main()
