from pathlib import Path

PREDICTION = (
    'In 2030, "I did my own research" just means asking two AIs '
    'and trusting whichever one starts with "Great question!"'
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
