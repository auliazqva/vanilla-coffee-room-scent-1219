"""Luxury Vanilla Coffee Room Scent Recipe entry.

Rationale: whole cracked beans (not grounds) give rounded coffee without
bitterness; vanilla is added off the heat so its creamy top note survives;
cocoa, brown sugar, orange peel, cardamom and a pinch of salt add original
luxury depth in small, balanced amounts so neither vanilla nor coffee
dominates. Exact quantities and a bare-simmer method make it reproducible
from ordinary kitchen ingredients, room-only with no flammable solvents.
"""

from pathlib import Path

ENTRY = """Velvet Cafe Simmer (room scent only)

750 ml water; 2 tbsp whole coffee beans, lightly cracked; 1 vanilla pod, split/scraped (or 2 tsp extract); 1 tsp cocoa nibs; 2 tsp dark brown sugar; 5 cm orange peel, no pith; 2 bruised cardamom pods; 1/8 tsp salt.

1. Put all but vanilla in a small pan; bring to a bare simmer, never boil.
2. Simmer uncovered, lowest heat, 20 min; top up to 750 ml if needed.
3. Off heat, add vanilla, cover 5 min, then uncover to scent the room.

Scent: warm espresso softened by creamy vanilla, cocoa and caramel sugar, lifted by orange and a whisper of cardamom - quiet luxury cafe, never bitter or cloying.

Safety: room only; do not drink or put on skin; no alcohol/flammable solvents. Never leave unattended; discard after use.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    lowered = text.lower()
    for word in ("vanilla", "coffee", "750 ml", "room scent only", "skin"):
        assert word in lowered, word
    output = Path("/output/entry.txt")
    if output.parent.is_dir():
        output.write_text(text, encoding="utf-8")
    else:
        Path("entry.txt").write_text(text, encoding="utf-8")
    print(text, end="")
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
