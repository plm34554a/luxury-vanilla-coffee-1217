"""Luxury Vanilla Coffee Room Scent — a stovetop simmer-pot recipe.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure standard library; deterministic.
"""

import os
import stat

ENTRY = """Velvet Espresso — Luxury Vanilla Coffee Room Scent

A hotel-lobby simmer pot: dark coffee, real vanilla, warm spice, citrus. Scents a room 2-3 hours.

You need (small saucepan):
- 750 ml water
- 3 tbsp coarse dark-roast coffee (or 40 g beans, lightly crushed)
- 1 vanilla pod, split/scraped (or 2 tsp extract, added last)
- 1 cinnamon stick; 3 cardamom pods, cracked
- 2 strips orange peel, pith trimmed
- 1 tsp cocoa; 1 tsp brown sugar; pinch of salt

Method:
1. Add all but extract. Just boil, then lowest simmer — lazy steam wisps, never rolling: boiling turns coffee bitter and drives off vanilla.
2. Simmer uncovered 20 min: coffee first, then vanilla/spice. Top up with hot water below halfway.
3. Evening version: stir extract in off heat, rest 5 min, return to gentlest warmth.

Reuse: strain, chill up to 3 days, re-simmer with fresh peel; compost solids after third use.
Safety: never leave unattended; keep from children/pets; ventilate if heavy.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
