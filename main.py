from pathlib import Path
import os

ENTRY_TEXT = (
    "Synchronized Airport Sprint: finalists race to Gate 47 with a rolling "
    "suitcase, a dying phone and one shoe untied; gold goes to whoever "
    "boards last."
)


def validate_entry(text: str) -> str:
    cleaned = text.strip()
    if not 1 <= len(cleaned) <= 200:
        raise ValueError("entry text must be 1 to 200 characters")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry text must be a single line")
    return cleaned


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate_entry(ENTRY_TEXT), encoding="utf-8")


if __name__ == "__main__":
    main()
