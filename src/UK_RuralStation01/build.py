"""Rural British railway station ("Ashcombe") for Cities: Skylines II, in two layouts.

  UK_RuralStation01  two platforms, double track, footbridge + shelter   lot 25 x 5 cells (200 x 40 m)
  UK_RuralStation02  single platform, single track                       lot 25 x 3 cells (200 x 24 m)

Run: <python-with-bpy> src/UK_RuralStation01/build.py [variant] [01|02]   (default: both)
Output: ProjectFiles/<name>/  (see docs/STATION.md)

Blender space: metres, Z up, X along the track, -Y = road side (front), pivot = lot centre at ground.
Geometry is modelled in one shared frame and shifted by DY so each lot is centred on the origin.
"""
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(HERE)]

import cs2kit as K  # noqa: E402
import atlas as A  # noqa: E402
from mathutils import Vector  # noqa: E402

LAYOUTS = {
    # double: platform edges 7.5 m apart around the network centreline (wiki measurements)
    "01": dict(name="UK_RuralStation01", double=True, track_y=2.0, dy=0.0, lot=(25, 5)),
    # single: platform edge 1.875 m from the track centre (half of the double-track spacing; verify in-game)
    "02": dict(name="UK_RuralStation02", double=False, track_y=-1.75 + 1.875, dy=4.0, lot=(25, 3)),
}
NAME = "UK_RuralStation01"
OUT = ROOT / "ProjectFiles" / NAME
DOUBLE = True
DY = 0.0

# ---- layout (metres) -------------------------------------------------------------------
PH = 0.85                      # platform height (base game Train Station 01)
TRACK_Y = 2.0                  # network centreline (set per layout)
P1 = (-8.0, -1.75)             # up platform (road side) y-range, same in both layouts
P2 = (5.75, 10.25)             # down platform y-range (double layout only)
PX = 80.0                      # platforms run x -80..80 (160 m), ramps beyond
RAMP = 6.8
COPING = 0.9
FLOOR = 1.0                    # building floor / top of stone plinth
HALL = dict(x=(-6.0, 12.0), y=(-14.5, -8.0), eaves=5.0, pitch=40)
HOUSE = dict(x=(-14.0, -6.0), y=(-15.5, -8.0), eaves=7.6, pitch=45)
CANOPY = dict(x=(-6.0, 16.0), y_front=-3.0, z_wall=4.55, z_front=4.15, valance=0.6)
SHELTER = dict(x=(4.0, 14.0), y=(8.0, 10.15), z_front=3.55, z_back=3.25)
BRIDGE_X = 40.0                # footbridge deck x 40..42.2
DECK_Z = 8.0                   # deck top; underside 7.75 clears the 7.7 m catenary poles
REVEAL = 0.15

# ---- materials ---------------------------------------------------------------------------
MATS = {}
for name in A.CELLS:
    MATS[name] = A.uv_tile(name)
_r, (tw, th) = A.uv_tile("iron")
_mid = (_r[0] + _r[2]) / 2
MATS["terracotta"] = ((_r[0], _r[1], _mid, _r[3]), (tw / 2, th))
MATS["blackiron"] = ((_mid, _r[1], _r[2], _r[3]), (tw / 2, th))

X, Y, Z = Vector((1, 0, 0)), Vector((0, 1, 0)), Vector((0, 0, 1))


class Builder(K.MeshBuilder):
    """MeshBuilder with tiled-texture faces (trim-sheet style, UVs repeat per tile)."""

    def __init__(self, detail=0):
        super().__init__()
        self.detail = detail      # 0 = main mesh, 1 = LOD1, 2 = LOD2

    def tiled(self, pts, u, mat, flip_v=False, stretch=False):
        """Planar polygon (CCW from outside) textured with `mat`, tiled along u / v = n x u."""
        pts = [Vector(p) for p in pts]
        n = Vector((0, 0, 0))
        for i, a in enumerate(pts):
            b = pts[(i + 1) % len(pts)]
            n += Vector(((a.y - b.y) * (a.z + b.z), (a.z - b.z) * (a.x + b.x), (a.x - b.x) * (a.y + b.y)))
        if n.length < 1e-9:
            return
        n.normalize()
        u = (Vector(u) - n * Vector(u).dot(n)).normalized()
        v = n.cross(u)
        if flip_v:
            v = -v
        (u0, v0, u1, v1), (tw, th) = MATS[mat]
        st = [(p.dot(u), p.dot(v)) for p in pts]
        o = pts[0] - u * st[0][0] - v * st[0][1]   # plane point at s = t = 0
        if stretch or self.detail == 2:
            smin, smax = min(s for s, _ in st), max(s for s, _ in st)
            tmin, tmax = min(t for _, t in st), max(t for _, t in st)
            uvs = [(u0 + (s - smin) / max(smax - smin, 1e-6) * (u1 - u0),
                    v0 + (t - tmin) / max(tmax - tmin, 1e-6) * (v1 - v0)) for s, t in st]
            self.poly(pts, uvs)
            return
        smin, smax = min(s for s, _ in st), max(s for s, _ in st)
        tmin, tmax = min(t for _, t in st), max(t for _, t in st)
        for i in range(math.floor(smin / tw + 1e-6), math.ceil(smax / tw - 1e-6)):
            for j in range(math.floor(tmin / th + 1e-6), math.ceil(tmax / th - 1e-6)):
                poly = clip(st, i * tw, (i + 1) * tw, j * th, (j + 1) * th)
                if len(poly) < 3 or area(poly) < 1e-6:
                    continue
                p3 = [o + u * s + v * t for s, t in poly]
                uvs = [(u0 + (s / tw - i) * (u1 - u0), v0 + (t / th - j) * (v1 - v0)) for s, t in poly]
                self.poly(p3, uvs)

    def rect(self, p0, a, b, mat, **kw):
        p0, a, b = Vector(p0), Vector(a), Vector(b)
        self.tiled([p0, p0 + a, p0 + a + b, p0 + b], a, mat, **kw)

    def box(self, lo, hi, mats, skip=()):
        """Axis-aligned box; mats = material name or dict side -> name. Sides: -x +x -y +y -z +z."""
        (x0, y0, z0), (x1, y1, z1) = lo, hi
        if isinstance(mats, str):
            mats = dict.fromkeys(("-x", "+x", "-y", "+y", "-z", "+z"), mats)
        faces = {
            "-y": ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)),
            "+y": ((x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)),
            "-x": ((x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)),
            "+x": ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)),
            "+z": ((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)),
            "-z": ((x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)),
        }
        for side, pts in faces.items():
            m = mats.get(side)
            if m and side not in skip:
                self.tiled(pts, X if side[1] != "x" else Y, m)

    def prism(self, centre, radius, z0, z1, mat, sides=8):
        """Vertical n-gon column (sides only, plus cap)."""
        cx, cy = centre
        ring = [(cx + radius * math.cos(2 * math.pi * k / sides + math.pi / sides),
                 cy + radius * math.sin(2 * math.pi * k / sides + math.pi / sides)) for k in range(sides)]
        for k in range(sides):
            (ax, ay), (bx, by) = ring[k], ring[(k + 1) % sides]
            self.tiled([(ax, ay, z0), (bx, by, z0), (bx, by, z1), (ax, ay, z1)], (bx - ax, by - ay, 0), mat,
                       stretch=True)
        self.tiled([(x, y, z1) for x, y in ring], X, mat, stretch=True)


