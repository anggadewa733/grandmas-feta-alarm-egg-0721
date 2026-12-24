"""Grandma's Feta Alarm Egg — one egg, one addition only.

Writes the competition entry line to /output/entry.txt. The upgrade is
feta fried in a dry pan under a single egg: the cheese turns into a
salty crackling crust, the yolk stays jammy, and the flavor punch is
the alarm clock that gets a husband out of bed craving breakfast.
"""

import os

ENTRY = (
    "Grandma's alarm clock, one addition only: feta in a dry pan, one egg "
    "over it, fried to a salty crackling crust, yolk jammy — flavor "
    "punch my husband leaves bed craving."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry() -> str:
    """Create /output if needed, write the entry line, return it."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return ENTRY


def main() -> None:
    line = write_entry()
    assert len(line) == 168, f"entry must stay 168 chars, got {len(line)}"
    print(line)
    print(f"({len(line)} characters, written to {OUTPUT_FILE})")


if __name__ == "__main__":
    main()
