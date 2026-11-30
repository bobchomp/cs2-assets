"""Texture atlas for the Ashcombe station assets (4096 px, 8x8 cells of 512 px).

Two kinds of cells:
  * tileable swatches: one tile covers CELLS[name][2] metres; geometry repeats it with
    overlapping UVs (trim-sheet style, allowed on the main mesh by the wiki);
  * unique decals (signs, posters, clock, doors...): geometry stretches the whole cell (or a
    sub-rect from SUBS) over one face.
Cells are drawn at INNER px and wrap-padded by PAD px so mip-mapping doesn't bleed.

Layers per cell: rgb, alpha (BaseColor A, clip at 50%), height (-> OpenGL normal), metal, coat,
gloss (MaskMap R/G/A), mask (ControlMask R/G/B), snow (ControlMask A, white = no snow), emit.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

SIZE, GRID = 4096, 8
CELL_PX = SIZE // GRID
PAD = 8
INNER = CELL_PX - 2 * PAD
N = INNER

STATION_NAME = "ASHCOMBE"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_COND = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"

# name: (col, row, metres per tile (u, v))
CELLS = {
    # row 0: masonry & roofing
    "brick": (0, 0, (2.0, 2.0)), "stone": (1, 0, (2.0, 2.0)), "slate": (2, 0, (2.0, 2.0)),
    "engbrick": (3, 0, (2.0, 2.0)), "lead": (4, 0, (2.0, 2.0)), "terracotta": (5, 0, (0.6, 0.6)),
    "tarmac": (6, 0, (4.0, 4.0)), "tarmac_cov": (7, 0, (4.0, 4.0)),
    # row 1: painted timber & iron (R = livery, G = cream)
    "paint": (0, 1, (2.0, 2.0)), "white": (1, 1, (2.0, 2.0)), "boards": (2, 1, (2.0, 2.0)),
    "valance": (3, 1, (2.0, 0.6)), "bargeboard": (4, 1, (2.0, 0.4)), "lattice": (5, 1, (2.0, 1.6)),
    "paling": (6, 1, (2.0, 1.2)), "iron": (7, 1, (2.0, 2.0)),
    # row 2: ground & structure
    "coping": (0, 2, (2.0, 1.0)), "concrete": (1, 2, (2.0, 2.0)), "tread": (2, 2, (2.0, 0.28)),
    "timber": (3, 2, (2.0, 2.0)), "soil": (4, 2, (1.0, 1.0)), "galv": (5, 2, (1.0, 1.0)),
    "flowers": (6, 2, (1.0, 0.45)), "spandrel": (7, 2, (1.0, 1.0)),
    # row 3: unique decals (stretched)
    "sign": (0, 3, (4.0, 0.9)), "frieze": (1, 3, (6.0, 0.5)), "enamel": (2, 3, (1.6, 1.6)),
    "posters": (3, 3, (2.0, 1.3)), "clock": (4, 3, (0.7, 0.7)), "lampglass": (5, 3, (0.3, 0.4)),
    "fire": (6, 3, (0.3, 0.3)), "bench_end": (7, 3, (0.6, 0.8)),
    # row 4: doors and notices
    "door": (0, 4, (1.2, 2.3)), "door2": (1, 4, (1.6, 2.05)), "warning": (2, 4, (0.9, 0.6)),
}

ENAMEL = ["BOOKING OFFICE", "WAITING ROOM", "PARCELS OFFICE", "GENTLEMEN",
          "LADIES", "WAY OUT", "STATION MASTER", "TO PLATFORM 2"]

# Sub-rects (fractions of the cell, image coords: x0, y0, x1, y1 with y down)
SUBS = {f"enamel{i}": (0.0, i / 8, 1.0, (i + 1) / 8) for i in range(8)}


# ---------------------------------------------------------------------------------------------
def rng(seed):
    return np.random.default_rng(seed)


def value_noise(n, cells, seed, octaves=4, persistence=0.5):
    """Tileable fractal value noise (n x n), 0..1."""
    r = rng(seed)
    out = np.zeros((n, n), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        c = max(1, int(cells * 2 ** o))
        g = np.tile(r.random((c, c)).astype(np.float32), (3, 3))
        img = Image.fromarray((g * 255).astype(np.uint8)).resize((n * 3, n * 3), Image.BICUBIC)
        out += amp * np.asarray(img, np.float32)[n:2 * n, n:2 * n] / 255
        tot += amp
        amp *= persistence
    return out / tot


def blur(a, radius):
    """Tileable gaussian blur of a 2D float array."""
    n = a.shape[0]
    f = np.fft.fftfreq(n)
    g = np.exp(-2 * (np.pi * radius) ** 2 * (f[:, None] ** 2 + f[None, :] ** 2))   # circular = tileable
    return np.real(np.fft.ifft2(np.fft.fft2(a) * g)).astype(np.float32)


def smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def cavity(height, radius=6, strength=1.2):
    """Ambient-occlusion-like darkening where the surface is lower than its surroundings."""
    return np.clip(1 - strength * np.clip(blur(height, radius) - height, 0, None), 0.45, 1)


def blank(n=N):
    return {
        "rgb": np.full((n, n, 3), 0.5, np.float32),
        "alpha": np.ones((n, n), np.float32),
        "height": np.zeros((n, n), np.float32),
        "metal": np.zeros((n, n), np.float32),
        "coat": np.zeros((n, n), np.float32),
        "gloss": np.full((n, n), 0.2, np.float32),
        "mask": np.zeros((n, n, 3), np.float32),
        "snow": np.zeros((n, n), np.float32),
        "emit": np.zeros((n, n, 3), np.float32),
    }


def courses_layout(n, metres, rows, row_lengths, row_offset, seed):
    """Generic coursed masonry. row_lengths(k, r) -> list of unit lengths (m) summing to metres[0].

    Returns (unit id map, kind map, fx, fy, unit length map) with fx/fy local 0..1 in the unit.
    """
    w, h = metres
    r = rng(seed)
    ids = np.zeros((n, n), np.int32)
    kind = np.zeros((n, n), np.int32)
    fx = np.zeros((n, n), np.float32)
    ulen = np.zeros((n, n), np.float32)
    xs = (np.arange(n) + 0.5) / n * w
    row_h = n / rows
    uid = 0
    for k in range(rows):
        lens = row_lengths(k, r)
        edges = np.concatenate([[0], np.cumsum([l for l, _ in lens])])
        off = row_offset(k, lens) % w
        x = (xs - off) % w
        idx = np.clip(np.searchsorted(edges, x, side="right") - 1, 0, len(lens) - 1)
        y0, y1 = int(round(k * row_h)), int(round((k + 1) * row_h))
        ids[y0:y1] = uid + idx
        kind[y0:y1] = np.array([kd for _, kd in lens])[idx]
        l = np.array([l for l, _ in lens])[idx]
        fx[y0:y1] = (x - edges[idx]) / l
        ulen[y0:y1] = l
        uid += len(lens)
    fy = (np.arange(n)[:, None] % row_h) / row_h * np.ones((1, n))
    return ids, kind, fx, fy.astype(np.float32), ulen


def joints(fx, fy, ulen, metres, rows, joint_m, n):
    """Distance-to-joint field (0 in the joint, 1 well inside a unit)."""
    w, h = metres
    jx = joint_m / np.maximum(ulen, 1e-3)
    jy = joint_m / (h / rows)
    d = np.minimum(np.minimum(fx, 1 - fx) / jx, np.minimum(fy, 1 - fy) / jy)
    return d


# ---------------------------------------------------------------------------------------------
# masonry


def brick_flemish(seed=11):
    """Flemish bond, 24 courses x 6 bond units per 2 m: red stretchers, darker burnt headers."""
    m = (2.0, 2.0)
    S, H = 2.0 / 6 * 2 / 3, 2.0 / 6 / 3

    def row(k, r):
        return [(S, 0), (H, 1)] * 6

    def offset(k, lens):
        return (S / 2 + H / 2) * (k % 2) + S / 4
    ids, kind, fx, fy, ul = courses_layout(N, m, 24, row, offset, seed)
    d = joints(fx, fy, ul, m, 24, 0.010, N)
    r = rng(seed)
    nunits = ids.max() + 1
    tone = r.normal(0, 0.06, nunits).astype(np.float32)
    hue = r.normal(0, 0.025, (nunits, 3)).astype(np.float32)
    base = np.where(kind[..., None] == 1, np.array((0.36, 0.17, 0.13)), np.array((0.55, 0.26, 0.17)))
    rgb = base * (1 + tone[ids][..., None]) + hue[ids]
    # burnt-face sheen on some headers, sand-faced speckle, edge wear
    speck = value_noise(N, 96, seed + 1, 2)
    rgb *= 0.88 + 0.22 * speck[..., None]
    chips = (value_noise(N, 40, seed + 2, 3) > 0.68) & (d < 2.2)
    face = smooth(0.6, 1.6, d)
    face = np.where(chips, face * 0.6, face)
    mortar = np.array((0.6, 0.57, 0.5)) * (0.85 + 0.25 * value_noise(N, 48, seed + 3)[..., None])
    rgb = rgb * face[..., None] + mortar * (1 - face[..., None])
    height = face * 0.55 + speck * 0.08
    grime = value_noise(N, 3, seed + 4, 3)
    rgb *= (0.9 + 0.14 * grime[..., None]) * cavity(height, 4, 1.4)[..., None]
    c = blank()
    c.update(rgb=rgb.astype(np.float32), height=height)
    c["gloss"] = np.where(kind == 1, 0.3, 0.12).astype(np.float32) * face + 0.05
    return c


def engineering_brick(seed=81):
    m = (2.0, 2.0)
    S = 2.0 / 9

    def row(k, r):
        return [(S, 0)] * 9

    def offset(k, lens):
        return (S / 2) * (k % 2)
    ids, kind, fx, fy, ul = courses_layout(N, m, 24, row, offset, seed)
    d = joints(fx, fy, ul, m, 24, 0.009, N)
    r = rng(seed)
    tone = r.normal(0, 0.07, ids.max() + 1).astype(np.float32)
    rgb = np.array((0.19, 0.19, 0.23)) * (1 + tone[ids][..., None])
    sheen = value_noise(N, 20, seed + 1)
    rgb *= 0.9 + 0.2 * sheen[..., None]
    face = smooth(0.6, 1.5, d)
    mortar = np.array((0.48, 0.47, 0.45)) * (0.8 + 0.3 * value_noise(N, 48, seed + 2)[..., None])
    rgb = rgb * face[..., None] + mortar * (1 - face[..., None])
    # lime bloom streaks running down from joints
    streak = blur(value_noise(N, 64, seed + 3, 1) * (1 - face), 2)
    rgb += 0.12 * streak[..., None]
    c = blank()
    c.update(rgb=rgb.astype(np.float32), height=face * 0.5)
    c["gloss"] = (0.15 + 0.35 * face).astype(np.float32)
    return c


def ashlar(seed=21):
    """Buff sandstone, 6 courses per 2 m, random block lengths; tooled faces, chipped arrises."""
    m = (2.0, 2.0)

    def row(k, r):
        lens, left = [], 2.0
        while left > 0.95:
            l = float(r.uniform(0.45, 0.85))
            lens.append(l)
            left -= l
        lens[-1] += left
        return [(l, 0) for l in lens]

    def offset(k, lens):
        return 0.37 * k
    ids, kind, fx, fy, ul = courses_layout(N, m, 6, row, offset, seed)
    d = joints(fx, fy, ul, m, 6, 0.007, N)
    r = rng(seed)
    tone = r.normal(0, 0.035, ids.max() + 1).astype(np.float32)
    warm = r.normal(0, 0.02, ids.max() + 1).astype(np.float32)
    rgb = np.array((0.73, 0.66, 0.52)) * (1 + tone[ids][..., None])
    rgb[..., 0] += warm[ids]
    yy = np.mgrid[0:N, 0:N][0].astype(np.float32)
    tooling = 0.5 + 0.5 * np.sin((yy + value_noise(N, 8, seed + 1) * 30) * 1.7)   # fine horizontal tooling
    grain = value_noise(N, 64, seed + 2, 3)
    bed = value_noise(N, 6, seed + 3, 2)                                          # bedding stains
    rgb *= (0.86 + 0.1 * grain + 0.04 * tooling)[..., None] * (0.92 + 0.12 * bed[..., None])
    chips = (value_noise(N, 30, seed + 4, 3) > 0.66) & (d < 3)
    face = smooth(0.5, 2.5, d)
    face = np.where(chips, face * 0.5, face)
    mortar = np.array((0.68, 0.65, 0.58))
    rgb = rgb * face[..., None] + mortar * (1 - face[..., None])
    height = face * 0.5 + grain * 0.1 + tooling * 0.03
    rgb *= cavity(height, 5, 1.0)[..., None]
    c = blank()
    c.update(rgb=rgb.astype(np.float32), height=height)
    c["gloss"][:] = 0.08
    return c


def slate(seed=31):
    """Welsh slate: 10 courses (200 mm gauge) of random-width slates, overlap shadow, lichen."""
    m = (2.0, 2.0)

    def row(k, r):
        lens, left = [], 2.0
        while left > 0.33:
            l = float(r.uniform(0.2, 0.3))
            lens.append(l)
            left -= l
        lens[-1] += left
        return [(l, 0) for l in lens]

    def offset(k, lens):
        return 0.13 * (k % 2) + 0.04 * k
    ids, kind, fx, fy, ul = courses_layout(N, m, 10, row, offset, seed)
    r = rng(seed)
    nn = ids.max() + 1
    tone = r.normal(0, 0.05, nn).astype(np.float32)
    purple = r.normal(0, 0.015, nn).astype(np.float32)
    rgb = np.array((0.2, 0.21, 0.25)) * (1 + tone[ids][..., None])
    rgb[..., 0] += purple[ids]
    rgb[..., 2] += purple[ids] * 0.5
    # image y down = down the roof; slate tail (bottom edge) at fy -> 1. Irregular tail edge:
    jag = (value_noise(N, 64, seed + 1, 2) - 0.5) * 0.12
    tail = fy + jag
    gap = np.minimum(fx, 1 - fx) * ul / 0.004       # vertical joints, ~4 mm
    gapv = smooth(0.5, 1.0, gap)
    shadow = 1 - 0.55 * smooth(0.0, 0.18, 0.18 - fy) # dark band just below the course above
    thick = smooth(0.82, 0.98, tail)                 # bright tail edge
    split = value_noise(N, 80, seed + 2, 2)
    rgb *= (0.82 + 0.3 * split[..., None])
    rgb *= shadow[..., None] * (0.35 + 0.65 * gapv[..., None])
    rgb += 0.05 * thick[..., None]
    lichen = (value_noise(N, 120, seed + 3, 1) > 0.83) & (value_noise(N, 5, seed + 4) > 0.55)
    rgb[lichen] = rgb[lichen] * 0.5 + np.array((0.45, 0.45, 0.3)) * 0.5
    height = fy * 0.7 * gapv + split * 0.05
    c = blank()
    c.update(rgb=np.clip(rgb, 0, 1).astype(np.float32), height=height.astype(np.float32))
    c["gloss"] = (0.3 + 0.15 * split).astype(np.float32)
    return c


def lead_sheet(seed=41):
    c = blank()
    nz = value_noise(N, 10, seed)
    wr = value_noise(N, 40, seed + 1, 2)
    c["rgb"][:] = np.array((0.42, 0.45, 0.48)) * (0.85 + 0.2 * nz[..., None])
    xx = np.mgrid[0:N, 0:N][1]
    roll = smooth(0.0, 1.0, np.abs(((xx / N) * 3) % 1 - 0.5) * 10 - 4)  # welted seams
    c["height"] = wr * 0.15 + (1 - roll) * 0.4
    c["gloss"][:] = 0.3
    c["metal"][:] = 0.3
    return c


def terracotta(seed=51):
    """Chimney pots / ridge tiles (stretched over the part): clay with soot towards the top."""
    c = blank()
    yy = np.mgrid[0:N, 0:N][0] / N
    nz = value_noise(N, 12, seed)
    rgb = np.array((0.6, 0.31, 0.19)) * (0.85 + 0.25 * nz[..., None])
    soot = smooth(0.35, 0.0, yy) * (0.6 + 0.4 * value_noise(N, 20, seed + 1)[..., None][..., 0])
    rgb = rgb * (1 - 0.75 * soot[..., None])
    c["rgb"] = rgb.astype(np.float32)
    c["height"] = nz * 0.2
    c["gloss"][:] = 0.12
    return c


def tarmac(seed=61, covered=False):
    c = blank()
    agg = value_noise(N, 200, seed, 2)
    big = value_noise(N, 4, seed + 1, 3)
    rgb = (0.16 + 0.1 * agg + 0.05 * big)[..., None] * np.array((1, 1, 1.03))
    # repair patches (axis-aligned, slightly darker, sharp edge)
    r = rng(seed + 2)
    yy, xx = np.mgrid[0:N, 0:N]
    hgt = agg * 0.25
    for _ in range(3):
        x0, y0 = r.integers(0, N, 2)
        w, h = r.integers(N // 10, N // 4, 2)
        inside = (((xx - x0) % N) < w) & (((yy - y0) % N) < h)
        rgb[inside] *= 0.92
        edge = inside & ((((xx - x0) % N) < 2) | (((xx - x0) % N) > w - 3) | (((yy - y0) % N) < 2) |
                         (((yy - y0) % N) > h - 3))
        rgb[edge] *= 0.8
    # cracks: random walks
    crack = np.zeros((N, N), np.float32)
    for _ in range(2):
        x, y = r.uniform(0, N, 2)
        ang = r.uniform(0, 2 * np.pi)
        for _ in range(r.integers(60, 140)):
            ang += r.normal(0, 0.35)
            x, y = (x + np.cos(ang) * 1.5) % N, (y + np.sin(ang) * 1.5) % N
            crack[int(y), int(x)] = 1
    crack = blur(crack, 0.8)
    rgb *= (1 - np.clip(crack * 1.2, 0, 0.3))[..., None]
    hgt -= crack * 0.5
    # chewing gum and oil spots
    gum = value_noise(N, 160, seed + 3, 1) > 0.93
    rgb[gum & (value_noise(N, 30, seed + 4) > 0.6)] += 0.12
    oil = smooth(0.68, 0.8, value_noise(N, 8, seed + 5, 2))
    rgb *= (1 - 0.1 * oil)[..., None]
    c["rgb"] = np.clip(rgb, 0, 1).astype(np.float32)
    c["height"] = hgt.astype(np.float32)
    c["gloss"] = (0.08 + 0.12 * oil).astype(np.float32)
    if covered:
        c["snow"][:] = 1.0      # under canopies: no snow (SnowRemove, futureproofing)
    return c


def coping(seed=71):
    """Precast coping slab (2 per tile), bull-nosed track edge with white band, yellow line."""
    c = blank()
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N   # yy 0 = track side
    nz = value_noise(N, 30, seed)
    rgb = np.array((0.64, 0.63, 0.6)) * (0.88 + 0.18 * nz[..., None])
    joint = np.minimum(np.abs(xx - 0.5), np.minimum(xx, 1 - xx)) < 0.004
    rgb[joint] *= 0.45
    white = yy < 0.11
    rgb[white] = np.array((0.9, 0.9, 0.87)) * (0.9 + 0.1 * nz[white][..., None])
    worn = (value_noise(N, 60, seed + 1, 2) > 0.7) & white
    rgb[worn] = rgb[worn] * 0.7 + 0.3 * np.array((0.6, 0.6, 0.58))
    yl = (yy > 0.78) & (yy < 0.86)
    rgb[yl] = np.array((0.88, 0.72, 0.12)) * (0.85 + 0.15 * nz[yl][..., None])
    height = smooth(0.0, 0.08, yy) * 0.6 + nz * 0.08 - joint * 0.5
    c.update(rgb=rgb.astype(np.float32), height=height.astype(np.float32))
    c["gloss"][:] = 0.12
    return c


def concrete(seed=131):
    c = blank()
    nz = value_noise(N, 20, seed)
    pores = value_noise(N, 160, seed + 1, 1) > 0.8
    stain = value_noise(N, 3, seed + 2, 3)
    rgb = np.array((0.6, 0.59, 0.56)) * (0.85 + 0.15 * nz[..., None]) * (0.9 + 0.15 * stain[..., None])
    rgb[pores] *= 0.8
    xx = np.mgrid[0:N, 0:N][1]
    form = (xx % (N // 3)) < 2           # formwork lines
    rgb[form] *= 0.85
    c.update(rgb=rgb.astype(np.float32), height=(nz * 0.2 - pores * 0.15).astype(np.float32))
    c["gloss"][:] = 0.1
    return c


def tread(seed=135):
    """Stair tread (2 m x 0.28 m): concrete with a dark ribbed non-slip nosing at the front edge."""
    c = concrete(seed)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N   # yy 0 = far (back), 1 = nosing
    nose = yy > 0.8
    rib = (np.sin(yy * N * 0.9) > 0) & nose
    c["rgb"][nose] = np.array((0.22, 0.22, 0.22))
    c["rgb"][rib] *= 1.4
    c["height"] = c["height"] + nose * 0.2 + rib * 0.2
    wear = smooth(0.2, 0.0, np.abs(xx - 0.5)) * 0.1
    c["rgb"] *= (1 - wear)[..., None]
    return c


# ---------------------------------------------------------------------------------------------
# timber & paint


def boards(base_rgb, count, seed, vertical=True, groove=0.06, mask_g=False):
    c = blank()
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
    t = (xx if vertical else yy) / N * count
    f = t - np.floor(t)
    g = smooth(0.0, groove, np.minimum(f, 1 - f))
    board = np.floor(t).astype(int) % count
    r = rng(seed)
    tone = r.normal(0, 0.025, count).astype(np.float32)
    along = (yy if vertical else xx)
    grain = value_noise(N, 6, seed)
    streak = np.asarray(Image.fromarray((value_noise(N, 64, seed + 1, 2) * 255).astype(np.uint8))
                        .resize((N // 16, N) if vertical else (N, N // 16)).resize((N, N)), np.float32) / 255
    rgb = np.array(base_rgb, np.float32) * (1 + tone[board][..., None])
    rgb *= (0.92 + 0.08 * grain[..., None] + 0.05 * streak[..., None])
    # flaking paint near the bottom of boards
    flake = (value_noise(N, 50, seed + 2, 2) > 0.74) & (along > N * 0.8)
    rgb[flake] = rgb[flake] * 0.6 + np.array((0.45, 0.38, 0.3)) * 0.4
    rgb *= (0.5 + 0.5 * g[..., None])
    c.update(rgb=rgb.astype(np.float32), height=(g * 0.5 + streak * 0.06).astype(np.float32))
    c["gloss"][:] = 0.35
    if mask_g:
        c["mask"][..., 1] = np.where(flake, 0.4, 1.0)
    return c


def paint(rgb, seed, gloss=0.5, mask_r=True):
    c = blank()
    nz = value_noise(N, 12, seed)
    brush = value_noise(N, 200, seed + 1, 1)
    wear = (value_noise(N, 40, seed + 2, 3) > 0.9) & (value_noise(N, 150, seed + 3, 1) > 0.6)
    col = np.array(rgb, np.float32) * (0.95 + 0.07 * nz[..., None] + 0.02 * brush[..., None])
    col[wear] = col[wear] * 0.7 + np.array((0.25, 0.22, 0.2)) * 0.3     # chipped to primer
    c.update(rgb=col.astype(np.float32), height=(nz * 0.05 + brush * 0.02 - wear * 0.1).astype(np.float32))
    c["gloss"][:] = gloss
    c["coat"][:] = 0.15
    if mask_r:
        c["mask"][..., 0] = np.where(wear, 0.0, 1.0)
    return c


def alpha_from_draw(draw_fn, n=N, supersample=2):
    img = Image.new("L", (n * supersample, n * supersample), 0)
    draw_fn(ImageDraw.Draw(img), n * supersample)
    return np.asarray(img.resize((n, n), Image.LANCZOS), np.float32) / 255


def valance(seed=91):
    """Vertical boards with pointed tails and a pierced roundel: the classic platform valance."""
    c = boards((0.88, 0.84, 0.7), 13, seed, mask_g=True)
    count = 13

    def drw(d, n):
        bw = n / count
        for i in range(count):
            x0 = i * bw
            d.polygon([(x0 + 1, 0), (x0 + bw - 1, 0), (x0 + bw - 1, n * 0.62), (x0 + bw / 2, n * 0.97),
                       (x0 + 1, n * 0.62)], fill=255)
            cx, cy, r = x0 + bw / 2, n * 0.3, bw * 0.17
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=0)
            d.rectangle([cx - r * 0.4, cy + r, cx + r * 0.4, cy + r * 2.2], fill=0)
    c["alpha"] = alpha_from_draw(drw)
    c["rgb"][:6] *= 0.7  # shadow under the fascia
    return c


def bargeboard(seed=95):
    """Pierced, scalloped Victorian bargeboard (tile 2 m x 0.4 m)."""
    c = paint((0.9, 0.88, 0.82), seed, gloss=0.4, mask_r=False)
    c["mask"][..., 1] = 1.0

    def drw(d, n):
        d.rectangle([0, 0, n, n * 0.55], fill=255)
        k = 8
        for i in range(k):
            cx = (i + 0.5) * n / k
            d.ellipse([cx - n / k / 2, n * 0.3, cx + n / k / 2, n * 0.95], fill=255)
            r = n / k * 0.16
            for dx, dy in ((0, -1), (-0.9, 0.6), (0.9, 0.6)):          # trefoil
                ox, oy = cx + dx * r * 0.9, n * 0.4 + dy * r * 0.9
                d.ellipse([ox - r, oy - r, ox + r, oy + r], fill=0)
        d.rectangle([0, n * 0.06, n, n * 0.1], fill=200)
    c["alpha"] = alpha_from_draw(drw)
    c["height"] += c["alpha"] * 0.2
    return c


def lattice(seed=121):
    """Riveted diamond lattice girder web with top/bottom flanges (tile 2 m x 1.6 m)."""
    c = paint((0.82, 0.82, 0.79), seed, gloss=0.45)

    def drw(d, n):
        k = 6
        w = n * 0.025
        for i in range(-k, 2 * k):
            x = i * n / k
            d.line([(x, 0), (x + n / 2, n)], fill=255, width=int(w))
            d.line([(x, 0), (x - n / 2, n)], fill=255, width=int(w))
        d.rectangle([0, 0, n, n * 0.08], fill=255)
        d.rectangle([0, n * 0.92, n, n], fill=255)
        for i in range(0, k * 2 + 1):
            x = i * n / (k * 2)
            for y in (n * 0.5,):
                d.ellipse([x - w, y - w, x + w, y + w], fill=255)
    c["alpha"] = alpha_from_draw(drw)
    yy = np.mgrid[0:N, 0:N][0] / N
    rivets = (value_noise(N, 100, seed + 1, 1) > 0.9) & ((yy < 0.08) | (yy > 0.92))
    c["height"] += c["alpha"] * 0.4 + rivets * 0.3
    return c


def paling(seed=125):
    """Pointed timber paling fence (tile 2 m x 1.2 m), two rails."""
    c = boards((0.86, 0.85, 0.8), 13, seed, mask_g=False)
    c["mask"][..., 1] = 1.0
    count = 13

    def drw(d, n):
        bw = n / count
        for i in range(count):
            x0 = i * bw + bw * 0.12
            x1 = (i + 1) * bw - bw * 0.12
            d.polygon([(x0, n), (x0, n * 0.1), ((x0 + x1) / 2, 0), (x1, n * 0.1), (x1, n)], fill=255)
        d.rectangle([0, n * 0.25, n, n * 0.32], fill=255)
        d.rectangle([0, n * 0.75, n, n * 0.82], fill=255)
    c["alpha"] = alpha_from_draw(drw)
    return c


def iron(seed=161):
    c = paint((0.07, 0.07, 0.08), seed, gloss=0.4, mask_r=False)
    rust = value_noise(N, 30, seed + 5, 3) > 0.82
    c["rgb"][rust] = np.array((0.25, 0.12, 0.06))
    return c


def spandrel(seed=171):
    """Pierced cast-iron canopy bracket. UV: (0,0) column foot, (0,1) corner, (1,1) beam tip."""
    c = paint((0.8, 0.8, 0.77), seed, gloss=0.45)

    def drw(d, n):
        w = int(n * 0.05)
        d.line([(0, 0), (0, n)], fill=255, width=w * 2)                     # column edge
        d.line([(0, 0), (n, 0)], fill=255, width=w * 2)                     # beam edge (top)
        d.line([(0, n * 0.98), (n * 0.98, 0)], fill=255, width=w)           # diagonal
        for f in (0.35, 0.62):                                              # concentric arcs
            r = n * f
            d.arc([-r, -r, r, r], 0, 90, fill=255, width=w)
        r = n * 0.14
        d.ellipse([n * 0.25 - r, n * 0.25 - r, n * 0.25 + r, n * 0.25 + r], outline=255, width=w)
        for t in np.linspace(0.1, 1.4, 5):                                  # radial spokes
            d.line([(0, 0), (np.cos(t) * n * 0.62, np.sin(t) * n * 0.62)], fill=255, width=w // 2)
    a = alpha_from_draw(drw)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N
    c["alpha"] = a * (xx + yy <= 1.02)              # keep the triangle next to the corner
    return c


# ---------------------------------------------------------------------------------------------
# ground & misc materials


def timber(seed=151):
    c = boards((0.3, 0.2, 0.13), 10, seed, vertical=False)
    c["gloss"][:] = 0.22
    return c


def soil(seed=181):
    c = blank()
    nz = value_noise(N, 60, seed, 3)
    c["rgb"][:] = np.array((0.2, 0.14, 0.09)) * (0.7 + 0.5 * nz[..., None])
    c["height"] = nz * 0.4
    c["gloss"][:] = 0.1
    return c


def galvanised(seed=185):
    c = blank()
    nz = value_noise(N, 16, seed)
    spang = value_noise(N, 120, seed + 1, 1)
    yy = np.mgrid[0:N, 0:N][0] / N
    bands = (np.abs(yy - 0.25) < 0.02) | (np.abs(yy - 0.7) < 0.02)
    c["rgb"][:] = np.array((0.62, 0.64, 0.65)) * (0.85 + 0.12 * nz[..., None] + 0.05 * spang[..., None])
    c["height"] = bands * 0.6 + spang * 0.05
    c["metal"][:] = 0.9
    c["gloss"][:] = 0.55
    return c


def flowers(seed=191):
    """Bedding plants in a trough (alpha): foliage with red geraniums and white alyssum."""
    c = blank()
    r = rng(seed)
    leaf = value_noise(N, 40, seed, 3)
    c["rgb"][:] = np.array((0.16, 0.32, 0.1)) * (0.6 + 0.8 * leaf[..., None])
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N
    top = 0.25 + 0.2 * value_noise(N, 10, seed + 1)
    a = (yy > top).astype(np.float32)
    blooms = np.zeros((N, N), bool)
    for _ in range(60):
        cx, cy = r.uniform(0, 1), r.uniform(0.15, 0.7)
        rad = r.uniform(0.02, 0.045)
        d = (xx - cx) ** 2 + (yy - cy) ** 2 < rad ** 2
        blooms |= d
        col = (0.85, 0.08, 0.1) if r.random() < 0.7 else (0.95, 0.95, 0.92)
        c["rgb"][d] = np.array(col) * (0.8 + 0.3 * r.random())
    a = np.maximum(a, blooms.astype(np.float32))
    c["alpha"] = a
    c["height"] = leaf * 0.5
    c["gloss"][:] = 0.25
    return c


# ---------------------------------------------------------------------------------------------
# unique decals


def text_img(w, h, items, bg=0):
    img = Image.new("L", (w, h), bg)
    d = ImageDraw.Draw(img)
    for text, (x, y), size, font in items:
        d.text((x, y), text, fill=255, font=ImageFont.truetype(font, int(size)), anchor="mm")
    return img


def to_cell(img):
    return np.asarray(img.resize((N, N), Image.LANCZOS), np.float32) / 255


def name_board(seed=141):
    c = paint((0.07, 0.22, 0.14), seed, gloss=0.55, mask_r=False)
    w, h = 2400, 540
    img = text_img(w, h, [(STATION_NAME, (w / 2, h / 2 + 10), h * 0.62, SERIF)])
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, w - 15, h - 15], outline=255, width=16)
    ink = to_cell(img)
    c["rgb"] = c["rgb"] * (1 - ink[..., None]) + np.array((0.92, 0.88, 0.74)) * ink[..., None]
    c["height"] += ink * 0.3
    return c


def frieze(seed=145):
    c = paint((0.07, 0.22, 0.14), seed, gloss=0.55, mask_r=False)
    w, h = 3000, 250
    img = text_img(w, h, [(STATION_NAME + "  STATION", (w / 2, h / 2 + 5), h * 0.62, SERIF)])
    ImageDraw.Draw(img).rectangle([6, 6, w - 7, h - 7], outline=255, width=8)
    ink = to_cell(img)
    c["rgb"] = c["rgb"] * (1 - ink[..., None]) + np.array((0.92, 0.88, 0.74)) * ink[..., None]
    c["height"] += ink * 0.3
    return c


def enamel(seed=201):
    """8 vitreous-enamel door signs stacked vertically (each 1.6 m x 0.2 m)."""
    c = blank()
    c["gloss"][:] = 0.85
    c["coat"][:] = 0.6
    strips = []
    for i, txt in enumerate(ENAMEL):
        w, h = 1600, 200
        img = text_img(w, h, [(txt + ("  →" if "PLATFORM" in txt else ""), (w / 2, h / 2 + 4), h * 0.5,
                               SANS)])
        ImageDraw.Draw(img).rounded_rectangle([10, 10, w - 11, h - 11], radius=18, outline=255, width=10)
        strips.append(img)
    full = Image.new("L", (1600, 1600))
    for i, s in enumerate(strips):
        full.paste(s, (0, i * 200))
    ink = to_cell(full)
    base = np.array((0.08, 0.16, 0.32))           # dark blue enamel
    c["rgb"] = base * (1 - ink[..., None]) + np.array((0.95, 0.95, 0.93)) * ink[..., None]
    chips = (value_noise(N, 90, seed, 2) > 0.86)
    yy = np.mgrid[0:N, 0:N][0]
    edge = ((yy % (N / 8)) < 4) | ((yy % (N / 8)) > N / 8 - 5)
    c["rgb"][chips & edge] = np.array((0.08, 0.07, 0.07))
    c["height"] = ink * 0.15
    return c


def warning(seed=205):
    c = paint((0.05, 0.05, 0.05), seed, gloss=0.35, mask_r=False)
    w, h = 900, 600
    img = text_img(w, h, [("PASSENGERS", (w / 2, 140), 88, SERIF), ("MUST NOT CROSS", (w / 2, 265), 80, SERIF),
                          ("THE LINE", (w / 2, 390), 88, SERIF), ("BY ORDER", (w / 2, 515), 50, SERIF)])
    ImageDraw.Draw(img).rectangle([12, 12, w - 13, h - 13], outline=255, width=14)
    ink = to_cell(img)
    c["rgb"] = c["rgb"] * (1 - ink[..., None]) + np.array((0.92, 0.92, 0.9)) * ink[..., None]
    c["height"] += ink * 0.6
    return c


def posters(seed=211):
    """Notice board with two 1930s-style railway posters (2 m x 1.3 m)."""
    W, H = 2000, 1300
    img = Image.new("RGB", (W, H), (40, 30, 20))
    d = ImageDraw.Draw(img)
    # poster 1: moorland at sunset
    x0, y0, x1, y1 = 60, 60, 960, 1240
    for i in range(y1 - y0):
        t = i / (y1 - y0)
        col = tuple(int(a + (b - a) * t) for a, b in zip((250, 200, 120), (120, 150, 190)))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=col)
    d.ellipse([600, 250, 800, 450], fill=(255, 230, 160))
    for k, (col, base) in enumerate([((120, 90, 140), 650), ((90, 110, 80), 760), ((60, 85, 55), 880)]):
        pts = [(x0, y1)] + [(x0 + i * 60, base + 60 * np.sin(i * 0.7 + k * 2)) for i in range(16)] + [(x1, y1)]
        d.polygon(pts, fill=col)
    d.rectangle([x0, 1000, x1, y1], fill=(235, 225, 200))
    f1 = ImageFont.truetype(SERIF, 95)
    f2 = ImageFont.truetype(SANS, 48)
    d.text(((x0 + x1) / 2, 1080), STATION_NAME, font=f1, fill=(40, 60, 45), anchor="mm")
    d.text(((x0 + x1) / 2, 1175), "FOR THE MOORS", font=f2, fill=(160, 60, 40), anchor="mm")
    # poster 2: the coast
    x0, x1 = 1040, 1940
    d.rectangle([x0, y0, x1, 700], fill=(150, 200, 225))
    d.rectangle([x0, 700, x1, 1000], fill=(30, 90, 140))
    d.polygon([(x0, 450), (1300, 470), (1450, 700), (x0, 700)], fill=(200, 180, 140))
    d.polygon([(x0, 450), (1300, 470), (1330, 500), (x0, 520)], fill=(80, 130, 60))
    d.polygon([(1650, 600), (1700, 820), (1600, 820)], fill=(245, 245, 240))
    d.line([(1650, 600), (1650, 850)], fill=(60, 40, 30), width=6)
    d.polygon([(1560, 850), (1760, 850), (1730, 890), (1590, 890)], fill=(150, 50, 40))
    d.rectangle([x0, 1000, x1, y1], fill=(240, 200, 60))
    d.text(((x0 + x1) / 2, 1080), "THE COAST", font=f1, fill=(30, 50, 90), anchor="mm")
    d.text(((x0 + x1) / 2, 1175), "IS NEARER BY RAIL", font=f2, fill=(30, 50, 90), anchor="mm")
    c = blank()
    c["rgb"] = np.asarray(img.resize((N, N), Image.LANCZOS), np.float32) / 255
    paper = value_noise(N, 40, seed, 2)
    c["rgb"] *= (0.9 + 0.1 * paper[..., None])
    c["gloss"][:] = 0.2
    c["height"] = paper * 0.1
    return c


def clock(seed=215):
    W = 1000
    img = Image.new("RGB", (W, W), (15, 15, 15))
    d = ImageDraw.Draw(img)
    d.ellipse([40, 40, W - 40, W - 40], fill=(240, 236, 225))
    d.ellipse([40, 40, W - 40, W - 40], outline=(20, 20, 20), width=10)
    f = ImageFont.truetype(SERIF, 70)
    romans = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    for i, rn in enumerate(romans):
        a = np.pi / 2 - i * np.pi / 6
        d.text((W / 2 + np.cos(a) * 360, W / 2 - np.sin(a) * 360), rn, font=f, fill=(20, 20, 20), anchor="mm")
    for i in range(60):
        a = np.pi / 2 - i * np.pi / 30
        r0 = 430 if i % 5 else 410
        d.line([(W / 2 + np.cos(a) * r0, W / 2 - np.sin(a) * r0), (W / 2 + np.cos(a) * 445, W / 2 - np.sin(a) * 445)],
               fill=(20, 20, 20), width=4)
    for ang, length, wid in ((np.pi / 2 - (10 + 10 / 60) * np.pi / 6, 230, 22), (np.pi / 2 - 10 * np.pi / 30, 340, 14)):
        d.line([(W / 2, W / 2), (W / 2 + np.cos(ang) * length, W / 2 - np.sin(ang) * length)], fill=(10, 10, 10),
               width=wid)
    d.ellipse([W / 2 - 25, W / 2 - 25, W / 2 + 25, W / 2 + 25], fill=(10, 10, 10))
    c = blank()
    c["rgb"] = np.asarray(img.resize((N, N), Image.LANCZOS), np.float32) / 255
    c["gloss"][:] = 0.7
    return c


def lampglass(seed=221):
    """Lantern pane: warm frosted glass with black glazing bars; emissive at night."""
    c = blank()
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N
    frame = (xx < 0.08) | (xx > 0.92) | (yy < 0.06) | (yy > 0.94)
    nz = value_noise(N, 20, seed)
    glass = np.array((0.85, 0.82, 0.7)) * (0.9 + 0.1 * nz[..., None])
    c["rgb"] = np.where(frame[..., None], np.array((0.06, 0.06, 0.07)), glass).astype(np.float32)
    c["gloss"] = np.where(frame, 0.4, 0.85).astype(np.float32)
    glow = smooth(0.7, 0.0, np.hypot(xx - 0.5, yy - 0.6))
    c["emit"] = (np.where(frame[..., None], 0, 1) * np.array((1.0, 0.72, 0.35)) * (0.6 + 0.4 * glow[..., None])
                 ).astype(np.float32)
    c["mask"][..., 0] = frame * 1.0      # lantern frame follows the livery colour
    return c


def fire_bucket(seed=225):
    c = paint((0.72, 0.08, 0.06), seed, gloss=0.55, mask_r=False)
    w, h = 1000, 1000
    img = text_img(w, h, [("FIRE", (w / 2, h * 0.55), 300, SANS)])
    ink = to_cell(img)
    c["rgb"] = c["rgb"] * (1 - ink[..., None]) + np.array((0.95, 0.95, 0.92)) * ink[..., None]
    yy = np.mgrid[0:N, 0:N][0] / N
    rim = yy < 0.08
    c["rgb"][rim] *= 0.6
    return c


def bench_end(seed=231):
    """Cast-iron bench end (alpha), side view: legs, seat bearer, back support, scrolled arm."""
    c = iron(seed)

    def drw(d, n):
        w = int(n * 0.055)
        P = lambda x, y: (x * n, (1 - y) * n)  # noqa: E731  (x, y up) in 0..1 -> image
        d.line([P(0.18, 0.0), P(0.22, 0.52)], fill=255, width=w)          # front leg
        d.line([P(0.78, 0.0), P(0.72, 0.5)], fill=255, width=w)           # back leg
        d.line([P(0.12, 0.52), P(0.82, 0.5)], fill=255, width=w)          # seat bearer
        d.line([P(0.72, 0.5), P(0.9, 0.98)], fill=255, width=w)           # back support
        d.line([P(0.2, 0.52), P(0.25, 0.75)], fill=255, width=w)          # arm post
        d.line([P(0.25, 0.75), P(0.78, 0.8)], fill=255, width=w)          # arm rest
        d.arc([P(0.12, 0.85)[0], P(0.12, 0.85)[1], P(0.3, 0.66)[0], P(0.3, 0.66)[1]], 90, 360, fill=255, width=w)
        d.line([P(0.18, 0.08), P(0.78, 0.08)], fill=255, width=w // 2)    # stretcher
        d.arc([P(0.3, 0.45)[0], P(0.3, 0.45)[1], P(0.62, 0.12)[0], P(0.62, 0.12)[1]], 0, 360, fill=255,
              width=w // 2)                                                # decorative ring
    c["alpha"] = alpha_from_draw(drw)
    c["height"] += c["alpha"] * 0.4
    return c


def door(seed=111, double=False):
    """Four-panel door(s): glazed upper panes, raised & fielded lower panels, brass furniture."""
    c = paint((0.82, 0.82, 0.78), seed, gloss=0.55)
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N
    h = np.zeros((N, N), np.float32)
    glass = np.zeros((N, N), bool)
    leaves = [(0.0, 0.5), (0.5, 1.0)] if double else [(0.0, 1.0)]
    for lx0, lx1 in leaves:
        lw = lx1 - lx0
        def X(f):
            return lx0 + f * lw
        frame = 0.12
        # upper glazed panels (2), lower raised panels (2)
        for (fx0, fx1) in ((frame, 0.5 - 0.04), (0.5 + 0.04, 1 - frame)):
            gx = (xx > X(fx0)) & (xx < X(fx1))
            glass |= gx & (yy > 0.07) & (yy < 0.42)
            panel = gx & (yy > 0.52) & (yy < 0.93)
            ed = np.minimum.reduce([xx - X(fx0), X(fx1) - xx, yy - 0.52, 0.93 - yy])
            h += np.where(panel, np.clip(ed * 25, 0, 1) * 0.8, 0)
        mid = (np.abs(yy - 0.47) < 0.04) & (xx > X(0.05)) & (xx < X(0.95))   # lock rail
        h += mid * 0.2
        lb = (np.abs(yy - 0.47) < 0.012) & (np.abs(xx - X(0.5)) < 0.12 * lw / 0.5 * 0.5)
        c["rgb"][lb] = (0.75, 0.6, 0.25)                                       # letter plate
        knob = (np.hypot((xx - X(0.86 if lx0 == 0 else 0.14)) * 1.0, (yy - 0.5) * 2.0) < 0.025)
        c["rgb"][knob] = (0.8, 0.65, 0.3)
        kick = (yy > 0.95) & (xx > X(0.04)) & (xx < X(0.96))
        c["rgb"][kick] = (0.7, 0.55, 0.25)
        c["metal"][lb | knob | kick] = 1.0
    if double:
        c["rgb"][np.abs(xx - 0.5) < 0.004] *= 0.3
    c["rgb"][glass] = np.array((0.12, 0.14, 0.16)) + 0.1 * smooth(0.0, 1.0, (xx[glass] + yy[glass]) / 2)[..., None]
    c["gloss"][glass] = 0.95
    c["mask"][..., 0][glass] = 0.0
    c["height"] = 1 - h * 0.8 - glass * 0.3
    return c


# ---------------------------------------------------------------------------------------------
def make_cells():
    return {
        "brick": brick_flemish(), "stone": ashlar(), "slate": slate(), "engbrick": engineering_brick(),
        "lead": lead_sheet(), "terracotta": terracotta(), "tarmac": tarmac(), "tarmac_cov": tarmac(covered=True),
        "paint": paint((0.84, 0.84, 0.8), 51), "white": paint((0.9, 0.9, 0.86), 101, gloss=0.5, mask_r=False),
        "boards": boards((0.86, 0.8, 0.64), 13, 41, mask_g=True), "valance": valance(), "bargeboard": bargeboard(),
        "lattice": lattice(), "paling": paling(), "iron": iron(),
        "coping": coping(), "concrete": concrete(), "tread": tread(), "timber": timber(), "soil": soil(),
        "galv": galvanised(), "flowers": flowers(), "spandrel": spandrel(),
        "sign": name_board(), "frieze": frieze(), "enamel": enamel(), "posters": posters(), "clock": clock(),
        "lampglass": lampglass(), "fire": fire_bucket(), "bench_end": bench_end(),
        "door": door(), "door2": door(double=True), "warning": warning(),
    }


LAYERS = {"rgb": 3, "alpha": 1, "height": 1, "metal": 1, "coat": 1, "gloss": 1, "mask": 3, "snow": 1, "emit": 3}


def assemble(cells):
    s = SIZE
    out = {k: np.zeros((s, s, c) if c > 1 else (s, s), np.float32) for k, c in LAYERS.items()}
    out["rgb"][:] = 0.5
    out["alpha"][:] = 1.0
    for name, (col, row, _) in CELLS.items():
        c = cells[name]
        y0, x0 = row * CELL_PX, col * CELL_PX
        for k, arr in c.items():
            pad = ((PAD, PAD), (PAD, PAD)) + (((0, 0),) if arr.ndim == 3 else ())
            out[k][y0:y0 + CELL_PX, x0:x0 + CELL_PX] = np.pad(arr, pad, mode="wrap")
    return out


def normal_from_height(h, strength=4.0):
    dx = np.roll(h, -1, 1) - np.roll(h, 1, 1)
    dy = np.roll(h, 1, 0) - np.roll(h, -1, 0)      # OpenGL: green = +V (up the image)
    n = np.dstack([-dx * strength, -dy * strength, np.ones_like(h)])
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    return n * 0.5 + 0.5


def save(folder, prefix):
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
    write(a["emit"], "RGB", "Emissive")


def uv_tile(name):
    """(u0, v0, u1, v1) of a cell's inner area, and its tile size in metres."""
    col, row, metres = CELLS[name]
    u0 = (col * CELL_PX + PAD) / SIZE
    u1 = ((col + 1) * CELL_PX - PAD) / SIZE
    v1 = 1 - (row * CELL_PX + PAD) / SIZE
    v0 = 1 - ((row + 1) * CELL_PX - PAD) / SIZE
    return (u0, v0, u1, v1), metres


def uv_sub(name, sub):
    """UV rect of a sub-rect (SUBS[sub], image fractions) inside cell `name`."""
    (u0, v0, u1, v1), _ = uv_tile(name)
    fx0, fy0, fx1, fy1 = SUBS[sub]
    return (u0 + fx0 * (u1 - u0), v1 - fy1 * (v1 - v0), u0 + fx1 * (u1 - u0), v1 - fy0 * (v1 - v0))


if __name__ == "__main__":
    import sys
    save(sys.argv[1], sys.argv[2])
