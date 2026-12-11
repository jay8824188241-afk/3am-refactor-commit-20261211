#!/usr/bin/env python3
"""Emit the 3 a.m. refactor commit message, after a small gate audit."""

import sys
from pathlib import Path

# The message is assembled from its two beats: the proud announcement,
# then the quiet detail that should probably have stopped the merge.
BEATS = (
    "refactor: merged billing and auth into one elegant function",
    "the second copy was only for legal reasons, now preserved as a comment.",
)

GATE_MIN, GATE_MAX = 1, 160


def compose() -> str:
    return " — ".join(BEATS)


def audit(text: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"entry is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}")
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    entry = compose()
    audit(entry)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
