"""Write the one-line pancake recipe entry."""

import os

LINE = (
    "Mix 2 cups flour, 1.5 cups buttermilk, 2 tsp baking powder, "
    "1/2 tsp soda, 1 tsp salt, 2 eggs, 1 tbsp mayo "
    "(taller, tenderer crumb); rest 10 min, fry medium-low, "
    "flip when bubbles pop and stay open."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
