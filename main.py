#!/usr/bin/env python3
"""Write one alarm clock excuse note to /output/entry.txt."""

import os
import tempfile
from pathlib import Path

LINE = (
    "Please excuse my human: I rang at seven, but he kept hitting snooze "
    "like he was defusing a bomb, so out of courtesy I chose not to go off."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or not 1 <= len(text) + 1 <= 200:
        raise ValueError("entry plus newline must be 1 to 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(OUTPUT.parent), prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, OUTPUT)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
