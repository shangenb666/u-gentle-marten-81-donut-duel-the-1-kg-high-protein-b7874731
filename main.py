"""Donut Duel entry: writes one complete donut recipe to entry.txt.

The recipe is a single fixed text for 1 kg of high-protein flour, with
baker's-percentage amounts, timed kneading, proofing and frying steps,
two toppings and three fail-proof tips. The program is deterministic:
it always writes exactly the same text, and it checks the gate itself
(UTF-8 text of 1 to 1000 characters) before finishing.
"""

import os
import stat

RECIPE = """Golden Cloud Donuts — 1 kg high-protein flour, about 30 rings.

DOUGH (baker's %): 1000 g high-protein flour (100%), 12 g instant yeast (1.2%), 120 g sugar (12%), 18 g salt (1.8%), 4 eggs, beaten (20%), 450 ml milk (45%), 100 g soft butter (10%).

1. Warm milk to 38°C; whisk in yeast and sugar. Wait 10 min till foamy.
2. Mix flour, sugar, salt; add milk and eggs. Rest 20 min.
3. Knead 10 min until smooth, add butter in pieces, knead 5 min more to a windowpane.
4. Cover; proof 75 min at 26–28°C until doubled.
5. Roll 1.5 cm thick, cut 8 cm rings; proof 35 min until puffy.
6. Fry at 175°C, 60–90 seconds a side, until golden. Drain on a rack.

TOPPINGS: (A) Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm. (B) Cinnamon sugar: 150 g sugar, 2 tsp cinnamon; butter and toss.

TIPS: 1. Oil below 170°C soaks in — hold 175°C, fry three at a time. 2. Poke the dough: a dent springing back slowly means ready. 3. Glaze warm, eat today, store airtight — never in the fridge."""

MIN_CHARS = 1
MAX_CHARS = 1000


def main() -> None:
    text = RECIPE.strip() + "\n"
    chars = len(text)
    assert MIN_CHARS <= chars <= MAX_CHARS, (
        f"recipe must be {MIN_CHARS}-{MAX_CHARS} characters, got {chars}"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # The grader collects the output as another user, so the file itself
    # must be world-readable. Only the file we created is chmodded, and
    # only the file -- never the output directory.
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except PermissionError:
        pass
    print(f"wrote {path} ({chars} characters)")


if __name__ == "__main__":
    main()
