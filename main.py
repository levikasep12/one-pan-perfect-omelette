#!/usr/bin/env python3
"""Entry program for One Pan, One Perfect Omelette.

A complete omelette recipe as plain text: exact amounts,
timed steps with heat levels, two variations, and three tips
for a fluffy, golden, never-rubbery result. The script checks
every required section is present, then writes entry.txt to
the output directory, identically on every run.
"""

import os
from pathlib import Path

RECIPE = """The Golden Fold: One Perfect Omelette (serves 1, 8 minutes)

Ingredients:
- 3 eggs, at room temperature
- 1 tbsp milk
- 1 tsp butter, plus a knob for the pan
- 30 g grated Gruyere or mature cheddar
- 2 tbsp finely chopped chives
- 1/4 tsp fine salt, a pinch of black pepper

Method:
1. Whisk eggs, milk, salt, and pepper for 30 seconds until the yolks and whites are one pale gold, with no streaks.
2. Melt the butter in a 20 cm non-stick pan on medium-low heat until it foams but does not brown, about 1 minute.
3. Pour in the eggs. For 45 seconds, stir slowly with a spatula in small circles while shaking the pan, so soft curds form.
4. Stop stirring. Let the base set for 30 seconds until the top is glossy and just wet, then scatter the cheese and half the chives.
5. Fold the omelette in thirds with the spatula, slide it onto a warm plate seam-side down, and rest 30 seconds. It should wobble slightly.

Two variations:
- Garden: fold in 50 g spinach wilted in the butter and 4 halved cherry tomatoes before the cheese.
- Smoked salmon: skip the cheese, add 40 g torn smoked salmon and a spoon of creme fraiche at the fold.

Three tips for fluffy, never rubbery:
1. Low heat and patience: browning means the proteins have tightened; pale gold is the goal.
2. Pull it off the heat while the top still shines; carryover heat finishes the centre on the plate.
3. Room-temperature eggs and a 30-second whisk trap the air that makes the fold billow; cold eggs from the fridge set before they can puff."""

MAX_CHARS = 2000


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    for required in ("Ingredients:", "Method:", "Two variations:", "Three tips"):
        if required not in cleaned:
            raise ValueError(f"the recipe lost its {required} section")
    for step in ("1.", "2.", "3.", "4.", "5."):
        if step not in cleaned:
            raise ValueError(f"the recipe lost step {step}")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the recipe runs to {len(cleaned)} characters")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(RECIPE) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
