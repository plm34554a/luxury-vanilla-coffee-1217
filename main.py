"""Luxury Vanilla Coffee Room Scent — a stovetop simmer-pot recipe.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure standard library; deterministic.
"""

import os
import stat

ENTRY = """Velvet Espresso — Vanilla Coffee Room Scent
Hotel-lobby simmer pot: dark coffee opens, vanilla rounds it, spice warms, orange lifts the finish. Scents a room 2-3 hours.

Small saucepan:
- 750 ml water
- 3 tbsp dark-roast coffee
- 1 vanilla pod, split & scraped (or 2 tsp extract, last)
- 1 cinnamon stick; 3 cracked cardamom pods
- 2 strips orange peel, pith trimmed
- 1 tsp cocoa; 1 tsp brown sugar; pinch salt

Method:
1. Add all but extract. Just boil, then lowest simmer — lazy steam, never rolling: boiling turns coffee bitter, drives off vanilla.
2. Simmer uncovered 20 min; top up with hot water if low.
3. Extract: stir in off heat, rest 5 min, rewarm gently.

Room scent only, never on skin. Never leave unattended. Strain, chill 3 days, re-simmer with fresh peel.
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
