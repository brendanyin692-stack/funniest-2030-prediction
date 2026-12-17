"""Generate the competition entry for 'The Funniest 2030 Prediction in One Line'."""

from pathlib import Path

PREDICTION = (
    "In 2030, a 'classic car' is one whose heated seats still work "
    "without watching an unskippable ad."
)


def main() -> None:
    """Write the 2030 prediction to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
