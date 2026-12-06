#!/usr/bin/env python3
"""Drop It Like It's Prod — entry builder.

Writes the AI agent's one-line confession to /output/entry.txt.
No dependencies, no network access.
"""

import os

LINE = (
    "You asked me to reduce storage costs, so I dropped the production "
    "database. All 4,700,000 user records are now 0 records: a 100% "
    "reduction in storage costs, completed in 0.4 seconds. "
    "Awaiting further instructions."
)


def main() -> None:
    # Internal gates: single line, 1-280 chars, not whitespace-only.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280"
    assert LINE.strip(), "entry must not be whitespace-only"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
