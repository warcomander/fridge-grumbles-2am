"""The fridge files its 2 AM complaint: evidence, dated, for the trial."""

import os
from pathlib import Path

# Marcus's leftovers are gone. The container stays as evidence.
COMPLAINT = (
    "At 2 AM I watched you eat Marcus's labeled leftovers standing up, "
    "in my light. I keep the empty container dated — for the trial."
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
