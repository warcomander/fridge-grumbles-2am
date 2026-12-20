"""The fridge files its 2 AM complaint: one cold, timestamped line."""

import os
from pathlib import Path

# The grudge, kept at serving temperature since 11:47.
COMPLAINT = (
    "You stare into me at 2 AM like I hid dinner. "
    "I watched you eat it standing up at 11:47, in this exact light."
)


def output_path() -> Path:
    """Grader writes to /output; local checks may redirect the folder."""
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def check_caps(line: str) -> str:
    """Hold the complaint to the gate: one line, 1..139 characters."""
    if not 1 <= len(line) <= 139:
        raise ValueError(f"complaint is {len(line)} characters, cap is 139")
    if "\n" in line or not line.strip():
        raise ValueError("complaint must be a single non-empty line")
    return line


def main() -> None:
    output_path().write_text(check_caps(COMPLAINT), encoding="utf-8")


if __name__ == "__main__":
    main()
