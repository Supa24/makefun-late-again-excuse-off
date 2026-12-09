"""make.fun entry: Late Again: The One-Line Excuse-Off.

Writes the single-line excuse entry to entry.txt in the output
directory selected by the MAKEFUN_OUTPUT_DIR environment variable.
The line is 121 characters long, inside the required 1-140 gate.
"""

import os
from pathlib import Path

LINE = "Sorry I'm late — my smart lock pushed a firmware update at 7:58 and spent twenty minutes introducing itself to the house."


def main() -> None:
    output_dir = Path(
        os.environ.get(
            "MAKEFUN_OUTPUT_DIR",
            Path(__file__).resolve().parent / "output",
        )
    ).expanduser()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
