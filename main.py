"""Write Santa's one-line excuse for the wrong gift to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Ho ho ho, sorry, kid — I sat on your present somewhere over Ohio, "
    "so I left my own sleigh cushion instead: red, round-the-world, "
    "and still warm from my bottom."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("ENTRY must be 1-200 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
