"""Cold case, opened at 2 AM: the fridge keeps the evidence dated."""

import os
from pathlib import Path

# Marcus labelled it. Somebody ate it standing up. The fridge saw.
LINE = (
    "At 2 AM I watched you eat Marcus's labeled leftovers standing up, "
    "in my light. I keep the empty container dated — for the trial."
)
MAX_CHARS = 139


def destination() -> Path:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def validated(text: str) -> str:
    if not text.strip() or "\n" in text:
        raise ValueError("the complaint is exactly one non-empty line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"{len(text)} characters breaks the 139 cap")
    return text


def main() -> None:
    destination().write_text(validated(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
