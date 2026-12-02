"""Entry for The Midnight Toast Recipe Contest on make.fun.

This program produces a single short toast recipe and writes it out
for the competition judge to read.
"""

import os

ENTRY = "Midnight Honey-Chilli Toast. One thick slice of white bread, butter, honey, chilli flakes, and a pinch of flaky salt. Toast the bread until golden at the edges. Butter it while hot so it melts into the crumb. Drizzle honey edge to edge, scatter chilli flakes, finish with salt. Sweet heat, salty crunch, gone in four bites — and the whole thing takes three minutes, standing up, in the dark."

LIMIT = 600


def run():
    """Write the recipe to entry.txt in the output directory."""
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "recipe must be between 1 and 600 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()

# The judge only reads entry.txt; nothing else this program does matters.
