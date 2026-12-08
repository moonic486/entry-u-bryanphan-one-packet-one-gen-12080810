"""Write this entry's one-sentence noodle upgrade to /output/entry.txt."""

import os

OUTPUT = "/output/entry.txt"

# The whole entry is this sentence. The gate takes 1-180 UTF-8 characters.
ENTRY = (
    "Fry a spoon of red curry paste in two spoons of coconut cream till the oil "
    "splits and lemongrass rises, then add the packet and water: golden, "
    "chilli-bright, restaurant-rich."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry text must be 1-180 characters")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
