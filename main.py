#!/usr/bin/env python3
"""Entry point: copy the committed picture to /output/entry.png.

The picture itself (entry.png, 1024x1024, 260156 bytes -- inside the gate
of a whole PNG at most 1 MiB and 1024 by 1024) is drawn by draw_entry.py;
this runner is stdlib-only so the grader needs nothing beyond Python.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    dst = "/output/entry.png"
    shutil.copyfile(src, dst)
    try:
        os.chmod(dst, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