def clip(poly, s0, s1, t0, t1):
    """Sutherland-Hodgman clip of a 2D polygon to an axis-aligned rectangle."""
    def edge(pts, inside, inter):
        out = []
        for i, cur in enumerate(pts):
            prev = pts[i - 1]
            if inside(cur):
                if not inside(prev):
                    out.append(inter(prev, cur))
                out.append(cur)
            elif inside(prev):
                out.append(inter(prev, cur))
        return out

    def lerp_s(a, b, s):
        k = (s - a[0]) / (b[0] - a[0])
        return (s, a[1] + k * (b[1] - a[1]))

    def lerp_t(a, b, t):
        k = (t - a[1]) / (b[1] - a[1])
        return (a[0] + k * (b[0] - a[0]), t)

    p = list(poly)
    for inside, inter in ((lambda q: q[0] >= s0 - 1e-9, lambda a, b: lerp_s(a, b, s0)),
                          (lambda q: q[0] <= s1 + 1e-9, lambda a, b: lerp_s(a, b, s1)),
                          (lambda q: q[1] >= t0 - 1e-9, lambda a, b: lerp_t(a, b, t0)),
                          (lambda q: q[1] <= t1 + 1e-9, lambda a, b: lerp_t(a, b, t1))):
        if not p:
            break
        p = edge(p, inside, inter)
    return p


def area(poly):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))) / 2


# ---- windows (sub mesh) -----------------------------------------------------------------
class Windows:
    """Collects window quads; lays their UVs out on the 5x5 room grid at the end."""

    def __init__(self):
        self.items = []   # (bl, br, tr, tl, w, h, room)

    def add(self, bl, br, tr, tl, w, h, room):
        self.items.append((Vector(bl), Vector(br), Vector(tr), Vector(tl), w, h, room))

    def build(self, name, offset=0.0):
        mb = K.MeshBuilder()
        by_room = {}
        for it in self.items:
            by_room.setdefault(it[6], []).append(it)
        for room, items in by_room.items():
            col, row = room % 5, room // 5
            k = math.ceil(math.sqrt(len(items)))
            rows = math.ceil(len(items) / k)
            cw, ch = 0.2 / k, 0.2 / rows
            for idx, (bl, br, tr, tl, w, h, _) in enumerate(items):
                i, j = idx % k, idx // k
                scale = min(cw * 0.86 / w, ch * 0.86 / h)
                uw, vh = w * scale, h * scale
                cu = col * 0.2 + (i + 0.5) * cw
                cv = 1 - row * 0.2 - (j + 0.5) * ch
                n = (br - bl).cross(tl - bl).normalized() * offset
                mb.quad(bl + n, br + n, tr + n, tl + n, (cu - uw / 2, cv - vh / 2, cu + uw / 2, cv + vh / 2))
        return mb.to_object(name, material=False)


# ---- walls with openings ----------------------------------------------------------------
class Wall:
    """Axis-aligned vertical wall plane. n = outward axis normal, d = plane offset along n."""

    def __init__(self, n, d):
        self.n = Vector(n)
        self.d = d
        self.v = Z
        self.u = self.v.cross(self.n)

    def P(self, s, t, depth=0.0):
        return self.n * (self.d + depth) + self.u * s + self.v * t

    def s_of(self, world_h):
        """Convert a world horizontal coordinate (x or y) along this wall to s."""
        axis = self.u
        return world_h * (axis.x + axis.y)

    def span(self, a, b):
        s0, s1 = self.s_of(a), self.s_of(b)
        return min(s0, s1), max(s0, s1)


