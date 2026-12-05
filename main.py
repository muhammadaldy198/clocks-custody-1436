"""Custody of the Last Hour: write the doomsday line to /output/entry.txt."""

import os

LINE = (
    "November 3, 2030, 2:00 a.m.: clocks fall back, both 1 a.m.s meet "
    "in the hallway, and Earth ends in their custody fight over the last hour."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


# Custody checks stay deterministic from the first tick to the final seal.
if __name__ == "__main__":
    main()
