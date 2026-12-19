#!/usr/bin/env python3
import json
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source.png"
OUTPUT = ROOT / "portrait-data.js"

SRC_W = 678
SRC_H = 1000
COLS = 220
ROWS = 205
RAMP = " .,:;-~=+*!?#%@08&$"

# Approximate landmarks in the trimmed portrait, normalized to its dimensions.
FACE = (0.50, 0.17, 0.145, 0.125)
EYES = {
    "left": (0.412, 0.145, 0.030, 0.019),
    "right": (0.522, 0.137, 0.031, 0.019),
}
HAND = (0.575, 0.715, 0.135, 0.090)


def inside_ellipse(x, y, ellipse):
    cx, cy, rx, ry = ellipse
    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1


def region_for(x, y, lum):
    if inside_ellipse(x, y, EYES["left"]):
        return 3
    if inside_ellipse(x, y, EYES["right"]):
        return 4
    if inside_ellipse(x, y, FACE):
        return 2
    if inside_ellipse(x, y, HAND):
        return 6

    left_hair = 0.08 <= y <= 0.69 and abs(x - (0.43 - 0.08 * y / 0.69)) < 0.17
    crown_hair = inside_ellipse(x, y, (0.49, 0.085, 0.17, 0.105))
    right_hair = 0.08 <= y <= 0.47 and 0.54 <= x <= 0.70
    if lum < 112 and (left_hair or crown_hair or right_hair):
        return 1
    return 7


def hair_zone(x, y):
    if y < 0.16:
        return 0
    if x < 0.48:
        return 1
    if x > 0.57 and y < 0.48:
        return 2
    return 3 if x < 0.5 else 4


def main():
    if not SOURCE.is_file():
        raise SystemExit(f"Missing source image: {SOURCE}")

    with Image.open(SOURCE) as image:
        rgba = image.convert("RGBA")
        alpha = rgba.getchannel("A")
        bbox = alpha.getbbox()
        if bbox is None:
            raise SystemExit("source.png has no visible pixels.")

        subject = rgba.crop(bbox)
        scale = min((SRC_W - 48) / subject.width, (SRC_H - 36) / subject.height)
        size = (max(1, round(subject.width * scale)), max(1, round(subject.height * scale)))
        subject = subject.resize(size, Image.Resampling.LANCZOS)

        frame = Image.new("RGBA", (SRC_W, SRC_H), (0, 0, 0, 0))
        left = (SRC_W - size[0]) // 2
        top = SRC_H - size[1] - 18
        frame.alpha_composite(subject, (left, top))
        samples = frame.resize((COLS, ROWS), Image.Resampling.BOX)
        pixels = samples.load()
        alpha_cells = [
            [pixels[col, row][3] > 28 for col in range(COLS)]
            for row in range(ROWS)
        ]

    cells = []
    for row in range(ROWS):
        y = (row + 0.5) / ROWS
        for col in range(COLS):
            r, g, b, a = pixels[col, row]
            if a <= 28:
                continue
            lum = round((0.2126 * r + 0.7152 * g + 0.0722 * b) * a / 255)
            if lum < 16:
                continue

            x = (col + 0.5) / COLS
            glyph = min(len(RAMP) - 1, max(1, round(lum / 255 * (len(RAMP) - 1))))
            region = region_for(x, y, lum)
            hair_weight = strand = zone = extra_u = extra_v = 0
            if region == 1:
                hair_weight = 70 + (col * 17 + row * 11) % 31
                strand = (col * 37 + row * 19) % 256
                zone = hair_zone(x, y)
                edge = any(
                    nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or not alpha_cells[nr][nc]
                    for nr, nc in (
                        (row - 1, col), (row + 1, col),
                        (row, col - 1), (row, col + 1),
                    )
                )
                extra_u = 1 if edge else 0
            elif region in (3, 4):
                eye = EYES["left"] if region == 3 else EYES["right"]
                cx, cy, rx, ry = eye
                extra_u = max(-100, min(100, round((x - cx) / rx * 100)))
                extra_v = max(-100, min(100, round((y - cy) / ry * 100)))

            cells.append([
                col, row, glyph, lum, region, hair_weight, strand, zone, extra_u, extra_v
            ])

    data = {
        "cols": COLS,
        "rows": ROWS,
        "srcW": SRC_W,
        "srcH": SRC_H,
        "ramp": RAMP,
        "faceCenter": [FACE[0], FACE[1]],
        "eyes": {
            name: {"cx": eye[0], "cy": eye[1], "rx": eye[2], "ry": eye[3]}
            for name, eye in EYES.items()
        },
        "cells": cells,
    }
    OUTPUT.write_text(
        "// Generated from source.png by generate-portrait-data.py\n"
        "window.PORTRAIT_DATA = "
        + json.dumps(data, separators=(",", ":"))
        + ";\n",
        encoding="utf-8",
    )
    print(f"Wrote {len(cells):,} ASCII cells to {OUTPUT.name}")


if __name__ == "__main__":
    main()
