"""Writes one line to entry.txt: the cat's own excuse for knocking it over.

The cat does not deny the fall. The cat reframes it as professional
quality control, which is the most cat defense imaginable.
"""

import os

LINE = (
    "I didn't knock it over — I conducted a gravity audit, and frankly, "
    "your vase failed inspection, so I filed my report directly on the floor."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
