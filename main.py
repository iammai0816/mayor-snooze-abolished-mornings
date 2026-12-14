#!/usr/bin/env python3
"""Write the one-line oversleeping excuse to /output/entry.txt."""

import os

ENTRY = (
    "I let my snooze button run for mayor of 6 a.m.; "
    "it won nine terms and abolished mornings by executive order."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(ENTRY)}")
    if not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be one non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
