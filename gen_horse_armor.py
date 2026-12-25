# -*- coding: utf-8 -*-
import json
import os
import struct
import zipfile
import zlib

NAMESPACE = "minecraft"
ZIP_PATH = "horseshoes_pack.zip"
PACK_FORMAT = 69

BASE = [
    "...hmd....dmh...",
    "..ohmd....dmho..",
    "..onmd....dmno..",
    "..ohmd....dmho..",
    "..ohmd....dmho..",
    "..onmd....dmno..",
    "..ohmd....dmho..",
    "..olmd....dmlo..",
    "..olmd....dmlo..",
    "..olmd....dmlo..",
    "..olmd....dmlo..",
    "..ohlllllllho...",
    "..omlllllllmo...",
    "....ollllllo....",
    "......ommo......",
    "................",
]

MATERIALS = {
    "leather": {
        "o": "#2c190e",
        "h": "#b87444",
        "l": "#935630",
        "m": "#6f3e20",
        "d": "#4b2814",
        "n": "#1d1008",
    },
    "copper": {
        "o": "#401e14",
        "h": "#f0a078",
        "l": "#d47652",
        "m": "#b05638",
        "d": "#7c3723",
        "n": "#2a120b",
    },
    "iron": {
        "o": "#37373b",
        "h": "#f0f0f2",
        "l": "#d0d0d4",
        "m": "#a4a4aa",
        "d": "#727278",
        "n": "#222226",
    },
    "gold": {
        "o": "#4a3208",
        "h": "#fff6a1",
        "l": "#f5d142",
        "m": "#d49f20",
        "d": "#9c6d14",
        "n": "#2f1f04",
    },
    "diamond": {
        "o": "#103c46",
        "h": "#c4faf6",
        "l": "#62e2e0",
        "m": "#33adb8",
        "d": "#1d6f7a",
        "n": "#09252b",
    },
    "netherite": {
        "o": "#17130f",
        "h": "#766860",
        "l": "#544942",
        "m": "#3b322c",
        "d": "#26201b",
        "n": "#0d0a08",
    },
}

VARIANT_COLORS = {
    "feather": {"F": "#ffffff", "f": "#d9d4c5", "a": "#f0c94a"},
    "lava": {"L": "#ff7b1a", "e": "#ffd257"},
    "water": {"W": "#eefcff", "i": "#8cd4eb"},
}


def apply_variant(base_grid, variant):
    g = [list(row) for row in base_grid]
    if variant == "feather":
        # Небольшие крылышки по бокам верхней части подковы
        g[3][1] = "F"
        g[4][0] = "F"
        g[4][1] = "f"
        g[5][1] = "a"
        g[3][14] = "F"
        g[4][15] = "F"
        g[4][14] = "f"
        g[5][14] = "a"
    elif variant == "lava":
        # Раскалённые трещины и угли по дуге
        for r, c, ch in [
            (6, 4, "L"),
            (9, 4, "e"),
            (11, 5, "L"),
            (11, 8, "e"),
            (12, 7, "L"),
            (12, 10, "e"),
            (9, 11, "L"),
            (6, 11, "e"),
        ]:
            g[r][c] = ch
    elif variant == "water":
        # Иней и лёд по нижней дуге
        for r, c, ch in [
            (11, 4, "i"),
            (11, 11, "i"),
            (12, 5, "i"),
            (12, 6, "W"),
            (12, 9, "W"),
            (12, 10, "i"),
            (13, 6, "W"),
            (13, 7, "i"),
            (13, 8, "i"),
            (13, 9, "W"),
            (14, 7, "W"),
            (14, 8, "W"),
        ]:
            g[r][c] = ch
    return ["".join(row) for row in g]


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


def main():
    assert len(BASE) == 16 and all(len(r) == 16 for r in BASE)
    mcmeta = json.dumps(
        {
            "pack": {
                "pack_format": PACK_FORMAT,
                "description": "Horseshoes 16x16 (6 materials x 4 variants)",
            }
        },
        indent=2,
    ).encode("utf-8")

    count = 0
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("pack.mcmeta", mcmeta)
        for mat, base_pal in MATERIALS.items():
            for var in ("plain", "feather", "lava", "water"):
                pal = dict(base_pal)
                pal.update(VARIANT_COLORS.get(var, {}))
                grid = apply_variant(BASE, var)
                name = (
                    f"horseshoe_{mat}.png"
                    if var == "plain"
                    else f"horseshoe_{mat}_{var}.png"
                )
                arc_path = f"assets/{NAMESPACE}/textures/item/{name}"
                z.writestr(arc_path, png_bytes(grid, pal))
                count += 1
    print(f"OK: {count} PNG -> {ZIP_PATH}")


if __name__ == "__main__":
    main()
