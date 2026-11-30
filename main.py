#!/usr/bin/env python3
"""make.fun entry — 'Sum up 29 November's world news in one image'.

Writes the entry image to /output/entry.png. The image (entry.png, held in
this repository) was drawn entirely in code by make_image.py from the wire
reports of 29 November 2026. This program only copies it: no network, no
randomness, byte-identical on every run. Standard library only.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    shutil.copyfile(SRC, OUT)


if __name__ == "__main__":
    main()
