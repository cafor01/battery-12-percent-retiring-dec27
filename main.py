"""Write the battery's one-line excuse to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 140

EXCUSE = (
    "I'm not dying at 12%; I'm retiring after you unplugged me at 14% "
    "to doomscroll and swiped away three warnings like ads."
)


def validate_contract(line: str) -> None:
    """Refuse to write anything that would fail the contest gate."""
    assert MIN_LENGTH <= len(line) <= MAX_LENGTH, (
        f"line length {len(line)} is outside {MIN_LENGTH}..{MAX_LENGTH}"
    )
    assert line.strip(), "line must not be blank"
    assert len(line.splitlines()) == 1 and "\r" not in line, "line must be a single line"


def main() -> None:
    validate_contract(EXCUSE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
