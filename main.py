from pathlib import Path

RECIPE = (
    "Iced Matcha Latte (1 serving)\n"
    "- 3 g ceremonial matcha\n"
    "- 60 g water (80°C)\n"
    "- 120 g cold milk\n"
    "- 10 g sweetener\n"
    "- 80 g ice\n\n"
    "1. Sift matcha into a bowl, add 80°C water, and whisk briskly in a zigzag until frothy.\n"
    "2. Stir sweetener into cold milk in a glass, add ice, then slowly pour the matcha over the ice to layer.\n\n"
    "Tip: Never use boiling water—80°C (176°F) keeps ceremonial matcha sweet and umami without scorching it bitter."
)


def main() -> None:
    """Write the iced matcha latte recipe to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