def facade(b, win, wall, h_range, t_range, openings, mat="brick"):
    """Wall panel h_range (world horizontal) x t_range (z) minus openings.

    openings: list of dict(h=(a, b), t=(t0, t1), kind="window"|"door", room=int)
    """
    s0, s1 = wall.span(*h_range)
    t0, t1 = t_range
    ops = []
    for o in openings:
        a, c = wall.span(*o["h"])
        ops.append(dict(o, s=(a, c)))
    # band decomposition of the solid area
    cuts = sorted({t0, t1, *[o["t"][0] for o in ops], *[o["t"][1] for o in ops]})
    for lo, hi in zip(cuts, cuts[1:]):
        mid = (lo + hi) / 2
        holes = sorted(o["s"] for o in ops if o["t"][0] < mid < o["t"][1])
        x = s0
        for a, c in holes + [(s1, s1)]:
            if a - x > 1e-6:
                b.rect(wall.P(x, lo), wall.u * (a - x), wall.v * (hi - lo), mat)
            x = max(x, c)
    n, u, v, r = wall.n, wall.u, wall.v, REVEAL
    for o in ops:
        a, c = o["s"]
        lo, hi = o["t"]
        w, h = c - a, hi - lo
        # reveals
        b.rect(wall.P(a, lo), -n * r, v * h, mat)
        b.rect(wall.P(c, lo, -r), n * r, v * h, mat)
        b.rect(wall.P(a, hi), -n * r, u * w, "stone")
        b.rect(wall.P(a, lo), u * w, -n * r, "white" if o["kind"] == "window" else "stone")
        if o["kind"] == "door":
            b.rect(wall.P(a, lo, -r), u * w, v * h, "door", stretch=True)
        else:
            win.add(wall.P(a, lo, -r), wall.P(c, lo, -r), wall.P(c, hi, -r), wall.P(a, hi, -r), w, h, o["room"])
            if b.detail == 0:
                fw, z = 0.07, -r + 0.02
                b.rect(wall.P(a, lo, z), u * w, v * fw, "white")
                b.rect(wall.P(a, hi - fw, z), u * w, v * fw, "white")
                b.rect(wall.P(a, lo + fw, z), u * fw, v * (h - 2 * fw), "white")
                b.rect(wall.P(c - fw, lo + fw, z), u * fw, v * (h - 2 * fw), "white")
                b.rect(wall.P(a + fw, lo + h / 2 - 0.04, z), u * (w - 2 * fw), v * 0.08, "white")
                b.rect(wall.P(a + w / 2 - 0.025, lo + fw, z), u * 0.05, v * (h - 2 * fw), "white")
        if b.detail == 0:
            # stone lintel and sill
            lint = (wall.P(a - 0.12, hi, 0), wall.P(c + 0.12, hi + 0.28, 0.04))
            b.box(*aabb(*lint), "stone", skip=(side_of(-n),))
            if o["kind"] == "window":
                sill = (wall.P(a - 0.08, lo - 0.1, 0), wall.P(c + 0.08, lo, 0.07))
                b.box(*aabb(*sill), "stone", skip=(side_of(-n),))


def aabb(p, q):
    return (tuple(min(p[i], q[i]) for i in range(3)), tuple(max(p[i], q[i]) for i in range(3)))


def side_of(n):
    for name, axis in (("x", 0), ("y", 1), ("z", 2)):
        if abs(n[axis]) > 0.5:
            return ("+" if n[axis] > 0 else "-") + name


def quoins(b, corner, dir1, dir2, z0, z1):
    """Alternating stone corner blocks. dir1/dir2: unit vectors pointing along the two walls."""
    if b.detail:
        return
    cx, cy = corner
    k, z = 0, z0
    while z < z1 - 0.05:
        l1, l2 = (0.45, 0.25) if k % 2 == 0 else (0.25, 0.45)
        zt = min(z + 0.33, z1)
        for d, l in ((dir1, l1), (dir2, l2)):
            other = dir2 if d is dir1 else dir1
            p = Vector((cx, cy, z)) + d * l - other * 0.02
            q = Vector((cx, cy, zt)) - d * 0.02 - other * 0.0
            b.box(*aabb(p, q), "stone")
        k += 1
        z = zt + 0.0


# ---- components ---------------------------------------------------------------------------
def platform(b, y0, y1, track_side):
    """Platform y0..y1, track_side = +1 if the track is at y1, -1 if at y0."""
    if track_side > 0:
        cy0, cy1, ty0, ty1 = y1 - COPING, y1, y0, y1 - COPING
    else:
        cy0, cy1, ty0, ty1 = y0, y0 + COPING, y0 + COPING, y1
    # top surface
    b.tiled([(-PX, ty0, PH), (PX, ty0, PH), (PX, ty1, PH), (-PX, ty1, PH)], X, "tarmac")
    b.tiled([(-PX, cy0, PH), (PX, cy0, PH), (PX, cy1, PH), (-PX, cy1, PH)], X, "coping",
            flip_v=track_side < 0)
    # track wall + back wall
    yt = y1 if track_side > 0 else y0
    yb = y0 if track_side > 0 else y1
    sgn = track_side
    b.rect((PX if sgn > 0 else -PX, yt, 0), X * (-2 * PX * sgn), Z * PH, "engbrick")
    if sgn > 0:
        b.rect((-PX, yb, 0), X * 2 * PX, Z * PH, "engbrick")
    else:
        b.rect((PX, yb, 0), X * (-2 * PX), Z * PH, "engbrick")
    # ramps at both ends
    for e in (-1, 1):
        xe, xr = e * PX, e * (PX + RAMP)
        b.tiled(sorted_ccw([(xe, y0, PH), (xr, y0, 0), (xr, y1, 0), (xe, y1, PH)], Z), X, "tarmac")
        for yy, s in ((y0, -1), (y1, 1)):
            tri = [(xe, yy, 0), (xr, yy, 0), (xe, yy, PH)]
            b.tiled(sorted_ccw(tri, Y * s), X, "engbrick")


