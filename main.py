"""One text from an empty mug at 3 p.m."""

import os

LINE = (
    "It's 3 p.m. Empty since noon, I'm holding your 4 o'clock "
    "personality hostage. One refill and nobody has to meet the real you."
)


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
