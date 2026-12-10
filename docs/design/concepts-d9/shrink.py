#!/usr/bin/env python3
"""Reduce the rendered screens to a 256-color palette (flat interface pictures lose nothing
visible and the reader gets about three times lighter). Run after build.js."""
from pathlib import Path
from PIL import Image

for f in sorted(Path(__file__).parent.glob("s[0-9][0-9]-*.png")):
    im = Image.open(f)
    if im.mode != "P":
        im.convert("RGB").quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f, optimize=True)
