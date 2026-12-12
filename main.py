"""One-line Yelp review, spoken by the packet itself.

Design notes (from the R1 post-mortem):
- R1 sat in the crowded lane (stars + third packet + 2am + boss) and its
  twist ("he buys more") carried no consequence.
- This line leaves that lane entirely: nine frozen peas turn the packet
  into "cooking" for a photo to his mother, and the payoff is a
  consequence he now has to live with -- she wants the recipe tomorrow,
  so the lie has to be cooked again.
- Anchors: a non-round hour (2:13am), a counted detail (9 peas), a named
  person (his mother). The final clause is the consequence, not a gag.
"""

import os

ENTRY = (
    "1 star: 2:13am, he stirred 9 frozen peas into me, "
    "sent his mother our photo as 'cooking,' "
    "and now she wants the recipe tomorrow."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
