"""Group-chat name for the chat between me and the make.fun judge AI.

Writes the entry (one line, <= 140 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only.
"""

import os
from pathlib import Path


def entry_text() -> str:
    # The judge holds the $2 prize; this chat is where it decides my fate.
    return "Me & the Robot Holding My $2 Hostage"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
