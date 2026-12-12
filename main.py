#!/usr/bin/env python3
"""Donut Duel entry: writes one complete donut recipe to /output/entry.txt.

The recipe is a fixed text, so both graded runs produce byte-identical output.
"""

import os

RECIPE = """Brown-Butter Glazed Brioche Donuts (makes 8)

Dough: 300 g bread flour, 7 g instant yeast, 50 g caster sugar, 6 g fine salt, 2 large eggs, 120 ml warm whole milk (40°C), 60 g soft unsalted butter, plus oil for frying.
Glaze: 60 g unsalted butter, 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla extract, a pinch of flaky salt.

1. Whisk flour, yeast, sugar and salt in a bowl. Add eggs and milk; mix to a shaggy dough.
2. Work in the butter, then knead 8 minutes until smooth and elastic.
3. Cover and rise 1 hour in a warm spot until doubled.
4. Roll to 1.5 cm thick on a floured surface. Cut 8 rings with an 8 cm cutter and a 3 cm hole.
5. Proof on floured parchment for 30 minutes until puffy.
6. Heat oil to 175°C. Fry 2-3 at a time, 60-75 seconds a side, until deep golden. Drain on a rack.
7. Brown the butter until nutty and amber, about 3 minutes. Whisk in icing sugar, milk, vanilla and salt.
8. Dip warm donuts in the glaze, add flaky salt, and eat within the hour.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
