"""Write the one-line cheeseburger recipe to /output/entry.txt."""

import os

ENTRY = (
    "Smash 80 g beef lacy-thin on a hot griddle, salt, flip once, melt "
    "American cheese, add pickles, onion, ketchup, mustard, toasted soft bun."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
