# -*- coding: utf-8 -*-
import os
import struct
import zipfile
import zlib

OUT = "horse_armor_16x16"
ZIP = "horse_armor_16x16.zip"


def hex2rgba(s):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


def png_bytes(grid, pal):
    h, w = len(grid), len(grid[0])
    raw = b""
    for row in grid:
        line = bytearray(b"\x00")
        for ch in row:
            line += bytes((0, 0, 0, 0) if ch == "." else hex2rgba(pal[ch]))
        raw += bytes(line)

    def chunk(t, d):
        return (
            struct.pack(">I", len(d))
            + t
            + d
            + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
        )

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


PLATE = [
    "................",
    "..oooooooooooo..",
    ".oHHBBBBBBBBBBo.",
    ".oHBBBBBBBBBBBo.",
    ".oBBBrBBBBrBBBo.",
    ".oBBBBBBBBBBBBo.",
    ".oSSSSSSSSSSSSo.",
    ".oBBBBBBBBBBBBo.",
    ".oHBBBBBBBBBBBo.",
    ".oBBBrBBBBrBBBo.",
    ".oBBBBBBBBBBBBo.",
    ".oSSSSSSSSSSSSo.",
    ".oBBBBBBBBBBBBo.",
    ".oddddddddddddo.",
    "..oooooooooooo..",
    "................",
]

TEX = {}

TEX["horse_armor_iron"] = (
    {
        "o": "#37373b",
        "H": "#e9e9ea",
        "B": "#c6c6c8",
        "S": "#9a9a9e",
        "d": "#6e6e73",
        "r": "#4a4a50",
    },
    PLATE,
)

TEX["horse_armor_gold"] = (
    {
        "o": "#4a3208",
        "H": "#fff59b",
        "B": "#f2cf3d",
        "S": "#d3a021",
        "d": "#a2741a",
        "r": "#6b4a12",
        "g": "#fff2b0",
    },
    [
        "................",
        "..oooooooooooo..",
        ".oHHBBBBBBBBBBo.",
        ".oHBBBBBBBBBBBo.",
        ".oBBBBBBBBBBBBo.",
        ".oBBrBBBBBBrBBo.",
        ".oSSSSSSSSSSSSo.",
        ".oBBBBggggBBBBo.",
        ".oHBBBggggBBBBo.",
        ".oBBBBggggBBBBo.",
        ".oBBrBBBBBBrBBo.",
        ".oSSSSSSSSSSSSo.",
        ".oBBBBBBBBBBBBo.",
        ".oddddddddddddo.",
        "..oooooooooooo..",
        "................",
    ],
)

TEX["horse_armor_diamond"] = (
    {
        "o": "#103c46",
        "H": "#b8f4f0",
        "B": "#59d9d9",
        "S": "#35a9b6",
        "d": "#1f6f7a",
        "r": "#0f3b45",
    },
    [
        "................",
        "..oooooooooooo..",
        ".oHHBBBBBBBBBBo.",
        ".oHBBBBBBBBBBBo.",
        ".oBBBBBBBBBBBBo.",
        ".oBBrBBBBBBrBBo.",
        ".oSSSSSSSSSSSSo.",
        ".oBBBBHBBHBBBBo.",
        ".oHBBBHBHBHBBBo.",
        ".oBBBBHBBHBBBBo.",
        ".oBBrBBBBBBrBBo.",
        ".oSSSSSSSSSSSSo.",
        ".oBBBBBBBBBBBBo.",
        ".oddddddddddddo.",
        "..oooooooooooo..",
        "................",
    ],
)