def sorted_ccw(pts, outward):
    """Order a convex planar polygon counter-clockwise as seen from `outward`."""
    pts = [Vector(p) for p in pts]
    c = sum(pts, Vector()) / len(pts)
    n = Vector(outward).normalized()
    ref = (pts[0] - c).normalized()
    side = n.cross(ref)
    ang = [math.atan2((p - c).dot(side), (p - c).dot(ref)) for p in pts]
    return [p for _, p in sorted(zip(ang, pts), key=lambda q: q[0])]


def gable_roof(b, x, y, eaves, pitch, ridge_axis, overhang=0.35, skip_gable=()):
    """Pitched slate roof over footprint x, y with gables at the ridge ends."""
    (x0, x1), (y0, y1) = x, y
    tan = math.tan(math.radians(pitch))
    if ridge_axis == "x":
        half = (y1 - y0) / 2
        ym, zr = (y0 + y1) / 2, eaves + half * tan
        ze = eaves - overhang * tan
        ya, yb = y0 - overhang, y1 + overhang
        xa, xb = x0 - overhang, x1 + overhang
        front = [(xa, ya, ze), (xb, ya, ze), (xb, ym, zr), (xa, ym, zr)]
        back = [(xb, yb, ze), (xa, yb, ze), (xa, ym, zr), (xb, ym, zr)]
        b.tiled(front, X, "slate")
        b.tiled(back, -X, "slate")
        if b.detail < 2:
            # roof edge thickness / fascia, verge barge boards
            b.rect((xa, ya, ze - 0.2), X * (xb - xa), Z * 0.2, "white")
            b.rect((xb, yb, ze - 0.2), X * (xa - xb), Z * 0.2, "white")
            for xg, s in ((xa, -1), (xb, 1)):
                if (s < 0 and "-x" in skip_gable) or (s > 0 and "+x" in skip_gable):
                    continue
                strip_f = [(xg, ya, ze - 0.25), (xg, ym, zr - 0.25), (xg, ym, zr), (xg, ya, ze)]
                strip_b = [(xg, ym, zr - 0.25), (xg, yb, ze - 0.25), (xg, yb, ze), (xg, ym, zr)]
                for st in (strip_f, strip_b):
                    b.tiled(sorted_ccw(st, X * s), Y, "white", stretch=True)
        for xg, s, name in ((x0, -1, "-x"), (x1, 1, "+x")):
            if name in skip_gable:
                continue
            tri = [(xg, y0, eaves), (xg, y1, eaves), (xg, ym, zr)]
            b.tiled(sorted_ccw(tri, X * s), Y, "brick")
        if b.detail == 0:
            b.box((xa, ym - 0.13, zr - 0.05), (xb, ym + 0.13, zr + 0.12), "terracotta", skip=("-z",))
            for yy, s in ((y0 - overhang, -1), (y1 + overhang, 1)):
                g0 = (xa, yy - 0.12 if s < 0 else yy, ze - 0.22)
                g1 = (xb, yy if s < 0 else yy + 0.12, ze - 0.1)
                b.box(g0, g1, "blackiron")
        return zr
    else:  # ridge along y
        half = (x1 - x0) / 2
        xm, zr = (x0 + x1) / 2, eaves + half * tan
        ze = eaves - overhang * tan
        xa, xb = x0 - overhang, x1 + overhang
        ya, yb = y0 - overhang, y1 + overhang
        left = [(xa, yb, ze), (xa, ya, ze), (xm, ya, zr), (xm, yb, zr)]
        right = [(xb, ya, ze), (xb, yb, ze), (xm, yb, zr), (xm, ya, zr)]
        b.tiled(left, -Y, "slate")
        b.tiled(right, Y, "slate")
        if b.detail < 2:
            b.rect((xa, yb, ze - 0.2), Y * (ya - yb), Z * 0.2, "white")
            b.rect((xb, ya, ze - 0.2), Y * (yb - ya), Z * 0.2, "white")
            for yg, s in ((ya, -1), (yb, 1)):
                strip_l = [(xa, yg, ze - 0.25), (xm, yg, zr - 0.25), (xm, yg, zr), (xa, yg, ze)]
                strip_r = [(xm, yg, zr - 0.25), (xb, yg, ze - 0.25), (xb, yg, ze), (xm, yg, zr)]
                for st in (strip_l, strip_r):
                    b.tiled(sorted_ccw(st, Y * s), X, "white", stretch=True)
        for yg, s, name in ((y0, -1, "-y"), (y1, 1, "+y")):
            if name in skip_gable:
                continue
            tri = [(x0, yg, eaves), (x1, yg, eaves), (xm, yg, zr)]
            b.tiled(sorted_ccw(tri, Y * s), X, "brick")
        if b.detail == 0:
            b.box((xm - 0.13, ya, zr - 0.05), (xm + 0.13, yb, zr + 0.12), "terracotta", skip=("-z",))
            for xx, s in ((xa, -1), (xb, 1)):
                g0 = (xx - 0.12 if s < 0 else xx, ya, ze - 0.22)
                g1 = (xx if s < 0 else xx + 0.12, yb, ze - 0.1)
                b.box(g0, g1, "blackiron")
        return zr


