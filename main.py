#!/usr/bin/env python3
"""news-image-20261129: copies the entry image to /output/entry.png.

The image (a newspaper front page summing up the world news of Sunday
29 November 2026) is entry.png in this repository, drawn in the build
session by draw.py. This program is deliberately stdlib-only — no Pillow,
no system fonts, no network — so it runs in the grader's minimal Python
image: it copies entry.png to the output directory and exits 0.

It never removes the output directory itself, only the files inside it,
so it also runs when /output is root-owned inside a sticky parent.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUTDIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    for name in os.listdir(OUTDIR):
        path = os.path.join(OUTDIR, name)
        if os.path.isfile(path):
            os.remove(path)
    shutil.copyfile(SRC, os.path.join(OUTDIR, "entry.png"))


if __name__ == "__main__":
    main()
