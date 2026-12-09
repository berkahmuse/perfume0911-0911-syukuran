#!/usr/bin/env python3
"""Base-First Layered Recreation.

DIY inspired-by entry for a make.fun bounty. This is an original
home-blending suggestion, not the original perfume formula.
Writes the single-line entry to OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Inspired-by: layer in 10ml perfumer alcohol, drops base-first: "
    "patchouli3, white musk5, vanilla3, vetiver1, tonka2, opoponax2; "
    "Turkish rose6, jasmine4, ylang-ylang2, mimosa2; "
    "bergamot6, mandarin4, orange4, orange blossom3. "
    "Seal dark 21d, shake daily. Patch-test; flammable."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate: 1-280 chars, one clean line."""
    if not entry:
        raise ValueError("entry must not be empty")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry length {len(entry)} outside 1-280")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
