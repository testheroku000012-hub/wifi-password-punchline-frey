#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one deterministic comedy line to /output/entry.txt.
The output directory can be overridden with ENTRY_OUTPUT_DIR for
local testing; the grader path is used by default.
"""

import os
from pathlib import Path

LINE = (
    "I changed the Wi-Fi password once; the fridge, doorbell and "
    "thermostat went on strike \u2014 my house has a union now."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
