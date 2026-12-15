"""One Formula, Same Face: a reusable AI image recipe.

Writes the formula text to /output/entry.txt (or $ENTRY_OUTPUT_DIR
when set, for local testing). Deterministic, stdlib only.
"""

import os

ENTRY = (
    "THE AMARA FORMULA: reusable image recipe.\n"
    "FACE LOCK (Amara; never change): oval face, tapered jaw; almond eyes, "
    "wide-set; thick straight brows; straight nose, rounded tip; "
    "full lips, cupid's bow; brown skin, matte; widow's peak, black coily "
    "hair pulled back.\n"
    "STYLE LOCK: painterly portrait, brush grain, muted palette "
    "\u2014 ochre, terracotta, deep teal \u2014 matte finish.\n"
    "LIGHT LOCK: warm key 45\u00b0 left, 5600K; cool rim right, 7000K, 1 stop "
    "under key; soft shadows.\n"
    "TEMPLATE: 'Amara, [pose: standing], [wardrobe: indigo wrapper, "
    "gold hoops], [camera: 85mm, eye level], [scene: Lagos market at dusk], "
    "+ FACE, STYLE, LIGHT LOCK verbatim.'\n"
    "SCENES: 1) market stall, lanterns; 2) rooftop, golden hour; "
    "3) library, window light.\n"
    "CHECK \u2014 PASS only if: eyes almond, wide-set; brows, nose, lips match "
    "LOCK; skin matte; hair coily, pulled back; same face all scenes; key left, "
    "rim right; palette ochre/terracotta/teal, no creep; hands five fingers; "
    "no texture noise. FAIL = regenerate; swap FACE LOCK to reuse."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    # The grader reads as uid 65534: the file must be world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
