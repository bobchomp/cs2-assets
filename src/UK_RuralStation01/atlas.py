"""Texture atlas for UK_RuralStation01 (2048 px, 4x4 cells of 512 px).

Every cell is a tileable material swatch covering CELL_M metres (per axis). Geometry maps
faces into a cell, repeating per tile (overlapping UVs are allowed on the main mesh).
Cells are generated at INNER px and wrap-padded so mip-mapping doesn't bleed across seams.
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SIZE, GRID = 2048, 4
CELL_PX = SIZE // GRID
PAD = 8
INNER = CELL_PX - 2 * PAD

# name: (col, row, metres covered by one tile (u, v))
CELLS = {
    "brick":    (0, 0, (2.0, 2.0)),
    "stone":    (1, 0, (2.0, 2.0)),
    "slate":    (2, 0, (2.0, 2.0)),
    "boards":   (3, 0, (2.0, 2.0)),
    "paint":    (0, 1, (2.0, 2.0)),   # off-white paint, colour-masked (R) -> livery colour
    "tarmac":   (1, 1, (4.0, 4.0)),
    "coping":   (2, 1, (2.0, 1.0)),   # platform edge slab, u along the edge, v across (track side at v=1)
    "engbrick": (3, 1, (2.0, 2.0)),   # blue engineering brick (platform walls)
    "valance":  (0, 2, (2.0, 0.6)),   # serrated boards with alpha cut-out, colour-masked (G)
    "white":    (1, 2, (2.0, 2.0)),   # window frames, sills
    "door":     (2, 2, (1.2, 2.3)),   # one panelled door per tile, colour-masked (R)
    "lattice":  (3, 2, (2.0, 1.2)),   # iron lattice parapet, alpha, colour-masked (R)
    "concrete": (0, 3, (2.0, 2.0)),
    "sign":     (1, 3, (4.0, 0.9)),   # station name board
    "timber":   (2, 3, (2.0, 2.0)),   # dark stained timber (deck, benches, brackets)
    "iron":     (3, 3, (2.0, 2.0)),   # left half terracotta (chimney pots), right half black iron
}

STATION_NAME = "ASHCOMBE"
FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def rng(seed):
    return np.random.default_rng(seed)


def value_noise(n, cells, seed, octaves=4):
    """Tileable value noise, n x n, in 0..1."""
    r = rng(seed)
    out = np.zeros((n, n), np.float32)
    amp = tot = 0.0
    amp = 1.0
    for o in range(octaves):
        c = cells * 2 ** o
        g = r.random((c, c)).astype(np.float32)
        g = np.tile(g, (3, 3))
        img = Image.fromarray((g * 255).astype(np.uint8)).resize((n * 3, n * 3), Image.BICUBIC)
        out += amp * (np.asarray(img, np.float32)[n:2 * n, n:2 * n] / 255)
        tot += amp
        amp *= 0.5
    return out / tot


def blank(n=INNER):
    return {
        "rgb": np.zeros((n, n, 3), np.float32),
        "alpha": np.ones((n, n), np.float32),
        "height": np.zeros((n, n), np.float32),
        "metal": np.zeros((n, n), np.float32),
        "coat": np.zeros((n, n), np.float32),
        "gloss": np.full((n, n), 0.2, np.float32),
        "mask": np.zeros((n, n, 3), np.float32),  # ControlMask R,G,B
        "snow": np.zeros((n, n), np.float32),
    }


def coursed(n, cols, rows, joint, base_rgb, var, mortar_rgb, seed, offset=0.5, bevel=0.6):
    """Running-bond blocks (bricks/stone/slates). cols per row, rows per tile, both tile cleanly."""
    c = blank(n)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    rowf = yy / n * rows
    row = np.floor(rowf).astype(int)
    shift = (row % 2) * offset
    colf = xx / n * cols + shift
    col = np.floor(colf).astype(int) % cols
    fx, fy = colf - np.floor(colf), rowf - row
    jx, jy = joint * cols / n, joint * rows / n
    edge = np.minimum(np.minimum(fx, 1 - fx) / jx, np.minimum(fy, 1 - fy) / jy)
    block = np.clip(edge - 0.5, 0, 1)
    r = rng(seed)
    tint = r.normal(0, var, (rows, cols, 3)).astype(np.float32)
    tone = r.normal(0, var * 1.5, (rows, cols)).astype(np.float32)
    rgb = np.array(base_rgb, np.float32) + tint[row % rows, col] + tone[row % rows, col, None]
    grain = value_noise(n, 16, seed + 1)[..., None]
    rgb = rgb * (0.85 + 0.3 * grain)
    mortar = np.array(mortar_rgb, np.float32) * (0.9 + 0.2 * value_noise(n, 32, seed + 2)[..., None])
    c["rgb"] = rgb * block[..., None] + mortar * (1 - block[..., None])
    c["height"] = np.clip(edge * bevel, 0, 1) * 0.6 + grain[..., 0] * 0.15
    return c


def boards(n, count, base_rgb, seed, vertical=True, groove=0.05):
    c = blank(n)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    t = (xx if vertical else yy) / n * count
    f = t - np.floor(t)
    g = np.clip(np.minimum(f, 1 - f) / groove, 0, 1)
    wood = value_noise(n, 8, seed)
    streak = value_noise(n, 64, seed + 3)
    rgb = np.array(base_rgb, np.float32) * (0.9 + 0.12 * wood[..., None] + 0.05 * streak[..., None])
    c["rgb"] = rgb * (0.55 + 0.45 * g[..., None])
    c["height"] = g * 0.5 + streak * 0.05
    return c


def paint_swatch(n, rgb, seed, gloss=0.55):
    c = blank(n)
    nz = value_noise(n, 12, seed)
    c["rgb"][:] = np.array(rgb, np.float32) * (0.95 + 0.08 * nz[..., None])
    c["height"] = nz * 0.04
    c["gloss"][:] = gloss
    c["coat"][:] = 0.15
    return c


def make_cells():
    n = INNER
    cells = {}
    # Red brick, 9 x 24 courses per 2 m (bricks ~222 x 83 mm incl. joint)
    cells["brick"] = coursed(n, 9, 24, 3.0, (0.52, 0.25, 0.17), 0.025, (0.62, 0.58, 0.52), 11)
    cells["brick"]["gloss"][:] = 0.12
    # Buff sandstone ashlar, 4 x 6 per 2 m
    s = coursed(n, 4, 6, 3.0, (0.74, 0.67, 0.52), 0.01, (0.66, 0.62, 0.55), 21, bevel=0.3)
    s["rgb"] *= (0.9 + 0.15 * value_noise(n, 24, 22)[..., None])
    s["gloss"][:] = 0.1
    cells["stone"] = s
    # Welsh slate, 8 x 10 per 2 m, dark blue-grey
    sl = coursed(n, 8, 10, 2.0, (0.21, 0.22, 0.25), 0.006, (0.08, 0.08, 0.09), 31, offset=0.5, bevel=0.9)
    sl["gloss"][:] = 0.35
    cells["slate"] = sl
    # Vertical tongue-and-groove boarding, cream; colour mask G
    b = boards(n, 13, (0.86, 0.8, 0.64), 41)
    b["gloss"][:] = 0.4
    b["mask"][..., 1] = 1.0
    cells["boards"] = b
    # Off-white paint, colour mask R (livery colour applied by colour variations)
    p = paint_swatch(n, (0.85, 0.85, 0.82), 51)
    p["mask"][..., 0] = 1.0
    cells["paint"] = p
    # Platform tarmac
    t = blank(n)
    agg = value_noise(n, 128, 61, 2)
    big = value_noise(n, 6, 62)
    t["rgb"][:] = (0.17 + 0.08 * agg[..., None] + 0.05 * big[..., None]) * np.array((1, 1, 1.04), np.float32)
    t["height"] = agg * 0.2
    t["gloss"][:] = 0.12
    cells["tarmac"] = t
    # Coping: concrete slab, white edge (v near 1 = track side), yellow line near the inner edge
    cp = coursed(n, 2, 1, 2.0, (0.66, 0.65, 0.62), 0.01, (0.4, 0.4, 0.4), 71, offset=0.0, bevel=0.2)
    yy = np.mgrid[0:n, 0:n][0] / n            # 0 at top of image = v 1 (track side)
    cp["rgb"][yy < 0.12] = (0.92, 0.92, 0.9)
    yellow = (yy > 0.78) & (yy < 0.86)
    cp["rgb"][yellow] = (0.9, 0.75, 0.1)
    cp["gloss"][:] = 0.15
    cells["coping"] = cp
    # Blue engineering brick
    eb = coursed(n, 9, 24, 3.0, (0.2, 0.2, 0.24), 0.02, (0.45, 0.44, 0.42), 81)
    eb["gloss"][:] = 0.3
    cells["engbrick"] = eb
    # Valance: 13 boards per 2 m, each with a V-pointed bottom, cut by alpha
    v = boards(n, 13, (0.88, 0.84, 0.7), 91)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
    f = (xx / n * 13) % 1.0
    point = 0.35 * (1 - np.abs(f - 0.5) * 2)  # depth of the V tip, as a fraction of height
    hole_x = ((xx / n * 13) % 1.0)
    v["alpha"] = (yy / n < 0.65 + point).astype(np.float32)
    v["alpha"][(yy / n > 0.18) & (yy / n < 0.28) & (np.abs(hole_x - 0.5) < 0.12)] = 0.0  # pierced hole
    v["mask"][..., 1] = 1.0
    v["gloss"][:] = 0.4
    cells["valance"] = v
    # White paint (window frames, sills, barge boards)
    w = paint_swatch(n, (0.9, 0.9, 0.87), 101)
    cells["white"] = w
    # Panelled door, colour mask R
    d = paint_swatch(n, (0.8, 0.8, 0.77), 111)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    panels = [(0.12, 0.88, 0.06, 0.4), (0.12, 0.88, 0.48, 0.94)]  # x0,x1,y0,y1 (image coords)
    h = np.zeros((n, n), np.float32)
    for x0, x1, y0, y1 in panels:
        inside = (xx > x0) & (xx < x1) & (yy > y0) & (yy < y1)
        ed = np.minimum.reduce([xx - x0, x1 - xx, yy - y0, y1 - yy])
        h += np.where(inside, np.clip(ed * 30, 0, 1), 0)
    d["height"] = 1 - h * 0.8
    d["rgb"][(xx > 0.82) & (xx < 0.88) & (np.abs(yy - 0.47) < 0.02)] = (0.75, 0.6, 0.25)  # brass handle
    d["mask"][..., 0] = 1.0
    cells["door"] = d
    # Lattice: diagonal flat bars + top/bottom rails, alpha cut-out, colour mask R
    la = paint_swatch(n, (0.8, 0.8, 0.77), 121)
    yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) / n
    k = 5  # diamonds per tile width
    d1 = np.abs(((xx * k + yy * 2) % 1.0) - 0.5) > 0.42
    d2 = np.abs(((xx * k - yy * 2) % 1.0) - 0.5) > 0.42
    rails = (yy < 0.08) | (yy > 0.92)
    la["alpha"] = (d1 | d2 | rails).astype(np.float32)
    la["mask"][..., 0] = 1.0
    cells["lattice"] = la
    # Concrete
    co = blank(n)
    nz = value_noise(n, 24, 131)
    co["rgb"][:] = (0.6 + 0.1 * nz[..., None]) * np.array((1, 0.99, 0.96), np.float32)
    co["height"] = value_noise(n, 96, 132, 2) * 0.15
    co["gloss"][:] = 0.12
    cells["concrete"] = co
    # Name board: dark green with cream serif letters and a cream border
    sg = paint_swatch(n, (0.07, 0.22, 0.14), 141, gloss=0.6)
    wide = Image.new("L", (n * 4, int(n * 0.9)), 0)
    dr = ImageDraw.Draw(wide)
    dr.rectangle([12, 12, n * 4 - 13, int(n * 0.9) - 13], outline=255, width=14)
    font = ImageFont.truetype(FONT_SERIF, int(n * 0.55))
    dr.text((n * 2, int(n * 0.45)), STATION_NAME, fill=255, font=font, anchor="mm")
    ink = np.asarray(wide.resize((n, n), Image.LANCZOS), np.float32)[..., None] / 255
    sg["rgb"] = sg["rgb"] * (1 - ink) + np.array((0.9, 0.86, 0.72), np.float32) * ink
    cells["sign"] = sg
    # Dark stained timber
    tb = boards(n, 10, (0.3, 0.2, 0.13), 151, vertical=False)
    tb["gloss"][:] = 0.25
    cells["timber"] = tb
    # Terracotta (left half) / black cast iron (right half)
    ir = paint_swatch(n, (0.08, 0.08, 0.09), 161, gloss=0.45)
    tc = coursed(n, 1, 6, 1.0, (0.6, 0.3, 0.18), 0.02, (0.45, 0.22, 0.14), 162, offset=0, bevel=0.3)
    ir["rgb"][:, : n // 2] = tc["rgb"][:, : n // 2]
    ir["gloss"][:, : n // 2] = 0.15
    cells["iron"] = ir
    return cells


def assemble(cells):
    """Pack swatches into full-size arrays with wrap padding."""
    s = SIZE
    out = {k: np.zeros((s, s, 3) if k in ("rgb", "mask") else (s, s), np.float32)
           for k in ("rgb", "alpha", "height", "metal", "coat", "gloss", "mask", "snow")}
    for name, (col, row, _) in CELLS.items():
        c = cells[name]
        y0, x0 = row * CELL_PX, col * CELL_PX
        for k, arr in c.items():
            pad = ((PAD, PAD), (PAD, PAD)) + (((0, 0),) if arr.ndim == 3 else ())
            out[k][y0:y0 + CELL_PX, x0:x0 + CELL_PX] = np.pad(arr, pad, mode="wrap")
    return out


def normal_from_height(h, strength=3.0):
    dx = np.roll(h, -1, 1) - np.roll(h, 1, 1)
    dy = np.roll(h, 1, 0) - np.roll(h, -1, 0)  # OpenGL: +V = up the image
    n = np.dstack([-dx * strength, -dy * strength, np.ones_like(h)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    return n * 0.5 + 0.5


def save(folder, prefix):
    from pathlib import Path
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    a = assemble(make_cells())
    def write(arr, mode, suffix):
        Image.fromarray((np.clip(arr, 0, 1) * 255 + 0.5).astype(np.uint8), mode).save(
            folder / f"{prefix}_{suffix}.png", optimize=True)
    write(np.dstack([a["rgb"], a["alpha"]]), "RGBA", "BaseColor")
    write(np.dstack([a["mask"], a["snow"]]), "RGBA", "ControlMask")
    write(np.dstack([a["metal"], a["coat"], np.zeros_like(a["metal"]), a["gloss"]]), "RGBA", "MaskMap")
    write(normal_from_height(a["height"]), "RGB", "Normal")


def uv_tile(name):
    """(u0, v0, u1, v1) of a cell's inner (tileable) area and its tile size in metres."""
    col, row, metres = CELLS[name]
    u0 = (col * CELL_PX + PAD) / SIZE
    u1 = ((col + 1) * CELL_PX - PAD) / SIZE
    v1 = 1 - (row * CELL_PX + PAD) / SIZE
    v0 = 1 - ((row + 1) * CELL_PX - PAD) / SIZE
    return (u0, v0, u1, v1), metres


if __name__ == "__main__":
    import sys
    save(sys.argv[1], sys.argv[2])
