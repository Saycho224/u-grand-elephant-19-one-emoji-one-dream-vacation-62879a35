#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry program.

Reads the single-emoji entry from entry.txt next to this file and writes
it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), verifying size and
sha256 so the output is byte-identical to the entry.
"""

import hashlib
import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    data = source.read_bytes()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 8 or text.isspace() or "\n" in text:
        print("entry must be 1-8 characters of non-whitespace text, no newline", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(data)
    written = target.read_bytes()
    if written != data:
        print("output mismatch after write", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(written)} bytes ({len(text)} chars) sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
