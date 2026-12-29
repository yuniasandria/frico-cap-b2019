"""Frico cap grilled cheese, one line."""

import os

ENTRY = (
    "Spread 10g mayonnaise over two 25g potato-bread slices, fill with 35g "
    "American and 25g fontina, start cold on low for 4 minutes, flip for 2, "
    "then crown with 10g cheddar for a frico cap.\n"
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()