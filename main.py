"""Office one-liner entry for make.fun's The Office One-Liner Open.

The program writes a single office joke to ``entry.txt`` inside the
output directory named by ``MAKEFUN_OUTPUT_DIR`` (``/output`` when the
variable is not set). Only the Python standard library is used.
"""

import os
import sys
from pathlib import Path

JOKE = (
    "The all-hands ran two hours. The CEO said 'transparency' "
    "fourteen times. The layoff email landed at 10:47, right in "
    "the middle of the Q&A."
)

GATE_MIN = 1
GATE_MAX = 280


def entry_text() -> str:
    """Return the joke exactly as it must appear in entry.txt."""
    return JOKE


def gate_ok(text: str) -> bool:
    """True when *text* satisfies the competition gate."""
    return GATE_MIN <= len(text) <= GATE_MAX and "\n" not in text


def write_entry(directory: Path) -> Path:
    """Write entry.txt into *directory* and return its path."""
    text = entry_text()
    if not gate_ok(text):
        raise SystemExit(f"entry fails the gate at {len(text)} characters")
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    # Read back and verify the file holds exactly the gated line.
    stored = target.read_text(encoding="utf-8")
    if stored != text + "\n":
        raise SystemExit("entry.txt does not match the gated line")
    return target


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = write_entry(out_dir)
    print(f"wrote {target} ({len(JOKE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