TEX["horse_armor_netherite"] = (
    {
        "o": "#17130f",
        "H": "#6d6059",
        "B": "#4a4039",
        "S": "#332b25",
        "d": "#221c17",
        "r": "#0f0c09",
        "p": "#7a5f8a",
    },
    [
        "................",
        "..oooooooooooo..",
        ".oHHBBBBBBBBBBo.",
        ".oHBBBBBBBBBBBo.",
        ".oBBpBBBBBBBBBo.",
        ".oBBrBBBBBBrBBo.",
        ".oSSSSSSSSSSSSo.",
        ".oBBBBBBBBBBBBo.",
        ".oHBBBBBBBBBBBo.",
        ".oBBrBBBBBBrBBo.",
        ".oBBBBBBBBBpBBo.",
        ".oSSSSSSSSSSSSo.",
        ".oBBBBBBBBBBBBo.",
        ".oddddddddddddo.",
        "..oooooooooooo..",
        "................",
    ],
)

TEX["horse_armor_feather"] = (
    {
        "o": "#3b3326",
        "H": "#ffffff",
        "B": "#e9e5d8",
        "S": "#c3bda9",
        "A": "#f0c94a",
    },
    [
        "................",
        "................",
        ".oo..........oo.",
        ".oHo..oooo..oHo.",
        ".oHHo.oBBo.oHHo.",
        ".oHHHoBBBBoHHHo.",
        ".oHHHBHHHHBHHHo.",
        "..oHHBHHHHBHHo..",
        "..oHHBHHHHBHHo..",
        "...oHBHHHHBHo...",
        "...oBBHHHHBBo...",
        "....oBBBBBBo....",
        ".....oAAAAo.....",
        "......oooo......",
        "................",
        "................",
    ],
)

TEX["horse_armor_magma"] = (
    {
        "o": "#140d0a",
        "H": "#3d322c",
        "B": "#2b2320",
        "S": "#1c1613",
        "d": "#120c0a",
        "L": "#ff8a1e",
        "l": "#ffd15c",
    },
    [
        "................",
        "..oooooooooooo..",
        ".oHHBBBBBBBBBBo.",
        ".oHBBLLBBBBBBBo.",
        ".oBBLLlLLBBBBBo.",
        ".oBBBBLlLLBBBBo.",
        ".oSSSSLLSSSSSSo.",
        ".oBBBBlLBBBBBBo.",
        ".oHBBLLlLLBBBBo.",
        ".oBBBLBBLBBBBBo.",
        ".oBBLLBBBLBBBBo.",
        ".oSSSSSSSSSSSSo.",
        ".oBBBBBBBBBBBBo.",
        ".oddddddddddddo.",
        "..oooooooooooo..",
        "................",
    ],
)

TEX["horse_armor_frost"] = (
    {
        "o": "#123043",
        "H": "#ffffff",
        "B": "#bfe9f7",
        "S": "#8fcde3",
        "d": "#5a9fb8",
        "W": "#eafbff",
    },
    [
        "................",
        "..oooooooooooo..",
        ".oHHBBBBBBBBBBo.",
        ".oHBBBBBWBBBBBo.",
        ".oBBBBWWWWBBBBo.",
        ".oBBBBWBWBBBBBo.",
        ".oSSSSBWBSSSSSo.",
        ".oBBBBWWWBBBBBo.",
        ".oHBBBBWBBBBBBo.",
        ".oBBBBBBBBBBBBo.",
        ".oBBBBBBBBBBBBo.",
        ".oSSSSSSSSSSSSo.",
        ".oBBBBBBBBBBBBo.",
        ".oddddddddddddo.",
        "..oooooooooooo..",
        "................",
    ],
)

os.makedirs(OUT, exist_ok=True)
files = []
for name, (pal, grid) in TEX.items():
    assert len(grid) == 16 and all(len(r) == 16 for r in grid), name
    path = os.path.join(OUT, name + ".png")
    with open(path, "wb") as f:
        f.write(png_bytes(grid, pal))
    files.append(path)
    print("OK", path)

readme = os.path.join(OUT, "README.txt")
with open(readme, "w", encoding="utf-8") as f:
    f.write(
        "Horse armor 16x16 vanilla-style textures\n"
        "iron / gold / diamond / netherite / feather / magma / frost\n"
        "All 16x16 RGBA PNG, transparent background.\n"
    )
files.append(readme)

with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
    for p in files:
        z.write(p, os.path.basename(p))
print("Saved:", ZIP)
