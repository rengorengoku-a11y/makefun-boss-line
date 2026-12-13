#!/usr/bin/env python3
"""Write the one line to a boss that the entrant would never send.

The competition gate reads ``/output/entry.txt`` and requires UTF-8 text of
1 to 200 characters that is not only white space.  This program writes one
fixed line, deterministically, with no network access and no dependencies
beyond the Python standard library.

``MAKEFUN_OUTPUT_DIR`` may override the output directory for local testing;
the grader default is ``/output``.
"""

import os
from pathlib import Path


# The shipped line.  It names an irreversible moment (a missed birth), the
# exact boss behaviour behind it (a "quick sync" spent reading the entrant's
# own slides aloud), and ends on the insulting reversal: a $15 DoorDash card
# labelled "family first".
LINE = (
    "I missed my daughter Maya's birth for your 'quick sync' "
    "-- you reading my slides aloud -- and got a $15 DoorDash card "
    "labelled 'family first.'"
)

# Gate band from competition.yaml: 1 to 200 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> None:
    """Write LINE as UTF-8 to entry.txt in the output directory."""
    text = LINE.strip()
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text, "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
