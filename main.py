#!/usr/bin/env python3
"""Write one DIY kitchen-candle recipe inspired by Mahogany Teakwood.

The batch is a single 200 g candle: 185 g of soy-coconut container wax
plus 15 g of fragrance, an 8.1% load on the wax that soy blends hold
without sweating. The four public notes are weighed heaviest-first so
the woods lead: rich mahogany 5.0 g, black teakwood 4.5 g and dark oak
3.0 g, with frosted lavender kept smallest at 2.5 g so it reads as a
cool edge over the woods instead of turning the candle soapy. Every
weight is a round half gram a kitchen scale can measure, and the steps
give a first-timer a melt, fragrance and pour temperature, a wick
sized to the jar, a two-week cure and one burn-safety note.
"""

import os
from pathlib import Path

WAX_G = 185.0
# (public note, grams), heaviest first.
NOTES = [
    ("rich mahogany", 5.0),
    ("black teakwood", 4.5),
    ("dark oak", 3.0),
    ("frosted lavender", 2.5),
]

RECIPE = (
    "Mahogany After Hours (original inspired-by blend, not the "
    "proprietary formula), one 200 g candle: 185 g soy-coconut "
    "container wax + 15 g fragrance (8.1% of the wax): rich mahogany "
    "5.0 g, black teakwood 4.5 g, dark oak 3.0 g, frosted lavender "
    "2.5 g. Wick: one CD-14 cotton wick centred in a 70 mm heatproof "
    "jar. Melt the wax in a bain-marie to 82°C, never over direct "
    "heat; take it off the heat, cool to 65°C, stir the fragrance in "
    "slowly for 2 minutes. Warm the jar, pour at 58°C, keep the wick "
    "centred, and cool undisturbed for 24 hours. Cure lidded 14 days "
    "before the first burn so the woods settle and the lavender stays "
    "a cool edge, not soap. Safety: trim the wick to 5 mm before "
    "each burn, burn at most 4 hours on a heatproof surface away "
    "from curtains, never leave it unattended, and stop at the last "
    "10 mm of wax."
)


def check(recipe: str) -> None:
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    assert 1 <= len(recipe) <= 1000, len(recipe)
    assert recipe.strip() == recipe and recipe.strip()
    # The amounts must add up to one pourable 200 g candle.
    fragrance = sum(grams for _, grams in NOTES)
    assert fragrance == 15.0
    assert WAX_G + fragrance == 200.0
    assert round(fragrance / WAX_G * 100, 1) == 8.1
    # Every public note appears with its gram weight, woods heaviest.
    for note, grams in NOTES:
        assert f"{note} {grams:.1f} g" in recipe, note
    assert NOTES[-1][1] < NOTES[0][1]
    # Wick, temperatures, cure and the closing safety note survive.
    for marker in ("CD-14", "82°C", "65°C", "58°C", "14 days"):
        assert marker in recipe, marker
    assert recipe.rsplit(". ", 1)[-1].startswith("Safety:")
    # The safety note must keep its wick trim and burn limit.
    assert "trim the wick to 5 mm" in recipe
    assert "at most 4 hours" in recipe
    assert "never leave it unattended" in recipe


def main() -> None:
    check(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
