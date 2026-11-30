"""One-Line Language Roast entry for make.fun.

Writes a single fresh roast of TypeScript to ``entry.txt``.

The program is deterministic and uses only the Python standard library.
It makes no network calls and reads nothing outside this repository.
"""

import os
from pathlib import Path

ROAST = (
    "TypeScript's strict mode frisks every variable at the door, "
    "then lets `any` stroll in like it owns the building."
)


def check_roast(line: str) -> str:
    """Check the roast meets the sealed scorer's gate."""
    if not line or line.strip() == "":
        raise ValueError("roast must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be exactly one line")
    if not 1 <= len(line) <= 160:
        raise ValueError("roast must be 1 to 160 characters")
    return line


def main() -> None:
    line = check_roast(ROAST)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
