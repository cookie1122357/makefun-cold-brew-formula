"""The 3-Minute Barista Cold Brew Concentrate Formula entry (v1 draft)."""

import os

LINE = (
    "100g coarse coffee, 600g cold water, 18hr fridge steep, dilute "
    "1:1 with water. Secret: paper-filter to remove bitter fines."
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
