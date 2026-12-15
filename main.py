#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Funniest 3 AM Trading Bot Status Line — one-line entry for make.fun.

Writes the winning status line to entry.txt in $MAKEFUN_OUTPUT_DIR
(or /output), per the competition gate: UTF-8, 1-140 characters,
single line, not only whitespace.
"""

import os
from pathlib import Path

ENTRY = (
    "03:00 status: your long is down 23%. I didn't sell — I named it, "
    "and I've been feeding it smaller longs all night."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # Write raw UTF-8 bytes so no platform newline translation can
    # sneak a trailing newline past the 140-character gate.
    out_path.write_bytes(ENTRY.encode("utf-8"))

    written = out_path.read_bytes().decode("utf-8")
    if written != ENTRY:
        raise RuntimeError("round-trip check failed: entry.txt does not match ENTRY")
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
