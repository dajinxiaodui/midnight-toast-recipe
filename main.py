"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt: one slice of bread,
four ordinary pantry ingredients, beginner-friendly steps.
"""

import os

RECIPE = """Midnight Fire-Honey Toast

One thick slice of white bread, toasted until golden with crisp edges.

Spread 1 tablespoon of smooth peanut butter over the hot toast so it melts into the crumb. Drizzle 1 teaspoon of honey in slow ribbons. Scatter a pinch of chilli flakes for a warm, slow burn, then a pinch of sesame seeds for crunch.

Sweet, salty and nutty, with a whisper of heat — the bite that tastes like staying up too late on purpose. Eat it over the sink, straight off the board, in under five minutes."""

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text.strip()) <= 600, "entry must be 1-600 characters"
    # The contest allows one slice of bread plus at most four ordinary
    # pantry ingredients; count the ingredient lines to prove compliance.
    assert text.count("tablespoon") + text.count("teaspoon") + text.count("pinch") == 4, (
        "recipe must use exactly four pantry additions"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify the file holds exactly the recipe, nothing else.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the recipe exactly"


if __name__ == "__main__":
    main()
