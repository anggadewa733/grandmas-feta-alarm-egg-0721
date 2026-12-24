"""Write the one-egg breakfast entry line to /output/entry.txt."""

import os

ENTRY = (
    "Grandma's alarm clock, one addition only: feta in a dry pan, one egg "
    "over it, fried to a salty crackling crust, yolk jammy \u2014 flavor "
    "punch my husband leaves bed craving."
)


def main() -> None:
    """Create /output if needed and write the entry line to entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
