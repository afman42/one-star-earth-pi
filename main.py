"""One-Star Reviews of Planet Earth — make.fun entry.

Writes a single-line 1-star review of Planet Earth to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, deterministic.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_NAME = "entry.txt"

# The chosen review: review voice + one specific planetary design flaw
# (the air pipe and the food pipe share a single opening) + a dry turn.
REVIEW = (
    "1 star. The air intake and the food chute share one pipe, and choking "
    "is logged as user error. Support calls it load-bearing. "
    "Would not eat here again."
)


def main() -> None:
    text = REVIEW.strip()
    # Hard gates: 1..159 characters, single line, no stray newlines.
    assert 1 <= len(text) <= 159, f"review must be 1..159 chars, got {len(text)}"
    assert "\n" not in text, "review must be a single line"

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