def chimney(b, x, y, z0, z1, w=1.1, d=0.6):
    b.box((x - w / 2, y - d / 2, z0), (x + w / 2, y + d / 2, z1), "brick", skip=("-z",))
    b.box((x - w / 2 - 0.06, y - d / 2 - 0.06, z1 - 0.35), (x + w / 2 + 0.06, y + d / 2 + 0.06, z1 - 0.2),
          "stone")
    if b.detail == 0:
        for k in (-1, 1):
            b.prism((x + k * w / 4, y), 0.13, z1, z1 + 0.55, "terracotta")


def building(b, win):
    hx, hy, he = HALL["x"], HALL["y"], HALL["eaves"]
    ox, oy, oe = HOUSE["x"], HOUSE["y"], HOUSE["eaves"]
    # stone plinth (ground to floor level) around both blocks
    b.box((hx[0], hy[0] - 0.05, 0), (hx[1] + 0.05, hy[1], FLOOR), "stone", skip=("-z", "-x", "+y"))
    b.box((ox[0] - 0.05, oy[0] - 0.05, 0), (ox[1], oy[1], FLOOR), "stone", skip=("-z", "+y"))
    b.tiled([(hx[0], hy[1], PH), (hx[1] + 0.05, hy[1], PH), (hx[1] + 0.05, hy[1], FLOOR), (hx[0], hy[1], FLOOR)],
            X, "stone")
    b.tiled([(ox[0] - 0.05, oy[1], FLOOR), (ox[0] - 0.05, oy[1], PH), (ox[1], oy[1], PH), (ox[1], oy[1], FLOOR)][::-1],
            X, "stone")
    win_t = (FLOOR + 0.9, FLOOR + 3.0)
    # booking hall: road side (-y)
    front = Wall((0, -1, 0), -hy[0])
    facade(b, win, front, hx, (FLOOR, he), [
        dict(h=(-4.6, -3.4), t=win_t, kind="window", room=0),
        dict(h=(-1.6, -0.4), t=win_t, kind="window", room=0),
        dict(h=(2.2, 3.8), t=(FLOOR, FLOOR + 2.5), kind="door"),
        dict(h=(5.6, 6.8), t=win_t, kind="window", room=0),
        dict(h=(8.6, 9.8), t=win_t, kind="window", room=0),
    ])
    # booking hall: platform side (+y), under the canopy
    back = Wall((0, 1, 0), hy[1])
    facade(b, win, back, hx, (FLOOR, he), [
        dict(h=(-3.2, -2.0), t=(FLOOR, FLOOR + 2.3), kind="door"),
        dict(h=(0.0, 1.2), t=win_t, kind="window", room=0),
        dict(h=(3.9, 5.5), t=(FLOOR, FLOOR + 2.5), kind="door"),
        dict(h=(7.2, 8.4), t=win_t, kind="window", room=1),
        dict(h=(9.8, 11.0), t=win_t, kind="window", room=1),
    ])
    # booking hall: gable end (+x)
    end = Wall((1, 0, 0), hx[1])
    facade(b, win, end, hy, (FLOOR, he), [dict(h=(-11.9, -10.6), t=win_t, kind="window", room=1)])
    quoins(b, (hx[1], hy[0]), -X, Y, FLOOR, he)
    quoins(b, (hx[1], hy[1]), -X, -Y, FLOOR, he)
    zr = gable_roof(b, hx, hy, he, HALL["pitch"], "x", skip_gable=("-x",))
    chimney(b, 7.5, (hy[0] + hy[1]) / 2, zr - 0.6, zr + 1.3)

    # station master's house
    up_t = (FLOOR + 4.1, FLOOR + 5.8)
    hf = Wall((0, -1, 0), -oy[0])
    facade(b, win, hf, ox, (FLOOR, oe), [
        dict(h=(-12.8, -11.6), t=win_t, kind="window", room=6),
        dict(h=(-9.4, -8.4), t=(FLOOR, FLOOR + 2.3), kind="door"),
        dict(h=(-12.8, -11.6), t=up_t, kind="window", room=7),
        dict(h=(-9.5, -8.3), t=up_t, kind="window", room=8),
    ])
    hs = Wall((-1, 0, 0), -ox[0])
    facade(b, win, hs, oy, (FLOOR, oe), [
        dict(h=(-13.0, -11.8), t=win_t, kind="window", room=12),
        dict(h=(-11.0, -9.8), t=up_t, kind="window", room=13),
    ])
    hb = Wall((0, 1, 0), oy[1])
    facade(b, win, hb, ox, (FLOOR, oe), [
        dict(h=(-12.6, -11.4), t=win_t, kind="window", room=17),
        dict(h=(-12.6, -11.4), t=up_t, kind="window", room=18),
        dict(h=(-9.0, -7.8), t=up_t, kind="window", room=19),
    ])
    he_ = Wall((1, 0, 0), ox[1])   # side facing the hall roof: plain wall above the hall roof line
    facade(b, win, he_, (oy[0], hy[0]), (FLOOR, oe), [])        # strip in front of the hall
    facade(b, win, he_, (hy[0], oy[1]), (he - 0.6, oe), [])     # above the hall roof
    quoins(b, (ox[0], oy[0]), X, Y, FLOOR, oe)
    quoins(b, (ox[1], oy[0]), -X, Y, FLOOR, oe)
    quoins(b, (ox[0], oy[1]), X, -Y, FLOOR, oe)
    zr2 = gable_roof(b, ox, oy, oe, HOUSE["pitch"], "y")
    chimney(b, (ox[0] + ox[1]) / 2, oy[0] + 2.2, zr2 - 1.5, zr2 + 1.0)

    # entrance steps (road side, ground -> floor)
    if b.detail == 0:
        n = 6
        for k in range(n):
            z = FLOOR * (k + 1) / n
            yk = hy[0] - 0.05 - (n - k) * 0.3
            b.box((1.8, yk, 0 if k == 0 else FLOOR * k / n), (4.2, hy[0] - 0.05, z), "stone",
                  skip=("-z", "+y"))
    else:
        b.tiled(sorted_ccw([(1.8, hy[0] - 1.85, 0), (4.2, hy[0] - 1.85, 0), (4.2, hy[0], FLOOR),
                            (1.8, hy[0], FLOOR)], Vector((0, -1, 1))), X, "stone")


