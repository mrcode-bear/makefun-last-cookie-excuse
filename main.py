"""Last Cookie Excuse: one family-friendly line, max 120 characters.

Revision: verified locally at 111 chars; Santa framing kept wholesome.
"""

import os

LINE = (
    "I saved everyone from that last cookie by bravely taking the "
    "calories myself; Santa calls it community service."
)

assert len(LINE) <= 120, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
