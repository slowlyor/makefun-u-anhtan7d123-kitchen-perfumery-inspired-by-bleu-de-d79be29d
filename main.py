"""Kitchen perfumery: a small inspired-by Bleu de Chanel style recipe.

Writes one short recipe (<=800 characters) to /output/entry.txt.
All weights are grams, measurable on a 0.1 g kitchen scale.
"""

import os

# (note, grams) grouped as the scent pyramid: bright top, warm heart,
# woody base. The base is the largest share so the citrus opening has
# something to settle into instead of vanishing in minutes.
TOP = [("lemon oil", 0.7), ("mint oil", 0.2)]
HEART = [("grapefruit oil", 0.6), ("ginger oil", 0.2)]
BASE = [("cedarwood oil", 0.7), ("sandalwood oil", 0.4), ("incense oil", 0.2)]
ALCOHOL_G = 27.0  # perfumer's alcohol; 3.0 g oils + 27.0 g = 30 g, ~10%


def fmt(group):
    return ", ".join(f"{name} {grams:.1f} g" for name, grams in group)


def build_recipe():
    oils = sum(g for _, g in TOP + HEART + BASE)
    assert abs(oils - 3.0) < 1e-9, oils
    total = oils + ALCOHOL_G
    lines = [
        "Blue Kitchen, inspired by Bleu de Chanel (not a copy): 30 g spray",
        f"Top: {fmt(TOP)}. Heart: {fmt(HEART)}.",
        f"Base: {fmt(BASE)}. Perfumer's alcohol {ALCOHOL_G:.1f} g.",
        "Oils total 3.0 g; finished perfume 30.0 g.",
        "Mix: weigh base oils first into a clean dark-glass spray bottle on",
        "a 0.1 g scale, then heart, then top, swirling after each layer.",
        "Add alcohol last, cap, shake gently 30 seconds.",
        "Macerate 14 days in a cool dark cupboard, shaking daily the first",
        "week, then rest 2 days. Store upright away from heat, sun, flames.",
        "Patch test: spray a little on your inner elbow, wait 24 hours;",
        "skip it if skin reddens or itches. Keep off broken skin and out",
        "of eyes, and don't sunbathe where you sprayed.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    return text


def main():
    text = build_recipe()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
