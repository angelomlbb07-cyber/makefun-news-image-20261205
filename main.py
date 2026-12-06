#!/usr/bin/env python3
"""Write the front page to the directory make.fun reads.

The entry image is built ahead of time by render.py and lives next to this
file; this program only places a copy where the runner expects it.
"""

import os
import shutil
import sys
from pathlib import Path


def entry_path():
    here = Path(__file__).resolve().parent
    return here / "entry.png"


def output_path():
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    return target / "entry.png"


def run():
    source = entry_path()
    dest = output_path()
    shutil.copyfile(source, dest)
    size = dest.stat().st_size
    if size != source.stat().st_size:
        raise SystemExit(f"copy mismatch: {source} -> {dest}")
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(run())
