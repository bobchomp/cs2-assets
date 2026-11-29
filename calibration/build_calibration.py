"""Build the CS2 calibration pack: one labelled 8 m test cube per export variant.

Run: <python-with-bpy> calibration/build_calibration.py
Output: calibration/ProjectFiles/CS2Calib/CS2Calib_{A,B,C}/  (batch-import the CS2Calib folder)
See docs/CALIBRATION.md for what to check in-game.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import numpy as np  # noqa: E402

import cs2kit as K  # noqa: E402
import cs2tex as T  # noqa: E402

OUT = ROOT / "calibration" / "ProjectFiles" / "CS2Calib"
S, H = 1024, 4.0  # atlas px, cube half-size in metres
CELLS = {"front": (0, 0), "back": (1, 0), "left": (2, 0), "right": (3, 0),
         "top": (0, 1), "bottom": (1, 1), "marker": (2, 1)}


def rect(name, pad=0.02):
    c, r = CELLS[name]
    return K.cell_rect(c, r, 4, 4, pad)


def room_rect(col, row, w=0.128, h=0.16):
    """Window UV rect centred in room-grid cell (col,row), row 0 = top (Always on = 0,0)."""
    cu, cv = (col + 0.5) * 0.2, 1 - (row + 0.5) * 0.2
    return (cu - w / 2, cv - h / 2, cu + w / 2, cv + h / 2)


def textures(variant):
    t = T.TextureSet(S)
    cell = S // 4
    labels = []
    colours = {"front": (0.35, 0.45, 0.65), "back": (0.75, 0.68, 0.55), "left": (0.92, 0.92, 0.92),
               "right": (0.18, 0.18, 0.2), "top": (0.4, 0.6, 0.4), "bottom": (0.5, 0.3, 0.3),
               "marker": (0.95, 0.8, 0.1)}
    for name, rgb in colours.items():
        ys, xs = t.region(rect(name, 0))
        T.paint(t.base, ys, xs, rgb)
    def centre(name, dx=0.5, dy=0.5):
        c, r = CELLS[name]
        return (c * cell + dx * cell, r * cell + dy * cell)
    labels += [("FRONT", centre("front", dy=0.2), 34), (f"variant {variant}", centre("front", dy=0.38), 22),
               ("BACK", centre("back", dy=0.12), 30), ("bump: raised?", centre("back", dy=0.62), 18),
               ("SHINY | MATTE", centre("back", dy=0.88), 20),
               ("LEFT", centre("left", dy=0.15), 30), ("R   G   B", centre("left", dy=0.85), 26),
               ("RIGHT", centre("right", dy=0.15), 30), ("GLOW", centre("right", dy=0.85), 26),
               ("TOP", centre("top", dy=0.25), 34), (variant, centre("top", dy=0.5), 60),
               ("v FRONT v", centre("top", dy=0.85), 24),
               ("BOTTOM", centre("bottom"), 30), ("L", centre("marker"), 120)]
    ink = T.text_layer(S, labels)[..., None]
    lum = t.base[..., :3].mean(axis=2, keepdims=True)
    text_rgb = np.where(lum < 0.45, 0.97, 0.04)  # light text on dark faces, dark on light
    t.base[..., :3] = t.base[..., :3] * (1 - ink) + text_rgb * ink

    # Bump dome on the back face (normal map test)
    ys, xs = t.region(rect("back", 0))
    yy, xx = np.mgrid[ys, xs]
    cy, cx = (ys.start + ys.stop) / 2 - cell * 0.1, (xs.start + xs.stop) / 2
    r = np.hypot(yy - cy, xx - cx) / (cell * 0.22)
    t.height[ys, xs] = np.clip(1 - r ** 2, 0, None) * 6
    # Shiny | matte halves on the lower back face
    lower = slice(ys.start + int(cell * 0.7), ys.stop)
    half = (xs.start + xs.stop) // 2
    t.mask[lower, xs.start:half] = (1.0, 0.0, 0.0, 0.95)
    t.mask[lower, half:xs.stop] = (0.0, 0.0, 0.0, 0.0)

    # ControlMask stripes on the left face
    ys, xs = t.region(rect("left", 0))
    third = (xs.stop - xs.start) // 3
    band = slice(ys.start + int(cell * 0.3), ys.start + int(cell * 0.75))
    for i in range(3):
        sl = slice(xs.start + i * third + 8, xs.start + (i + 1) * third - 8)
        t.control[band, sl, i] = 1.0
        t.base[band, sl, :3] = 0.9  # light so the tint shows

    # Emissive square on the right face
    e = t.ensure_emissive()
    ys, xs = t.region(rect("right", 0))
    sq = (slice(ys.start + int(cell * 0.3), ys.start + int(cell * 0.7)),
          slice(xs.start + int(cell * 0.3), xs.start + int(cell * 0.7)))
    e[sq] = (1.0, 0.55, 0.1)
    t.base[sq[0], sq[1], :3] = (1.0, 0.7, 0.3)
    return t


def lod2_textures(variant):
    t = T.TextureSet(512)
    t.base[..., :3] = (0.55, 0.2, 0.6)
    ink = T.text_layer(512, [("LOD2", (256, 200), 120), (variant, (256, 360), 140)])
    t.base[ink > 0.5, :3] = 1.0
    return t


def cube(builder, full_uv=None):
    sides = {s: full_uv or rect(s) for s in ("front", "back", "left", "right", "top", "bottom")}
    builder.box((-H, -H, 0), (H, H, 2 * H), sides)


def build(variant):
    name = f"CS2Calib_{variant}"
    folder = OUT / name
    K.reset()

    main = K.MeshBuilder()
    cube(main)
    # 1 m marker cube at the front-left corner, outside the front face (mirroring check)
    main.box((-H, -H - 1, 0), (-H + 1, -H, 1), {s: rect("marker") for s in
                                                ("front", "left", "right", "top", "back")})
    main_obj = main.to_object(name)

    lod1 = K.MeshBuilder()
    cube(lod1)
    lod1_obj = lod1.to_object(name + "_LOD1")

    lod2 = K.MeshBuilder()
    cube(lod2, full_uv=(0, 0, 1, 1))
    lod2_obj = lod2.to_object(name + "_LOD2")

    def windows(obj_name):
        w = K.MeshBuilder()
        y = -H - 0.03
        layout = [((-3.0, 3.2), (0, 0)),   # top-left: ALWAYS ON
                  ((1.4, 3.2), (1, 0)),    # top-right: room 01
                  ((-3.0, 0.8), (2, 2)),   # bottom-left: room 12
                  ((1.4, 0.8), (4, 4))]    # bottom-right: ALWAYS OFF
        for (x, z), (c, r) in layout:
            w.quad((x, y, z), (x + 1.6, y, z), (x + 1.6, y, z + 2), (x, y, z + 2), room_rect(c, r))
        return w.to_object(obj_name, material=False)

    win = windows(name + "_Win")
    lod1_win = windows(name + "_LOD1_Win")

    for obj in (main_obj, lod1_obj, lod2_obj, win, lod1_win):
        K.export_fbx(obj, folder, variant)
    textures(variant).save(folder, name)
    lod2_textures(variant).save(folder, name + "_LOD2")
    shared = {f"{name}_LOD1_{m}.png": f"{name}_{m}.png"
              for m in ("BaseColor", "ControlMask", "MaskMap", "Normal", "Emissive")}
    (folder / "settings.json").write_text(json.dumps({"sharedAssets": shared}, indent=2) + "\n")
    print(name, {o.name: K.tris(o) for o in (main_obj, lod1_obj, lod2_obj, win)})


if __name__ == "__main__":
    for v in "ABC":
        build(v)