def canopy(b):
    x0, x1 = CANOPY["x"]
    yw, yf = HALL["y"][1], CANOPY["y_front"]
    zw, zf, vh = CANOPY["z_wall"], CANOPY["z_front"], CANOPY["valance"]
    t = 0.15
    top = [(x0, yw, zw), (x1, yw, zw), (x1, yf, zf), (x0, yf, zf)]          # faces up
    b.tiled(top, X, "slate")
    under = [(x0, yf, zf - t), (x1, yf, zf - t), (x1, yw, zw - t), (x0, yw, zw - t)]  # faces down
    b.tiled(under, X, "boards")
    b.rect((x0, yf, zf - t), X * (x1 - x0), Z * t, "white")                       # front edge
    b.tiled(sorted_ccw([(x1, yf, zf - t), (x1, yw, zw - t), (x1, yw, zw), (x1, yf, zf)], X), Y, "white")
    # valance: front (both faces) and the open end
    vt = zf - t
    b.rect((x0, yf - 0.01, vt - vh), X * (x1 - x0), Z * vh, "valance", stretch=b.detail == 2)
    b.rect((x1, yf + 0.01, vt - vh), X * (x0 - x1), Z * vh, "valance", stretch=b.detail == 2)
    end_out = [(x1 + 0.01, yf, vt - vh), (x1 + 0.01, yw, zw - t - vh), (x1 + 0.01, yw, zw - t),
               (x1 + 0.01, yf, vt)]
    b.tiled(sorted_ccw(end_out, X), -Y, "valance")
    end_in = [(p[0] - 0.02, p[1], p[2]) for p in end_out]
    b.tiled(sorted_ccw(end_in, -X), Y, "valance")
    if b.detail < 2:
        # beam + columns
        yb = yf - 0.6
        zb = zw + (zf - zw) * (yb - yw) / (yf - yw) - t
        b.box((x0, yb - 0.12, zb - 0.3), (x1 - 0.3, yb + 0.12, zb), "paint", skip=("+z",))
        for xc in range(int(x0) + 2, int(x1), 4):
            b.prism((xc, yb), 0.1, PH, zb - 0.3, "paint", sides=8 if b.detail == 0 else 4)
            if b.detail == 0:
                for s in (-1, 1):  # simple spandrel brackets
                    b.tiled(sorted_ccw([(xc, yb, zb - 1.2), (xc + s * 0.9, yb, zb - 0.3), (xc, yb, zb - 0.3)],
                                       Y), X, "paint", stretch=True)
                    b.tiled(sorted_ccw([(xc, yb, zb - 1.2), (xc + s * 0.9, yb, zb - 0.3), (xc, yb, zb - 0.3)],
                                       -Y), X, "paint", stretch=True)


