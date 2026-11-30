#!/usr/bin/env python3
"""Check a CS2 asset folder against docs/CS2_ASSET_REFERENCE.md (official wiki rules).

Usage: python3 tools/validate_asset.py <AssetFolder> [--type building|prop|decal|surface]

Checks file naming, required meshes/textures (including ones provided through settings.json
texture sharing), PNG size rules, one resolution per texture set, emissive pipeline
exclusivity and FBX headers. Geometry checks live in tools/blender_check.py.
"""
import argparse
import json
import re
import struct
import sys
from pathlib import Path

MAPS = r"BaseColor|ControlMask|MaskMap|Normal|Emissive[0-3]?|EmissiveID[0-3]"
SUBS = {"Win", "Wim", "Gls", "Gra", "Wat"}
REQUIRED = {
    "building": {"BaseColor", "ControlMask", "MaskMap", "Normal"},
    "prop": {"BaseColor", "ControlMask", "MaskMap", "Normal"},
    "decal": {"BaseColor"},
    "surface": {"BaseColor", "MaskMap", "Normal"},
}
SIZES = {"building": (512, 4096), "prop": (512, 4096), "decal": (512, 4096), "surface": (512, 2048)}


def png_size(p: Path):
    head = p.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def fbx_version(p: Path):
    head = p.read_bytes()[:27]
    if not head.startswith(b"Kaydara FBX Binary"):
        return None
    return struct.unpack("<I", head[23:27])[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", type=Path)
    ap.add_argument("--type", default="building", choices=REQUIRED)
    a = ap.parse_args()
    folder, kind, name = a.folder, a.type, a.folder.name
    errors, warns = [], []
    if "_" in name:
        errors.append(f"asset name '{name}' contains '_': the CS2 importer splits names at underscores into "
                      "Theme_Name_Level_LotSize_Module_LOD_Material fields and skips the folder on an unknown "
                      "field (FormatException). Use e.g. '{}'".format(name.replace("_", "")))
    tex_re = re.compile(rf"^{re.escape(name)}(?:_(LOD[12]))?_({MAPS})\.png$")
    mesh_re = re.compile(rf"^{re.escape(name)}(?:_(LOD[12]))?(?:_(Win|Wim|Gls|Gra|Wat))?\.fbx$")

    # textures: lod -> {map: (w, h)}; shared ones come from settings.json
    tex = {None: {}, "LOD1": {}, "LOD2": {}}
    shared_main = {"LOD1": set(), "LOD2": set()}  # maps a LOD takes from the main texture set
    meshes = set()
    settings = {}

    sj = folder / "settings.json"
    if sj.exists():
        try:
            settings = json.loads(sj.read_text(encoding="utf-8-sig"))
        except json.JSONDecodeError as e:
            errors.append(f"settings.json: invalid JSON ({e})")
    for to, frm in (settings.get("sharedAssets") or {}).items():
        m = tex_re.match(to)
        if not m:
            errors.append(f"settings.json: shared target '{to}' doesn't follow naming")
            continue
        src = (folder / frm).resolve()
        if Path(frm).is_absolute():
            errors.append(f"settings.json: '{frm}' must be a relative path")
        if not src.exists():
            errors.append(f"settings.json: source '{frm}' not found")
            continue
        tex[m.group(1)][m.group(2)] = png_size(src)
        if m.group(1) and re.fullmatch(rf"(\.\./{re.escape(name)}/)?{re.escape(name)}_({MAPS})\.png", frm):
            shared_main[m.group(1)].add(m.group(2))
    if kind == "decal" and settings.get("materialTemplate") != "DefaultDecal":
        errors.append('decals need "materialTemplate": "DefaultDecal" in settings.json')

    for f in sorted(folder.iterdir()):
        if f.is_dir() or f.name.startswith(".") or f.name == "settings.json":
            continue
        ext = f.suffix.lower()
        if ext == ".png":
            m = tex_re.match(f.name)
            if not m:
                errors.append(f"{f.name}: bad texture name (want {name}[_LOD1|_LOD2]_<{MAPS}>.png, case exact)")
                continue
            size = png_size(f)
            if not size:
                errors.append(f"{f.name}: not a real PNG")
                continue
            tex[m.group(1)][m.group(2)] = size
        elif ext == ".fbx":
            m = mesh_re.match(f.name)
            if not m:
                errors.append(f"{f.name}: bad mesh name (want {name}[_LOD1|_LOD2][_Win|_Wim|_Gls|_Gra|_Wat].fbx)")
                continue
            meshes.add((m.group(1), m.group(2)))
            v = fbx_version(f)
            if v is None:
                errors.append(f"{f.name}: not a binary FBX")
            elif v < 7500:
                warns.append(f"{f.name}: FBX {v} (wiki asks for 2018/7.5; confirm Blender's 7.4 in-game)")
        else:
            warns.append(f"{f.name}: unexpected file")

    # meshes
    if kind == "surface":
        if meshes:
            warns.append("surfaces have no mesh; FBX files will be ignored")
    else:
        if (None, None) not in meshes:
            errors.append(f"missing main mesh {name}.fbx")
        need_lods = {"building": ["LOD1", "LOD2"], "prop": ["LOD1"]}.get(kind, [])
        for lod in need_lods:
            if (lod, None) not in meshes:
                errors.append(f"{kind}s need {name}_{lod}.fbx")
        if kind == "prop" and ("LOD2", None) not in meshes:
            warns.append("no LOD2: the prop will disappear at distance")
        for lod, sub in meshes:
            if sub and (None, sub) not in meshes:
                errors.append(f"{name}_{lod}_{sub}.fbx has no main {name}_{sub}.fbx")
        for _, sub in [m for m in meshes if m[0] is None and m[1] and m[1] != "Wim"]:
            if ("LOD1", None) in meshes and ("LOD1", sub) not in meshes:
                warns.append(f"LOD1 usually needs {name}_LOD1_{sub}.fbx too")
        if kind == "decal" and len(meshes) > 1:
            errors.append("decals are a single main mesh, no sub-meshes or LODs")

    # textures per set
    lo, hi = SIZES[kind]
    for lod, maps in tex.items():
        if lod and (lod, None) not in meshes:
            if maps:
                warns.append(f"{lod} textures present but no {name}_{lod}.fbx")
            continue
        if lod is None or maps or lod == "LOD1":
            label = f"{name}_{lod}" if lod else name
            for req in REQUIRED[kind] - maps.keys():
                errors.append(f"missing {label}_{req}.png (or a settings.json share)")
        set_lo, set_hi = (512, 1024) if lod == "LOD2" else (lo, hi)
        sizes = {s for s in maps.values() if s}
        for mp, s in maps.items():
            if not s or (lod and mp in shared_main[lod]):  # wiki: LOD2 may reuse the main textures
                continue
            w, h = s
            if w & (w - 1) or h & (h - 1):
                errors.append(f"{mp} ({lod or 'main'}): {w}x{h} not power-of-two")
            if min(w, h) < set_lo or max(w, h) > set_hi:
                errors.append(f"{mp} ({lod or 'main'}): {w}x{h} outside {set_lo}-{set_hi}")
        if len(sizes) > 1:
            errors.append(f"{lod or 'main'} texture set mixes resolutions {sorted(sizes)}")
        single = "Emissive" in maps
        multi = sorted(k for k in maps if re.fullmatch(r"Emissive\d", k))
        if single and multi:
            errors.append(f"{lod or 'main'}: use single Emissive OR Emissive0-3 pairs, not both")
        for k in multi:
            if f"EmissiveID{k[-1]}" not in maps:
                errors.append(f"{lod or 'main'}: {k} has no matching EmissiveID{k[-1]}")
        for k in (k for k in maps if k.startswith("EmissiveID")):
            if f"Emissive{k[-1]}" not in maps:
                errors.append(f"{lod or 'main'}: {k} has no matching Emissive{k[-1]}")

    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"{name} ({kind}): {len(errors)} error(s), {len(warns)} warning(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
