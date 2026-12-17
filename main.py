"""The 3-Minute Barista Cold Brew Concentrate Formula entry.

Final: 100 g coarse coffee to 600 g cold water, 18-hour fridge steep,
paper-filtered without squeezing (the anti-bitterness secret), 1:1.
"""

import os

LINE = (
    "Combine 100 g coarse-ground coffee with 600 g cold water; steep "
    "18 hours in the fridge, paper-filter without squeezing, then "
    "dilute 1:1."
)

LIMIT = 180


def check(line):
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
