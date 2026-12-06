"""Entry for make.fun's "Indonesia in One Line" bounty.

Writes one line promoting Indonesia to the world to /output/entry.txt.
"""

import os

LINE = (
    "Indonesia is 17,000 islands where the volcanoes smoke, the rendang "
    "simmers for hours, and every sunset looks like the sky is showing "
    "off — your return ticket will feel like a breakup."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
