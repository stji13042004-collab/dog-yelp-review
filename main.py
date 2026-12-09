"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one deterministic, dog-voiced Yelp review to /output/entry.txt.
Standard library only; no network, no API keys.
"""

import os

# The review: five stars for an object that disappears, because to a dog
# a dropped ice cube is snack, toy, and tragedy in that order — and the
# closing line re-reads those three stages as a three-course meal.
REVIEW = (
    "★★★★★ Dropped ice cube: starts as a cold snack, becomes a floor toy, "
    "then vanishes into water I already had. Chased it, crunched it, "
    "mourned it—perfect three-course meal."
)


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, not only white space, one line.
    assert 1 <= len(REVIEW) <= 200, len(REVIEW)
    assert REVIEW.strip()
    assert "\n" not in REVIEW
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