def shelter(b):
    x0, x1 = SHELTER["x"]
    y0, y1 = SHELTER["y"]
    zf, zb = SHELTER["z_front"], SHELTER["z_back"]
    tw = 0.1
    # back wall (both faces) and side walls (both faces), boards
    b.rect((x1, y1, PH), X * (x0 - x1), Z * (zb - PH), "boards")
    b.rect((x0, y1 - tw, PH), X * (x1 - x0), Z * (zb - PH), "boards")
    for xs, s in ((x0, -1), (x1, 1)):
        side = [(xs, y0, PH), (xs, y1, PH), (xs, y1, zb), (xs, y0, zf)]
        b.tiled(sorted_ccw(side, X * s), Y, "boards")
        inner = [(xs - s * tw, y0, PH), (xs - s * tw, y1, PH), (xs - s * tw, y1, zb), (xs - s * tw, y0, zf)]
        b.tiled(sorted_ccw(inner, -X * s), Y, "boards")
    # roof (lean-to falling to the back), overhang at the front
    ov = 0.7
    yf = y0 - ov
    zff = zf + (zf - zb) * ov / (y1 - y0)
    b.tiled([(x0 - 0.3, yf, zff), (x1 + 0.3, yf, zff), (x1 + 0.3, y1 + 0.15, zb - 0.03),
             (x0 - 0.3, y1 + 0.15, zb - 0.03)], X, "slate")
    b.tiled([(x0 - 0.3, y1 + 0.15, zb - 0.15), (x1 + 0.3, y1 + 0.15, zb - 0.15), (x1 + 0.3, yf, zff - 0.12),
             (x0 - 0.3, yf, zff - 0.12)], X, "boards")
    b.rect((x0 - 0.3, yf - 0.01, zff - 0.12 - 0.45), X * (x1 - x0 + 0.6), Z * 0.45, "valance",
           stretch=b.detail == 2)
    b.rect((x1 + 0.3, yf + 0.01, zff - 0.12 - 0.45), X * -(x1 - x0 + 0.6), Z * 0.45, "valance",
           stretch=b.detail == 2)
    if b.detail < 2:
        b.prism(((x0 + x1) / 2, y0), 0.08, PH, zf, "paint", sides=8 if b.detail == 0 else 4)
    if b.detail == 0:  # bench
        b.box((x0 + 0.8, y1 - 0.55, PH + 0.42), (x1 - 0.8, y1 - 0.12, PH + 0.47), "timber")
        b.box((x0 + 0.8, y1 - 0.16, PH + 0.5), (x1 - 0.8, y1 - 0.12, PH + 0.9), "timber")
        for xl in (x0 + 1.0, (x0 + x1) / 2, x1 - 1.0):
            b.box((xl - 0.04, y1 - 0.5, PH), (xl + 0.04, y1 - 0.16, PH + 0.42), "blackiron")


def stair(b, x_top, y0, y1, z_bottom, z_top, flights=2, landing=1.5):
    """Straight stair running from x_top (top) towards -x, with intermediate landing."""
    rise_total = z_top - z_bottom
    n = 20
    steps = flights * n
    rise = rise_total / steps
    go = 0.28
    x = x_top
    z = z_top
    for f in range(flights):
        xs, zs = x, z
        if b.detail == 0:
            for k in range(n):
                # riser at x, tread from x to x-go, going down
                b.tiled(sorted_ccw([(x, y0, z - rise), (x, y1, z - rise), (x, y1, z), (x, y0, z)], X),
                        Y, "concrete")
                b.tiled([(x - go, y0, z - rise), (x, y0, z - rise), (x, y1, z - rise), (x - go, y1, z - rise)],
                        X, "concrete")
                x -= go
                z -= rise
        else:
            xe, ze = x - n * go, z - n * rise
            b.tiled(sorted_ccw([(x, y0, z), (x, y1, z), (xe, y1, ze), (xe, y0, ze)], Vector((-rise, 0, go))),
                    Y, "concrete")
            x, z = xe, ze
        # stringers / parapets along the flight (lattice both faces, iron strings)
        for yy, s in ((y0, -1), (y1, 1)):
            pts = [(xs, yy, zs), (x, yy, z), (x, yy, z + 1.1), (xs, yy, zs + 1.1)]
            b.tiled(sorted_ccw(pts, Y * s), X, "lattice", stretch=b.detail > 0)
            b.tiled(sorted_ccw(pts, -Y * s), X, "lattice", stretch=b.detail > 0)
            under = [(xs, yy, zs - 0.35), (x, yy, z - 0.35), (x, yy, z), (xs, yy, zs)]
            b.tiled(sorted_ccw(under, Y * s), X, "paint", stretch=True)
        b.tiled(sorted_ccw([(xs, y0, zs - 0.35), (xs, y1, zs - 0.35), (x, y1, z - 0.35), (x, y0, z - 0.35)],
                           Vector((rise, 0, -go))), Y, "paint", stretch=True)
        if f < flights - 1:
            b.box((x - landing, y0, z - 0.3), (x, y1, z), {"+z": "concrete", "-z": "paint", "-y": "paint",
                                                           "+y": "paint", "-x": "paint"})
            if b.detail < 2:
                for yy in (y0 + 0.1, y1 - 0.1):
                    b.box((x - landing + 0.05, yy - 0.1, z_bottom), (x - landing + 0.25, yy + 0.1, z - 0.3),
                          "paint")
            x -= landing


def footbridge(b):
    x0, x1 = BRIDGE_X, BRIDGE_X + 2.2
    ya, yb = P1[0] + 0.4, P2[1] - 0.2   # deck from over P1 to over P2
    zt, zu = DECK_Z, DECK_Z - 0.25
    b.box((x0, ya, zu), (x1, yb, zt), {"+z": "timber", "-z": "paint", "-y": "paint", "+y": "paint",
                                       "-x": "paint", "+x": "paint"})
    for xx, s in ((x0, -1), (x1, 1)):
        pts = [(xx, yb, zt), (xx, ya, zt), (xx, ya, zt + 1.6), (xx, yb, zt + 1.6)]
        b.tiled(sorted_ccw(pts, X * s), Y, "lattice", stretch=b.detail == 2)
        b.tiled(sorted_ccw(pts, -X * s), Y, "lattice", stretch=b.detail == 2)
        if b.detail < 2:
            b.box((xx - 0.06, ya, zt + 1.6), (xx + 0.06, yb, zt + 1.72), "paint")
    # columns on the platforms
    if b.detail < 2:
        for yc in (TRACK_Y - 6.2, TRACK_Y + 6.2):
            for xc in (x0 + 0.15, x1 - 0.15):
                b.box((xc - 0.12, yc - 0.12, PH), (xc + 0.12, yc + 0.12, zu), "paint", skip=("-z", "+z"))
    # stairs down to each platform (running towards -x from the deck)
    stair(b, x0, P1[0] + 0.4, P1[0] + 2.4, PH, zt)
    stair(b, x0, P2[1] - 2.2, P2[1] - 0.2, PH, zt)


