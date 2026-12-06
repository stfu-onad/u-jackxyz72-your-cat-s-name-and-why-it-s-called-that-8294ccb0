"""Your Cat's Name entry: one line giving the cat's name and the
real reason behind it.

Deterministic: no clock, no environment, no network — the same
line every run. The name stuck the day he took the top shelf:
a cat that governs from above needs a title, not a nickname.
"""

import os

ENTRY = (
    "Chairman Meow, because the first thing he did in our house was "
    "climb onto the highest shelf, survey the room like it was his, "
    "and refuse all further input."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
