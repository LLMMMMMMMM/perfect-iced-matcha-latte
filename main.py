#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — make.fun entry.

Writes the recipe to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Stdlib only, deterministic, no network. Run as the grader does:
    python3 -P -s main.py
"""

import os
import stat

ENTRY = (
    "Iced Matcha Latte (350g): ceremonial matcha 4g, water 60g at 75C, "
    "honey 12g, cold milk 180g, ice 94g. "
    "1) Sift matcha into a bowl, add water, whisk in a fast W motion "
    "20 seconds until glossy foam, no lumps. "
    "2) Stir in honey while warm so it dissolves. "
    "3) Add ice and milk to a glass, pour matcha slowly over a spoon's "
    "back so it layers green on white; stir to drink. "
    "Tip: 70-80C water, never boiling, keeps matcha sweet not bitter; "
    "1:15 matcha-to-water is the sweet spot."
)


def validate(entry: str) -> str:
    """Enforce the bounty gate: 1-500 characters, UTF-8, grams that add up."""
    entry = entry.strip()
    assert 1 <= len(entry) <= 500, f"entry is {len(entry)} characters"
    assert "\n" not in entry, "entry must be a single line"
    for needed in ("matcha 4g", "water 60g", "honey 12g", "milk 180g", "ice 94g"):
        assert needed in entry, f"missing ingredient: {needed}"
    assert 4 + 60 + 12 + 180 + 94 == 350, "ingredient grams must total 350g"
    entry.encode("utf-8")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
