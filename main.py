"""Kitchen Perfumery: An Inspired-By Black Opium Recipe — entry for make.fun.

Writes the entry text (max 1000 characters) to /output/entry.txt.
Beginner recipe built on the public notes: black coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli, cedar.
"""

import os

ENTRY = (
    "Inspired-by Black Opium, 30 g beginner batch (not a replica). "
    "Use cosmetic-grade fragrance oils/absolutes only - no kitchen extracts "
    "or spices - and follow each supplier's max-use/IFRA limit.\n\n"
    "Weigh into a clean glass bottle on a 0.01 g scale, base notes first:\n"
    "Vanilla 1.80 g, black coffee 1.20 g, jasmine 0.90 g, orange blossom "
    "0.60 g, pear 0.60 g, patchouli 0.45 g, cedarwood 0.30 g, pink pepper "
    "0.15 g. That is 6.00 g concentrate (20%): coffee-vanilla heart, "
    "white-flower glow, pear/pink-pepper sparkle, patchouli-cedar base.\n"
    "Add 24.00 g perfumer's alcohol (or 190-proof grain alcohol) for a "
    "30 g bottle. Cap, shake 1 minute, then decant into a spray bottle "
    "after curing.\n\n"
    "Macerate 2 weeks in a cool dark cupboard, shaking gently once a day "
    "for the first week; rest 1 more week to cure. If cloudy, pass once "
    "through a paper coffee filter. Label with date and ingredients.\n\n"
    "Safety: patch-test one dab inside the elbow, wait 24-48 hours; stop "
    "if redness or itching. Keep off eyes and broken skin, away from flame "
    "(flammable), never ingest. Store dark; use within 6 months."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
