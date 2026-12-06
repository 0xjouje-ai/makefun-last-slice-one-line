#!/usr/bin/env python3
"""Last Slice, One Line entry for make.fun.

Writes one line to /output/entry.txt, in the voice of the last slice of
pizza left in the box that nobody took. The output is fully deterministic:
the same line every run, no randomness, no network, no clock.
"""

import os

LINE = (
    "They ate my five brothers mid-game and left me running the night shift "
    "in this box: one slice, no pay, guarding the crust by fridge light."
)
# The joke: the abandoned slice is not moping about being unloved — it has
# been put on the night shift. Concrete detail all the way down: five
# brothers eaten mid-game, the box, the unpaid shift, the crust, the
# fridge light. Punch lands at the end.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
