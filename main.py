#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line about an everyday habit
to /output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = (
    "v1.7.2: phone at 1% battery for six hours straight; "
    "charge meter now reports optimism instead of percent."
)
# 105 characters, inside the 160-character cap. The habit is the phone
# lingering at 1% for hours instead of dying: a concrete number (1%,
# six hours), a flat release-note voice, and the joke lands last — the
# meter giving up on reporting charge and reporting optimism instead.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
