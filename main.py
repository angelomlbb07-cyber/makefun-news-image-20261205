"""Copy the rendered front page where the runner expects it.

The picture itself is drawn ahead of time by render.py; this program only
moves the finished file into the output directory and checks the copy.
"""

import os, shutil, sys, pathlib

FILE = "entry.png"


def main():
    root = pathlib.Path(__file__).resolve().parent
    source = root / FILE
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / FILE
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        print("copy failed: size mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (target, target.stat().st_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
