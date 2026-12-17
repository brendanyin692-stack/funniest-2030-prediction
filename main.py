from pathlib import Path

PREDICTION = (
    'In 2030, "vintage" will mean a microwave that reheats soup '
    "without asking you to create an account, verify your email, or accept cookies."
)


def main() -> None:
    """Write the 2030 prediction entry to /output/entry.txt."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
