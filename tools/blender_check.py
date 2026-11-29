"""Geometry checks for a CS2 asset folder, run with Blender's Python (bpy).

Usage: python tools/blender_check.py assets/<AssetName>
   or: blender -b -P tools/blender_check.py -- assets/<AssetName>

Reports triangle counts, material counts, LOD ratios, bounds and pivot for every FBX.
"""
import sys
from pathlib import Path

import bpy

SUBMESH = {"Win", "Wim", "Gls", "Gra", "Wat"}


def load(fbx: Path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(fbx))
    objs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    tris = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in objs)
    mats = {m.name for o in objs for m in o.data.materials if m}
    pts = [o.matrix_world @ v.co for o in objs for v in o.data.vertices]
    lo = [min(p[i] for p in pts) for i in range(3)] if pts else [0] * 3
    hi = [max(p[i] for p in pts) for i in range(3)] if pts else [0] * 3
    return tris, mats, lo, hi


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    folder = Path(args[0])
    name = folder.name
    errors, info = [], {}
    for fbx in sorted(folder.glob("*.fbx")):
        tris, mats, lo, hi = load(fbx)
        suffix = fbx.stem[len(name):].lstrip("_")
        is_sub = suffix.split("_")[-1] in SUBMESH
        info[suffix or "main"] = tris
        size = [round(hi[i] - lo[i], 2) for i in range(3)]
        print(f"{fbx.name}: {tris} tris, materials={sorted(mats)}, size={size}, min={[round(v, 2) for v in lo]}")
        if is_sub and mats:
            errors.append(f"{fbx.name}: sub-meshes must have no material")
        if not is_sub:
            if len(mats) != 1:
                errors.append(f"{fbx.name}: expected exactly 1 material, found {len(mats)}")
            elif mats - {fbx.stem, fbx.stem + "_Mtl"}:
                errors.append(f"{fbx.name}: material must be named {fbx.stem} or {fbx.stem}_Mtl")
            if abs(lo[2]) > 0.01:
                print(f"WARN  {fbx.name}: lowest point is z={lo[2]:.2f}; ground should be 0 (ok if underground part is intended)")
    main_t = info.get("main")
    if main_t and "LOD1" in info and info["LOD1"] >= main_t * 0.5:
        errors.append(f"LOD1 has {info['LOD1']} tris, target < 50% of main ({main_t})")
    if info.get("LOD2", 0) > 500:
        errors.append(f"LOD2 has {info['LOD2']} tris, max 500")
    for e in errors:
        print("ERROR", e)
    print(f"{name}: {len(errors)} geometry error(s)")
    sys.exit(1 if errors else 0)


main()
