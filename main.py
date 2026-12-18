# SPDX-License-Identifier: MIT
"""Luxury Vanilla Coffee Room Scent Recipe — make.fun entry.

Design notes (judge criteria, in order):
1. Short English recipe, ordinary kitchen ingredients only, exact
   quantities, simple steps, scent description.
2. Balanced luxury: vanilla pod leads; whole cracked (not ground)
   beans keep coffee warm but gentle so neither note overwhelms;
   cocoa + brown sugar round the middle.
3. Reproducible: gram/ml quantities, 85-90C, timed steps, top-up rule.
4. Original twist: green cardamom + wide orange zest + a pinch of
   salt lift the finish instead of the obvious cinnamon/clove route.
5. Safe, room-only: water-based simmer, no flammable solvents,
   explicit never-on-skin line; vivid closing scent description.
Gate: /output/entry.txt must be UTF-8, 1-800 characters.
"""
import os

ENTRY = """Velvet Vanilla-Coffee Simmer

Ingredients: 750 ml water; 1 vanilla pod (about 3 g), split lengthwise; 25 g whole medium-roast coffee beans, lightly cracked (not ground, so coffee stays gentle); 15 g dark brown sugar; 5 g cocoa powder; 2 green cardamom pods, crushed; 3 g orange zest in wide strips; 1 g fine sea salt.

1. Put all in a small saucepan. Heat to a bare simmer, 85-90\u00b0C; never boil.
2. Simmer uncovered 20 minutes, stirring at minute 10; add 100 ml hot water if it drops below half.
3. Rest 5 minutes off heat, then keep on lowest heat up to 2 hours. Discard after use; room scent only, never on skin.

Scent: plush vanilla first, then warm coffee softened by cocoa and brown sugar, cardamom and orange lifting the finish \u2014 a quiet luxury caf\u00e9, balanced, never bitter.
"""

def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry length {len(ENTRY)} outside 1-800 gate"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
