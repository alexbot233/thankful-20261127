from pathlib import Path

THANK_YOU_TEXT = (
    "You stayed long enough to notice the small things. Now the room is quieter, "
    "the rain has thinned, and a warm cup is keeping a place for your hand."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(THANK_YOU_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
