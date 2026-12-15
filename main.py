"""Bright pear and praline kitchen perfume, inspired by public notes."""

from pathlib import Path

TITLE = "Bright Pear Praline: Inspired by La Vie Est Belle"

# One 50.00 g batch: 9.00 g fragrance oils (18%) + 41.00 g alcohol.
INGREDIENTS = [
    ("pear fragrance oil", 1.80),
    ("blackcurrant fragrance oil", 1.20),
    ("iris fragrance oil", 0.70),
    ("jasmine fragrance oil", 0.90),
    ("orange blossom fragrance oil", 0.90),
    ("praline fragrance oil", 1.40),
    ("vanilla fragrance oil", 0.90),
    ("patchouli fragrance oil", 0.60),
    ("tonka bean fragrance oil", 0.60),
    ("perfumer's alcohol", 41.00),
]


def build_entry() -> str:
    total = sum(grams for _, grams in INGREDIENTS)
    assert round(total, 2) == 50.00
    return (
        "Bright Pear Praline: Inspired by La Vie Est Belle (50.00 g, 18% oils)\n"
        "Top: pear oil 1.80 g, blackcurrant oil 1.20 g. "
        "Heart: iris oil 0.70 g, jasmine oil 0.90 g, orange blossom oil 0.90 g. "
        "Base: praline oil 1.40 g, vanilla oil 0.90 g, patchouli oil 0.60 g, "
        "tonka bean oil 0.60 g. Perfumer's alcohol 41.00 g. Total 50.00 g.\n"
        "1) Tare a glass beaker on a 0.01 g scale. Add base, heart, then top "
        "oils, taring between each. 2) Add alcohol slowly; stir 2 minutes. "
        "3) Funnel into a dark spray bottle; cap, label, date. 4) Macerate "
        "14 days cool and dark, shaking daily; rest 2 days, test on a blotter. "
        "Too strong? Dilute with more perfumer's alcohol.\n"
        "Patch test first: spray a little on inner elbow, wait 24 hours, and "
        "do not use if irritation occurs."
    )


def main() -> None:
    entry = build_entry()
    assert 1 <= len(entry) <= 800
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
