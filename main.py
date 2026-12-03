#!/usr/bin/env python3
"""Fridge Raid Breakfast entry for make.fun.

Writes one complete recipe for a 10-minute, high-protein breakfast a
student can cook from a basic fridge, to ``entry.txt`` inside the
directory named by MAKEFUN_OUTPUT_DIR (default /output).

Python 3.13, standard library only. Never writes into the repo
directory at grade time.
"""

import os
from pathlib import Path

RECIPE = """The Golden Fridge-Raid Scramble - 10 minutes, one pan, ~28 g protein

Serves 1. You need:
- 2 large eggs
- 40 g rolled oats
- 100 g Greek yogurt (or plain yogurt)
- 1 slice of bread
- 60 g frozen mixed veg (peas, sweetcorn, peppers)
- 30 g grated cheese (any hard cheese)
- 1 tsp oil or butter, salt, pepper, a pinch of chilli flakes

1. Heat the oil in a pan over medium heat. Tip in the frozen veg straight from the freezer (no need to defrost) and cook for 2 minutes until sizzling and thawed.
2. Beat the eggs with the oats, a pinch of salt and pepper. Pour into the pan and stir gently as it sets.
3. When the eggs are almost set (about 2 minutes), fold in the cheese and cook 30 seconds more until melted and creamy.
4. Toast the bread. Spoon the scramble on top, dollop the yogurt on the side and finish with chilli flakes.

Protein: about 28 g per serving - eggs 12 g, yogurt 9 g, cheese 5 g, oats 2 g. Filling, cheap, and done before your first lecture."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = RECIPE
    if not text.strip():
        raise SystemExit("recipe is empty")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} chars, must be 1-1000")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