def name_board(b, x, y, facing):
    """Running-in board on two posts; facing = +1 (board faces +y) or -1."""
    w, z0, z1 = 4.0, 2.1, 3.0
    for xp in (x - w / 2 + 0.3, x + w / 2 - 0.3):
        b.box((xp - 0.05, y - 0.05, PH), (xp + 0.05, y + 0.05, z1 + 0.1), "blackiron", skip=("-z",))
    for sgn in (1, -1):  # one outward-facing board face on each side, text reading left-to-right
        yy = y + sgn * 0.06
        b.rect((x + sgn * w / 2, yy, z0), X * (-sgn * w), Z * (z1 - z0), "sign", stretch=True)
    b.box((x - w / 2, y - 0.06, z1), (x + w / 2, y + 0.06, z1 + 0.05), "blackiron")
    b.box((x - w / 2, y - 0.06, z0 - 0.05), (x + w / 2, y + 0.06, z0), "blackiron")


def build_main(detail):
    b = Builder(detail)
    win = Windows()
    platform(b, *P1, track_side=+1)
    building(b, win)
    canopy(b)
    if DOUBLE:
        platform(b, *P2, track_side=-1)
        shelter(b)
        footbridge(b)
    if detail < 2:
        name_board(b, -40.0, P1[0] + 1.6, +1)
        if DOUBLE:
            name_board(b, -40.0, P2[1] - 1.2, -1)
        else:
            name_board(b, 40.0, P1[0] + 1.6, +1)
    return b, win


def build_lod2():
    """Silhouette-only far LOD (target <= 500 tris), sharing the main textures."""
    b = Builder(2)
    win = Windows()
    for (y0, y1) in ((P1, P2) if DOUBLE else (P1,)):
        b.box((-PX - RAMP / 2, y0, 0), (PX + RAMP / 2, y1, PH), {"+z": "tarmac", "-y": "engbrick", "+y": "engbrick",
                                                              "-x": "engbrick", "+x": "engbrick"})
    hx, hy, he = HALL["x"], HALL["y"], HALL["eaves"]
    ox, oy, oe = HOUSE["x"], HOUSE["y"], HOUSE["eaves"]
    b.box((hx[0], hy[0], 0), (hx[1], hy[1], he), {"-y": "brick", "+y": "brick", "+x": "brick"})
    b.box((ox[0], oy[0], 0), (ox[1], oy[1], oe), {"-y": "brick", "+y": "brick", "+x": "brick", "-x": "brick"})
    gable_roof(b, hx, hy, he, HALL["pitch"], "x", overhang=0.3, skip_gable=("-x",))
    gable_roof(b, ox, oy, oe, HOUSE["pitch"], "y", overhang=0.3)
    canopy(b)
    if DOUBLE:
        shelter(b)
        footbridge(b)
    return b, win


def lod2_windows(win_main):
    """LOD2_Win: the same windows (identical UVs), floated in front of the flat LOD2 walls."""
    w = Windows()
    for bl, br, tr, tl, ww, hh, room in win_main.items:
        nrm = (br - bl).cross(tl - bl).normalized()
        off = nrm * (REVEAL + 0.04)
        w.add(bl + off, br + off, tr + off, tl + off, ww, hh, room)
    return w


def configure(key):
    global NAME, OUT, DOUBLE, DY, TRACK_Y
    cfg = LAYOUTS[key]
    NAME, DOUBLE, DY, TRACK_Y = cfg["name"], cfg["double"], cfg["dy"], cfg["track_y"]
    OUT = ROOT / "ProjectFiles" / NAME


def main(variant=K.DEFAULT_VARIANT, key="01"):
    from mathutils import Matrix
    configure(key)
    K.reset()
    b0, win0 = build_main(0)
    main_obj = b0.to_object(NAME)
    win_obj = win0.build(NAME + "_Win")
    b1, win1 = build_main(1)
    lod1 = b1.to_object(NAME + "_LOD1")
    lod1_win = win1.build(NAME + "_LOD1_Win")
    b2, _ = build_lod2()
    lod2 = b2.to_object(NAME + "_LOD2")
    lod2_win = lod2_windows(win0).build(NAME + "_LOD2_Win")
    for o in (main_obj, win_obj, lod1, lod1_win, lod2, lod2_win):
        o.data.transform(Matrix.Translation((0, DY, 0)))   # centre the lot on the pivot
        K.export_fbx(o, OUT, variant)
    A.save(OUT, NAME)
    maps = ("BaseColor", "ControlMask", "MaskMap", "Normal")
    shared = {f"{NAME}_{lod}_{m}.png": f"{NAME}_{m}.png" for lod in ("LOD1", "LOD2") for m in maps}
    (OUT / "settings.json").write_text(json.dumps({"sharedAssets": shared}, indent=2) + "\n")
    stats = {o.name: K.tris(o) for o in (main_obj, win_obj, lod1, lod1_win, lod2, lod2_win)}
    print(NAME, json.dumps(stats))
    return stats


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    variant = args[0] if args else K.DEFAULT_VARIANT
    for key in (args[1:] or LAYOUTS):
        main(variant, key)
