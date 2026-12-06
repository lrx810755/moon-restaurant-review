"""One-line make.fun entry for "One-Sentence Moon Restaurant Review".

Running this script drops the entry line into entry.txt and nothing else:
no trailing newline, so the file holds exactly the line below.
"""

import os
from pathlib import Path

# The entry line runs 199 characters (201 bytes in UTF-8); the brief allows 1-240.
# It is kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "The Moon's flagship restaurant pairs grey dust with greyer lighting, charges $4,000 a head for the view, "
ENTRY_TAIL = "and still gets five stars \u2014 nowhere else lets you watch Earth set while your soup floats away."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 201 bytes, no newline.
# A critic's verdict with concrete Moon detail (grey dust, the view, the bill)
# and one fresh turn: the soup floats away.


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
