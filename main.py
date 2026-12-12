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


def check_length_gate(text: str) -> None:
    """Gate: the review must be 1-199 characters, per the bounty cap."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry length {len(text)} outside 1-199 gate")


def check_single_line(text: str) -> None:
    """Gate: exactly one line -- no newline or carriage return inside."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(text: str) -> str:
    """Write entry.txt under MAKEFUN_OUTPUT_DIR, else OUT_DIR, else /output."""
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    check_length_gate(ENTRY)
    check_single_line(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
