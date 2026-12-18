"""Midnight pantry rescue card: soy-butter garlic noodles with a crispy egg."""

import os
from pathlib import Path

LINES = [
    "Soy-Butter Garlic Noodles, Crispy Egg",
    "10 minutes, one bowl, pure cupboard rescue: glossy, garlicky, warm.",
    "For 1: 90g spaghetti or 1 instant-noodle block; 1 egg; 25g butter",
    "(or 2 tbsp oil); 3 garlic cloves, sliced thin; 1 tbsp soy sauce;",
    "1 tsp sugar; 1/2 tsp chili flakes; 1 tsp vinegar; black pepper.",
    "1. Boil noodles in 1L water, stopping 1 min early. Reserve 120ml",
    "   of the cooking water; drain.",
    "2. Meanwhile, medium-low: melt butter, add garlic and chili, cook",
    "   90 seconds to pale gold — warm, not hot, so garlic turns sweet.",
    "3. Off heat, stir soy, sugar, vinegar and 80ml noodle water into",
    "   the pan. Noodles back in; toss 60 sec on low till glossy-coated.",
    "4. Shove noodles aside, crack in the egg, fry 2 min for lacy crisp",
    "   edges and a runny yolk. Egg on top, plenty of pepper.",
    "Pro tip: fry the egg in the pan's leftover soy-butter film — the",
    "edges lace and crisp, and the runny yolk becomes a second sauce.",
]


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text("\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
