"""Writes the entry: a reusable studio product-photo prompt formula."""

import os

FORMULA = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: material, color, size], "
    "centered three-quarter view at eye level, 85mm lens, f/8, seamless "
    "[BACKGROUND: matte warm white], softbox key light upper-left plus white "
    "fill card right, gentle contact shadow, true-to-life color, crisp "
    "surface detail, no props, no hands, no text overlay, square crop."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, centered "
    "three-quarter view at eye level, 85mm lens, f/8, seamless matte warm "
    "white background, softbox key light upper-left plus white fill card "
    "right, gentle contact shadow, true-to-life color, crisp glaze detail, "
    "no props, no hands, no text overlay, square crop."
)

ENTRY = FORMULA + "\n" + EXAMPLE


def validate(entry: str) -> None:
    # Gate: 1-780 characters, under 120 words, template slots present.
    assert 1 <= len(entry) <= 780, f"entry is {len(entry)} characters"
    assert len(entry.split()) < 120, f"entry is {len(entry.split())} words"
    assert "[PRODUCT" in entry and "[BACKGROUND" in entry, "slots missing"
    assert entry.strip(), "entry must not be only whitespace"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
