#!/usr/bin/env python3
"""Check a CS2 asset folder against docs/CS2_ASSET_REFERENCE.md.

Usage: python3 tools/validate_asset.py assets/<AssetName> [--type building|prop|surface|decal]

Checks file naming, required files, PNG power-of-two sizes and limits, and FBX version.
Triangle counts are checked by tools/blender_check.py (needs Blender's bpy module).
"""
import argparse
import struct
import sys
from pathlib import Path

TEXTURES = {"BaseColor", "Normal", "MaskMap", "ControlMask", "Emissive"}
REQUIRED_TEX = {
    "building": {"BaseColor", "Normal", "MaskMap"},
    "prop": {"BaseColor", "Normal", "MaskMap"},
    "surface": {"BaseColor", "Normal", "MaskMap"},
    "decal": {"BaseColor"},
}
SUBMESH = {"Win", "Wim", "Gls", "Gra", "Wat"}
LODS = {"LOD1", "LOD2"}
SIZE = {"building": (512, 4096), "surface": (512, 2048), "decal": (1, 4096), "prop": (1, 8192)}


def png_size(p: Path):
    with p.open("rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def fbx_version(p: Path):
    with p.open("rb") as f:
        head = f.read(27)
    if not head.startswith(b"Kaydara FBX Binary"):
        return "ascii"
    return struct.unpack("<I", head[23:27])[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", type=Path)
    ap.add_argument("--type", default="building", choices=REQUIRED_TEX)
    a = ap.parse_args()
    name = a.folder.name
    errors, warns = [], []
    textures, lods, meshes = set(), set(), []

    for f in sorted(a.folder.iterdir()):
        if f.is_dir() or f.name.startswith("."):
            continue
        stem, ext = f.stem, f.suffix.lower()
        if ext not in (".fbx", ".png", ".json"):
            warns.append(f"{f.name}: unexpected file type")
            continue
        if ext == ".json":
            continue
        if not (stem == name or stem.startswith(name + "_")):
            errors.append(f"{f.name}: must be '{name}' or start with '{name}_' (case sensitive)")
            continue
        parts = stem[len(name):].lstrip("_").split("_") if stem != name else []
        if ext == ".png":
            tex = parts[-1] if parts else ""
            if tex not in TEXTURES:
                errors.append(f"{f.name}: unknown texture suffix '{tex}' (expected one of {sorted(TEXTURES)})")
            if "LOD2" not in parts:
                textures.add(tex)
            size = png_size(f)
            if not size:
                errors.append(f"{f.name}: not a real PNG")
                continue
            w, h = size
            if w & (w - 1) or h & (h - 1):
                errors.append(f"{f.name}: {w}x{h} is not power-of-two")
            lo, hi = (512, 1024) if "LOD2" in parts else SIZE[a.type]
            if max(w, h) > hi or min(w, h) < lo:
                warns.append(f"{f.name}: {w}x{h} outside recommended {lo}-{hi}")
        else:
            meshes.append(f.name)
            for p in parts:
                if p in LODS:
                    lods.add(p)
                elif p not in SUBMESH:
                    warns.append(f"{f.name}: suffix '{p}' is not a known LOD/sub-mesh suffix")
            v = fbx_version(f)
            if v == "ascii":
                warns.append(f"{f.name}: ASCII FBX; export binary")
            elif v < 7500:
                warns.append(f"{f.name}: FBX {v} (wiki asks for 2018/7.5; Blender writes 7.4, verify in-game)")

    if f"{name}.fbx" not in meshes and a.type not in ("surface",):
        errors.append(f"missing main mesh {name}.fbx")
    for t in REQUIRED_TEX[a.type] - textures:
        errors.append(f"missing texture {name}_{t}.png")
    if a.type == "building":
        for l in LODS - lods:
            errors.append(f"buildings need {name}_{l}.fbx")
    if a.type == "prop" and "LOD1" not in lods:
        errors.append(f"props need {name}_LOD1.fbx")

    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{name}: {len(errors)} error(s), {len(warns)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
