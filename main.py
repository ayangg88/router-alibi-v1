"""Write a deterministic router alibi for make.fun.

The router is not broken here: it is a well-meaning saboteur, dropping the
connection on purpose because it read the calendar and wanted to help.
"""

import os
from pathlib import Path

TEXT = "I saw 'final round interview' on your calendar and decided to spare you the job."


def main():
    assert 1 <= len(TEXT) <= 140, "Entry must contain 1-140 characters."
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
