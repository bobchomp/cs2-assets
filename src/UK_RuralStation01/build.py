"""Rural British railway station ("Ashcombe") for Cities: Skylines II, in two layouts.

  UK_RuralStation01  two platforms, double track, footbridge + shelter   lot 25 x 5 cells (200 x 40 m)
  UK_RuralStation02  single platform, single track                       lot 25 x 3 cells (200 x 24 m)

Run: <python-with-bpy> src/UK_RuralStation01/build.py [variant] [01|02]   (default: both)
Output: ProjectFiles/<name>/  (see docs/STATION.md)

Blender space: metres, Z up, X along the track, -Y = road side (front), pivot = lot centre at ground.
Geometry is modelled in one shared frame and shifted by DY so each lot is centred on the origin.

Detail levels: Builder.detail 0 = main mesh (everything), 1 = LOD1 (no small parts, simplified
lamps/stairs), 2 = LOD2 (silhouette only). Every decorative function checks it.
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
LIP = 0.08                     # coping overhang beyond the platform wall
FLOOR = 1.0                    # building floor / top of stone plinth
HALL = dict(x=(-6.0, 12.0), y=(-14.5, -8.0), eaves=5.0, pitch=40)
HOUSE = dict(x=(-14.0, -6.0), y=(-15.5, -8.0), eaves=7.6, pitch=45)
CANOPY = dict(x=(-6.0, 16.0), y_front=-3.0, z_wall=4.55, z_front=4.15, valance=0.6)
SHELTER = dict(x=(4.0, 14.0), y=(8.0, 10.15), z_front=3.55, z_back=3.25)
BRIDGE_X = 40.0                # footbridge deck x 40..42.2
DECK_Z = 8.0                   # deck top; underside 7.75 clears the 7.7 m catenary poles
REVEAL = 0.15

# ---- materials ---------------------------------------------------------------------------
MATS = {name: A.uv_tile(name) for name in A.CELLS}
MATS["blackiron"] = MATS["iron"]
for _i in range(8):
    MATS[f"enamel{_i}"] = (A.uv_sub("enamel", f"enamel{_i}"), (1.6, 0.2))
ENAMEL = {t: f"enamel{i}" for i, t in enumerate(A.ENAMEL)}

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
        u = Vector(u)
        u = u - n * u.dot(n)
        if u.length < 1e-9:
            u = n.orthogonal()
        u.normalize()
        v = n.cross(u)
        if flip_v:
            v = -v
        (u0, v0, u1, v1), (tw, th) = MATS[mat]
        st = [(p.dot(u), p.dot(v)) for p in pts]
        o = pts[0] - u * st[0][0] - v * st[0][1]   # plane point at s = t = 0
        smin, smax = min(s for s, _ in st), max(s for s, _ in st)
        tmin, tmax = min(t for _, t in st), max(t for _, t in st)
        if stretch or self.detail == 2:
            uvs = [(u0 + (s - smin) / max(smax - smin, 1e-6) * (u1 - u0),
                    v0 + (t - tmin) / max(tmax - tmin, 1e-6) * (v1 - v0)) for s, t in st]
            self.poly(pts, uvs)
            return
        for i in range(math.floor(smin / tw + 1e-6), math.ceil(smax / tw - 1e-6)):
            for j in range(math.floor(tmin / th + 1e-6), math.ceil(tmax / th - 1e-6)):
                poly = clip(st, i * tw, (i + 1) * tw, j * th, (j + 1) * th)
                if len(poly) < 3 or area(poly) < 1e-6:
                    continue
                p3 = [o + u * s + v * t for s, t in poly]
                uvs = [(u0 + (s / tw - i) * (u1 - u0), v0 + (t / th - j) * (v1 - v0)) for s, t in poly]
                self.poly(p3, uvs)

    def both(self, pts, u, mat, gap=0.003, **kw):
        """Two-sided planar face: front and back copies 3 mm apart (no coincident faces)."""
        pts = [Vector(p) for p in pts]
        n = (pts[1] - pts[0]).cross(pts[2] - pts[0])
        if n.length < 1e-12:
            n = (pts[2] - pts[0]).cross(pts[3] - pts[0])
        n.normalize()
        self.tiled([p + n * gap / 2 for p in pts], u, mat, **kw)
        self.tiled([p - n * gap / 2 for p in reversed(pts)], -Vector(u), mat, **kw)

    def rect(self, p0, a, b, mat, **kw):
        p0, a, b = Vector(p0), Vector(a), Vector(b)
        self.tiled([p0, p0 + a, p0 + a + b, p0 + b], a, mat, **kw)

    def card(self, p0, a, b, mat, double=True):
        """Stretched card (whole cell / sub-rect on one face). Back face reads left-to-right too."""
        p0, a, b = Vector(p0), Vector(a), Vector(b)
        (u0, v0, u1, v1), _ = MATS[mat]
        self.poly([p0, p0 + a, p0 + a + b, p0 + b], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
        if double:
            q = p0 + a - a.cross(b).normalized() * 0.003
            self.poly([q, q - a, q - a + b, q + b], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)])

    def uvquad(self, pts, uvs_frac, mat, double=False):
        """Quad with UVs given as fractions (0..1) of the material's cell."""
        (u0, v0, u1, v1), _ = MATS[mat]
        uvs = [(u0 + fu * (u1 - u0), v0 + fv * (v1 - v0)) for fu, fv in uvs_frac]
        self.poly([Vector(p) for p in pts], uvs)
        if double:
            P = [Vector(p) for p in pts]
            n = (P[1] - P[0]).cross(P[2] - P[0]).normalized() * 0.003
            self.poly([p - n for p in reversed(P)], list(reversed(uvs)))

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

    def prism(self, centre, radius, z0, z1, mat, sides=8, r1=None, cap=True):
        """Vertical (optionally tapered) n-gon column: sides plus top cap."""
        cx, cy = centre
        r1 = radius if r1 is None else r1

        def ring(r, z):
            return [(cx + r * math.cos(2 * math.pi * k / sides + math.pi / sides),
                     cy + r * math.sin(2 * math.pi * k / sides + math.pi / sides), z) for k in range(sides)]
        lo, hi = ring(radius, z0), ring(r1, z1)
        for k in range(sides):
            a, b = lo[k], lo[(k + 1) % sides]
            self.tiled([a, b, hi[(k + 1) % sides], hi[k]], (b[0] - a[0], b[1] - a[1], 0), mat, stretch=True)
        if cap and r1 > 1e-4:
            self.tiled(hi, X, mat, stretch=True)

    def bar(self, p, q, r, mat, sides=6):
        """Cylinder (no caps) between two 3D points."""
        p, q = Vector(p), Vector(q)
        d = (q - p).normalized()
        u = d.cross(Z if abs(d.z) < 0.9 else X).normalized()
        v = d.cross(u)
        ring = [(math.cos(2 * math.pi * k / sides), math.sin(2 * math.pi * k / sides)) for k in range(sides)]
        for k in range(sides):
            (ca, sa), (cb, sb) = ring[k], ring[(k + 1) % sides]
            oa, ob = (u * ca + v * sa) * r, (u * cb + v * sb) * r
            self.tiled([p + oa, p + ob, q + ob, q + oa], d, mat, stretch=True)

    def disc(self, centre, normal, up, radius, mat, sides=16):
        """Flat n-gon facing `normal`, with the cell's circle mapped onto it (up = image up)."""
        c, n, up = Vector(centre), Vector(normal).normalized(), Vector(up).normalized()
        right = up.cross(n)
        (u0, v0, u1, v1), _ = MATS[mat]
        pts, uvs = [], []
        for k in range(sides):
            a = 2 * math.pi * k / sides
            ca, sa = math.cos(a), math.sin(a)
            pts.append(c + (right * ca + up * sa) * radius)
            uvs.append((u0 + (0.5 + 0.5 * ca) * (u1 - u0), v0 + (0.5 + 0.5 * sa) * (v1 - v0)))
        self.poly(pts, uvs)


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


def sorted_ccw(pts, outward):
    """Order a convex planar polygon counter-clockwise as seen from `outward`."""
    pts = [Vector(p) for p in pts]
    c = sum(pts, Vector()) / len(pts)
    n = Vector(outward).normalized()
    ref = (pts[0] - c).normalized()
    side = n.cross(ref)
    ang = [math.atan2((p - c).dot(side), (p - c).dot(ref)) for p in pts]
    return [p for _, p in sorted(zip(ang, pts), key=lambda q: q[0])]


def aabb(p, q):
    return (tuple(min(p[i], q[i]) for i in range(3)), tuple(max(p[i], q[i]) for i in range(3)))


def side_of(n):
    for name, axis in (("x", 0), ("y", 1), ("z", 2)):
        if abs(n[axis]) > 0.5:
            return ("+" if n[axis] > 0 else "-") + name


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
        axis = self.u
        return world_h * (axis.x + axis.y)

    def span(self, a, b):
        s0, s1 = self.s_of(a), self.s_of(b)
        return min(s0, s1), max(s0, s1)

    def box(self, b, s0, s1, t0, t1, d0, d1, mat):
        """Box in wall space (s, t, depth outward); the back face against the wall is skipped."""
        b.box(*aabb(self.P(s0, t0, d0), self.P(s1, t1, d1)), mat, skip=(side_of(-self.n),))


def sash_window(b, wall, a, c, lo, hi):
    """Two-over-two sliding sash: box frame, meeting rail, glazing bars, sash horns."""
    r = REVEAL
    fw = 0.075
    w, h = c - a, hi - lo
    mid = lo + h * 0.5
    d0, d1 = -r, -r + 0.07
    wall.box(b, a, c, hi - fw, hi, d0, d1, "white")                 # head
    wall.box(b, a, c, lo, lo + fw, d0, d1, "white")                 # sill board
    wall.box(b, a, a + fw, lo + fw, hi - fw, d0, d1, "white")       # jambs
    wall.box(b, c - fw, c, lo + fw, hi - fw, d0, d1, "white")
    wall.box(b, a + fw, c - fw, mid - 0.035, mid + 0.035, d0, d1 + 0.01, "white")   # meeting rail
    m = (a + c) / 2
    wall.box(b, m - 0.018, m + 0.018, lo + fw, hi - fw, d0, d1 - 0.02, "white")     # glazing bar
    for x in (a + fw, c - fw - 0.04):                                                 # horns
        wall.box(b, x, x + 0.04, mid - 0.11, mid - 0.035, d0, d1 - 0.01, "white")


def facade(b, win, wall, h_range, t_range, openings, mat="brick"):
    """Wall panel h_range (world horizontal) x t_range (z) minus openings.

    openings: list of dict(h=(a, b), t=(t0, t1), kind="window"|"door", room=int, keystone=bool)
    """
    s0, s1 = wall.span(*h_range)
    t0, t1 = t_range
    ops = []
    for o in openings:
        a, c = wall.span(*o["h"])
        ops.append(dict(o, s=(a, c)))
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
        b.rect(wall.P(a, lo), -n * r, v * h, mat)
        b.rect(wall.P(c, lo, -r), n * r, v * h, mat)
        b.rect(wall.P(a, hi), -n * r, u * w, "stone")
        b.rect(wall.P(a, lo), u * w, -n * r, "stone")
        if o["kind"] == "door":
            fan = h >= 2.45                       # tall doors get a glazed fanlight
            leaf_top = hi - 0.5 if fan else hi
            b.card(wall.P(a, lo, -r), u * w, v * (leaf_top - lo), "door2" if w >= 1.5 else "door", double=False)
            if fan:
                win.add(wall.P(a, leaf_top + 0.08, -r), wall.P(c, leaf_top + 0.08, -r), wall.P(c, hi, -r),
                        wall.P(a, hi, -r), w, hi - leaf_top - 0.08, o.get("room", 0))
            if b.detail == 0:
                fw = 0.07
                wall.box(b, a, c, hi - fw, hi, -r, -r + 0.08, "white")
                wall.box(b, a, a + fw, lo, hi - fw, -r, -r + 0.08, "white")
                wall.box(b, c - fw, c, lo, hi - fw, -r, -r + 0.08, "white")
                if fan:
                    wall.box(b, a + fw, c - fw, leaf_top, leaf_top + 0.08, -r, -r + 0.08, "white")
                    m = (a + c) / 2
                    wall.box(b, m - 0.02, m + 0.02, leaf_top + 0.08, hi - fw, -r, -r + 0.05, "white")
        else:
            win.add(wall.P(a, lo, -r), wall.P(c, lo, -r), wall.P(c, hi, -r), wall.P(a, hi, -r), w, h, o["room"])
            if b.detail == 0:
                sash_window(b, wall, a, c, lo, hi)
        if b.detail == 0:
            # stone lintel (with keystone on the house) and projecting sill with drip
            wall.box(b, a - 0.12, c + 0.12, hi, hi + 0.28, 0, 0.04, "stone")
            if o.get("keystone"):
                m = (a + c) / 2
                wall.box(b, m - 0.11, m + 0.11, hi - 0.04, hi + 0.36, 0, 0.08, "stone")
            if o["kind"] == "window":
                wall.box(b, a - 0.08, c + 0.08, lo - 0.1, lo, -r, 0.07, "stone")
        elif b.detail == 1:
            wall.box(b, a - 0.12, c + 0.12, hi, hi + 0.28, 0, 0.04, "stone")


def band(b, wall, h_range, z0, z1, proud, mat="stone"):
    """Horizontal string course / cornice along a wall."""
    s0, s1 = wall.span(*h_range)
    wall.box(b, s0 - proud, s1 + proud, z0, z1, 0, proud, mat)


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
            q = Vector((cx, cy, zt)) - d * 0.02
            b.box(*aabb(p, q), "stone")
        k += 1
        z = zt


def chamfer(b, p0, p1, outward, proud=0.05, rise=0.06, mat="stone"):
    """Sloped weathering strip from a ledge edge (p0..p1, at the proud line) back up to the wall."""
    p0, p1, o = Vector(p0), Vector(p1), Vector(outward).normalized()
    a, bb = p0, p1
    c, d = p1 - o * proud + Z * rise, p0 - o * proud + Z * rise
    b.tiled(sorted_ccw([a, bb, c, d], o + Z), p1 - p0, mat)


# ---- roofs ------------------------------------------------------------------------------------
def gutter(b, p0, p1, outward, r=0.065):
    """Half-round cast-iron gutter hanging on the fascia between p0 and p1 (top edge level)."""
    p0, p1, o = Vector(p0), Vector(p1), Vector(outward).normalized()
    run = (p1 - p0).normalized()
    c0, c1 = p0 + o * r, p1 + o * r
    segs = 4
    prev = None
    for k in range(segs + 1):
        a = math.pi * k / segs                       # 0 = inner rim (fascia side) .. pi = outer rim
        off = -o * r * math.cos(a) - Z * r * math.sin(a)
        if prev is not None:
            b.tiled(sorted_ccw([c0 + prev, c1 + prev, c1 + off, c0 + off],
                               -Z * math.sin(a - math.pi / segs / 2) + o * -math.cos(a - math.pi / segs / 2)),
                    run, "iron", stretch=True)
        prev = off
    b.tiled(sorted_ccw([p0, p1, p1 + o * 2 * r, p0 + o * 2 * r], Z), run, "lead", stretch=True)


def downpipe(b, x, y, z_gutter, outward, overhang=0.35, z_ground=0.0):
    """Downpipe fixed to the wall at (x, y), swan-necked out to the gutter at the eaves overhang."""
    o = Vector(outward).normalized()
    c = Vector((x, y, 0)) + o * 0.07
    zt = z_gutter - 0.55
    b.prism((c.x, c.y), 0.04, z_ground + 0.12, zt, "iron", sides=6, cap=False)
    g = Vector((x, y, z_gutter - 0.12)) + o * (overhang + 0.06)
    b.bar(Vector((c.x, c.y, zt)), Vector((c.x, c.y, zt)) + o * 0.02 + Z * 0.12, 0.04, "iron", sides=6)
    b.bar(Vector((c.x, c.y, zt + 0.12)) + o * 0.02, g, 0.04, "iron", sides=6)       # swan neck
    for zc in (z_ground + 1.0, (z_ground + zt) / 2, zt - 0.3):                         # wall brackets
        b.box((c.x - 0.055, c.y - 0.055, zc), (c.x + 0.055, c.y + 0.055, zc + 0.05), "iron", skip=("-z",))
    b.prism((c.x + o.x * 0.04, c.y + o.y * 0.04), 0.055, z_ground, z_ground + 0.14, "iron", sides=6)  # shoe


def finial(b, x, y, z, up=0.75, down=0.45):
    """Turned timber finial above the gable apex and pendant below it."""
    b.prism((x, y), 0.06, z - down, z, "white", sides=6, r1=0.05)
    b.prism((x, y), 0.07, z, z + up * 0.35, "white", sides=6, r1=0.07)
    b.prism((x, y), 0.07, z + up * 0.35, z + up, "white", sides=6, r1=0.005)


def gable_roof(b, x, y, eaves, pitch, ridge_axis, overhang=0.35, skip_gable=(), gutters=(True, True)):
    """Pitched slate roof with soffits, decorative bargeboards, finials, ridge roll and gutters."""
    (x0, x1), (y0, y1) = x, y
    tan = math.tan(math.radians(pitch))
    if ridge_axis == "y":   # build in a rotated frame: swap axes, then map points back
        return _gable_roof_y(b, x, y, eaves, pitch, overhang, skip_gable, gutters)
    half = (y1 - y0) / 2
    ym, zr = (y0 + y1) / 2, eaves + half * tan
    ze = eaves - overhang * tan
    ya, yb = y0 - overhang, y1 + overhang
    xa, xb = x0 - overhang, x1 + overhang
    b.tiled([(xa, ya, ze), (xb, ya, ze), (xb, ym, zr), (xa, ym, zr)], X, "slate")
    b.tiled([(xb, yb, ze), (xa, yb, ze), (xa, ym, zr), (xb, ym, zr)], -X, "slate")
    for xg, s, name in ((x0, -1, "-x"), (x1, 1, "+x")):
        if name not in skip_gable:
            b.tiled(sorted_ccw([(xg, y0, eaves), (xg, y1, eaves), (xg, ym, zr)], X * s), Y, "brick")
    if b.detail == 2:
        return zr
    fz = ze - 0.2
    b.rect((xa, ya, fz), X * (xb - xa), Z * 0.2, "white")                          # fascias
    b.rect((xb, yb, fz), X * (xa - xb), Z * 0.2, "white")
    # soffits under the eaves overhang (face down)
    b.tiled([(xa, y0, fz), (xb, y0, fz), (xb, ya, fz), (xa, ya, fz)], X, "white")
    b.tiled([(xa, yb, fz), (xb, yb, fz), (xb, y1, fz), (xa, y1, fz)], X, "white")
    for xg, s, name in ((xa, -1, "-x"), (xb, 1, "+x")):
        if name in skip_gable:
            continue
        xin = x0 if s < 0 else x1
        # sloped verge soffit (faces down/out), from the gable wall to the bargeboard line
        for (ya_, za_), (yb_, zb_) in (((ya, ze), (ym, zr)), ((ym, zr), (yb, ze))):
            pts = [(xin, ya_, za_ - 0.02), (xg, ya_, za_ - 0.02), (xg, yb_, zb_ - 0.02), (xin, yb_, zb_ - 0.02)]
            b.tiled(sorted_ccw(pts, Vector((0, 0, -1))), Y, "white", stretch=True)
            # decorative bargeboard card hanging under the verge (both faces)
            p0 = Vector((xg + s * 0.01, ya_, za_ - 0.02))
            run = Vector((0, yb_ - ya_, zb_ - za_))
            b.both(sorted_ccw([p0, p0 + run, p0 + run - Z * 0.4, p0 - Z * 0.4], X * s), run, "bargeboard")
        if b.detail == 0:
            finial(b, xg + s * 0.02, ym, zr + 0.05)
    if b.detail == 0:
        b.box((xa, ym - 0.1, zr - 0.04), (xb, ym + 0.1, zr + 0.06), "terracotta", skip=("-z",))
        b.bar((xa, ym, zr + 0.06), (xb, ym, zr + 0.06), 0.09, "terracotta", sides=6)
        if gutters[0]:
            gutter(b, (xa, ya, fz + 0.16), (xb, ya, fz + 0.16), -Y)
        if gutters[1]:
            gutter(b, (xb, yb, fz + 0.16), (xa, yb, fz + 0.16), Y)
    return zr


def _gable_roof_y(b, x, y, eaves, pitch, overhang, skip_gable, gutters):
    """Ridge along Y (house): same as gable_roof with the axes swapped."""
    (x0, x1), (y0, y1) = x, y
    tan = math.tan(math.radians(pitch))
    half = (x1 - x0) / 2
    xm, zr = (x0 + x1) / 2, eaves + half * tan
    ze = eaves - overhang * tan
    xa, xb = x0 - overhang, x1 + overhang
    ya, yb = y0 - overhang, y1 + overhang
    b.tiled([(xa, yb, ze), (xa, ya, ze), (xm, ya, zr), (xm, yb, zr)], -Y, "slate")
    b.tiled([(xb, ya, ze), (xb, yb, ze), (xm, yb, zr), (xm, ya, zr)], Y, "slate")
    for yg, s, name in ((y0, -1, "-y"), (y1, 1, "+y")):
        if name not in skip_gable:
            b.tiled(sorted_ccw([(x0, yg, eaves), (x1, yg, eaves), (xm, yg, zr)], Y * s), X, "brick")
    if b.detail == 2:
        return zr
    fz = ze - 0.2
    b.rect((xa, yb, fz), Y * (ya - yb), Z * 0.2, "white")
    b.rect((xb, ya, fz), Y * (yb - ya), Z * 0.2, "white")
    b.tiled([(x0, ya, fz), (x0, yb, fz), (xa, yb, fz), (xa, ya, fz)], Y, "white")
    b.tiled([(xb, ya, fz), (xb, yb, fz), (x1, yb, fz), (x1, ya, fz)], Y, "white")
    for yg, s, name in ((ya, -1, "-y"), (yb, 1, "+y")):
        if name in skip_gable:
            continue
        yin = y0 if s < 0 else y1
        for (xa_, za_), (xb_, zb_) in (((xa, ze), (xm, zr)), ((xm, zr), (xb, ze))):
            pts = [(xa_, yin, za_ - 0.02), (xa_, yg, za_ - 0.02), (xb_, yg, zb_ - 0.02), (xb_, yin, zb_ - 0.02)]
            b.tiled(sorted_ccw(pts, Vector((0, 0, -1))), X, "white", stretch=True)
            p0 = Vector((xa_, yg + s * 0.01, za_ - 0.02))
            run = Vector((xb_ - xa_, 0, zb_ - za_))
            b.both(sorted_ccw([p0, p0 + run, p0 + run - Z * 0.4, p0 - Z * 0.4], Y * s), run, "bargeboard")
        if b.detail == 0:
            finial(b, xm, yg + s * 0.02, zr + 0.05)
    if b.detail == 0:
        b.box((xm - 0.1, ya, zr - 0.04), (xm + 0.1, yb, zr + 0.06), "terracotta", skip=("-z",))
        b.bar((xm, ya, zr + 0.06), (xm, yb, zr + 0.06), 0.09, "terracotta", sides=6)
        if gutters[0]:
            gutter(b, (xa, yb, fz + 0.16), (xa, ya, fz + 0.16), -X)
        if gutters[1]:
            gutter(b, (xb, ya, fz + 0.16), (xb, yb, fz + 0.16), X)
    return zr


def chimney(b, x, y, z0, z1, roof_z, w=1.1, d=0.6):
    b.box((x - w / 2, y - d / 2, z0), (x + w / 2, y + d / 2, z1), "brick", skip=("-z",))
    if b.detail == 2:
        return
    b.box((x - w / 2 - 0.05, y - d / 2 - 0.05, z1 - 0.62), (x + w / 2 + 0.05, y + d / 2 + 0.05, z1 - 0.47),
          "brick", skip=("-z",))                                                      # oversailing course
    b.box((x - w / 2 - 0.08, y - d / 2 - 0.08, z1 - 0.35), (x + w / 2 + 0.08, y + d / 2 + 0.08, z1 - 0.2),
          "stone")                                                                    # stone cap
    if b.detail == 0:
        b.box((x - w / 2 - 0.02, y - d / 2 - 0.02, roof_z - 0.08), (x + w / 2 + 0.02, y + d / 2 + 0.02, roof_z + 0.16),
              "lead", skip=("-z", "+z"))                                              # flashing apron
        for k in (-1, 1):
            px = x + k * w / 4
            b.prism((px, y), 0.15, z1 - 0.2, z1 - 0.05, "terracotta", sides=8)
            b.prism((px, y), 0.13, z1 - 0.05, z1 + 0.5, "terracotta", sides=8, r1=0.1)
            b.prism((px, y), 0.125, z1 + 0.5, z1 + 0.58, "terracotta", sides=8)


# ---- small furniture ----------------------------------------------------------------------
def lantern(b, x, y, z):
    """Victorian four-sided lantern with glazed (emissive) panes, bottom at z."""
    if b.detail == 2:
        return
    w0, w1, h = 0.11, 0.16, 0.42
    if b.detail == 1:
        b.box((x - w1, y - w1, z), (x + w1, y + w1, z + h), "lampglass", skip=("-z",))
        return
    lo = [(x - w0, y - w0), (x + w0, y - w0), (x + w0, y + w0), (x - w0, y + w0)]
    hi = [(x - w1, y - w1), (x + w1, y - w1), (x + w1, y + w1), (x - w1, y + w1)]
    for k in range(4):
        a, c = lo[k], lo[(k + 1) % 4]
        d, e = hi[(k + 1) % 4], hi[k]
        b.uvquad([(a[0], a[1], z), (c[0], c[1], z), (d[0], d[1], z + h), (e[0], e[1], z + h)],
                 [(0, 0), (1, 0), (1, 1), (0, 1)], "lampglass")
    b.tiled(list(reversed([(p[0], p[1], z) for p in lo])), X, "iron", stretch=True)
    b.box((x - w1 - 0.02, y - w1 - 0.02, z + h), (x + w1 + 0.02, y + w1 + 0.02, z + h + 0.04), "iron")
    b.prism((x, y), w1 * 1.3, z + h + 0.04, z + h + 0.22, "iron", sides=4, r1=0.02)
    b.prism((x, y), 0.025, z + h + 0.22, z + h + 0.32, "iron", sides=4, r1=0.005)


def lamp_post(b, x, y):
    if b.detail == 2:
        return
    z = PH
    if b.detail == 1:
        b.box((x - 0.06, y - 0.06, z), (x + 0.06, y + 0.06, z + 2.95), "paint", skip=("-z",))
        lantern(b, x, y, z + 2.95)
        return
    b.prism((x, y), 0.16, z, z + 0.08, "paint", sides=8)
    b.prism((x, y), 0.14, z + 0.08, z + 0.55, "paint", sides=8, r1=0.09, cap=False)
    b.prism((x, y), 0.065, z + 0.55, z + 2.85, "paint", sides=8, r1=0.05, cap=False)
    b.prism((x, y), 0.07, z + 2.85, z + 2.95, "paint", sides=8)
    b.box((x - 0.3, y - 0.02, z + 2.55), (x + 0.3, y + 0.02, z + 2.6), "paint")      # ladder bar
    lantern(b, x, y, z + 2.95)


def pendant_lamp(b, x, y, z_ceiling, drop=0.9):
    if b.detail == 2:
        return
    zl = z_ceiling - drop
    if b.detail == 0:
        b.bar((x, y, z_ceiling), (x, y, zl + 0.75), 0.015, "iron", sides=4)
    lantern(b, x, y, zl)


def bench(b, x, y, facing, length=1.9):
    """Cast-iron ended platform bench; facing = +1 (faces +y) or -1."""
    if b.detail:
        return
    f = facing
    for xe in (x - length / 2 + 0.12, x + length / 2 - 0.12):
        pts = [(xe, y + 0.3 * f, PH), (xe, y - 0.3 * f, PH), (xe, y - 0.3 * f, PH + 0.8), (xe, y + 0.3 * f, PH + 0.8)]
        b.uvquad(pts, [(0, 0), (1, 0), (1, 1), (0, 1)], "bench_end", double=True)
    for k in range(3):
        yy = y + f * (0.22 - k * 0.13)
        b.box((x - length / 2, min(yy, yy - f * 0.11), PH + 0.41), (x + length / 2, max(yy, yy - f * 0.11), PH + 0.45),
              "timber")
    for k, zz in enumerate((PH + 0.55, PH + 0.72)):
        yy = y - f * (0.2 + 0.035 * k)
        b.box((x - length / 2, yy - 0.02, zz), (x + length / 2, yy + 0.02, zz + 0.12), "timber")


def planter(b, x0, x1, y0, y1, z):
    if b.detail:
        return
    h = 0.42
    b.box((x0, y0, z), (x1, y1, z + h), "timber", skip=("-z", "+z"))
    b.box((x0 - 0.03, y0 - 0.03, z + h), (x1 + 0.03, y1 + 0.03, z + h + 0.04), "timber", skip=("-z",))
    b.tiled([(x0, y0, z + h - 0.04), (x1, y0, z + h - 0.04), (x1, y1, z + h - 0.04), (x0, y1, z + h - 0.04)],
            X, "soil")
    for yy in (y0 + (y1 - y0) * 0.33, y0 + (y1 - y0) * 0.67):
        b.uvquad([(x0 + 0.02, yy, z + h - 0.04), (x1 - 0.02, yy, z + h - 0.04), (x1 - 0.02, yy, z + h + 0.38),
                  (x0 + 0.02, yy, z + h + 0.38)], [(0, 0), (1, 0), (1, 1), (0, 1)], "flowers", double=True)


def churn(b, x, y):
    if b.detail:
        return
    z = PH
    b.prism((x, y), 0.17, z, z + 0.5, "galv", sides=10, cap=False)
    b.prism((x, y), 0.17, z + 0.5, z + 0.62, "galv", sides=10, r1=0.09, cap=False)
    b.prism((x, y), 0.09, z + 0.62, z + 0.72, "galv", sides=10, cap=False)
    b.prism((x, y), 0.115, z + 0.72, z + 0.77, "galv", sides=10, r1=0.1)


def barrow(b, x, y):
    """Four-wheel platform luggage barrow (timber deck, iron wheels)."""
    if b.detail:
        return
    z = PH
    b.box((x - 0.8, y - 0.38, z + 0.42), (x + 0.8, y + 0.38, z + 0.48), "timber")
    for s in (-1, 1):
        b.box((x - 0.8, y + s * 0.38 - (0.03 if s > 0 else 0), z + 0.48),
              (x + 0.8, y + s * 0.38 + (0 if s > 0 else 0.03), z + 0.58), "timber")
        for xw in (x - 0.55, x + 0.55):
            yw = y + s * 0.3
            c = Vector((xw, yw, z + 0.2))
            b.bar(c - Y * 0.03, c + Y * 0.03, 0.2, "iron", sides=10)
    b.box((x + 0.8, y - 0.36, z + 0.48), (x + 0.84, y + 0.36, z + 1.05), "timber")          # end board
    b.bar((x - 0.8, y - 0.25, z + 0.5), (x - 1.25, y - 0.25, z + 0.62), 0.025, "iron", sides=4)  # handles
    b.bar((x - 0.8, y + 0.25, z + 0.5), (x - 1.25, y + 0.25, z + 0.62), 0.025, "iron", sides=4)


def fire_buckets(b, wall, h0, z):
    """Timber rack with four red fire buckets on hooks, against `wall` starting at world h0."""
    if b.detail:
        return
    s0 = wall.s_of(h0)
    wall.box(b, s0, s0 + 1.7, z, z + 0.12, 0, 0.05, "timber")
    for k in range(4):
        s = s0 + 0.25 + k * 0.4
        c = wall.P(s, 0, 0.2)
        b.prism((c.x, c.y), 0.12, z - 0.36, z - 0.05, "fire", sides=8, r1=0.15, cap=False)
        b.tiled([(c.x + 0.11 * math.cos(a), c.y + 0.11 * math.sin(a), z - 0.35)
                 for a in [2 * math.pi * i / 8 for i in range(8)]][::-1], X, "iron", stretch=True)


def enamel_sign(b, wall, h_centre, z, text, width=1.44):
    """Enamel sign fixed flat to a wall (centred on world horizontal h_centre, bottom at z)."""
    if b.detail == 2:
        return
    s = wall.s_of(h_centre)
    b.card(wall.P(s - width / 2, z, 0.02), wall.u * width, Z * width / 8, ENAMEL[text], double=False)


def hanging_sign(b, x, y, z_top, text, width=1.6):
    """Double-sided enamel sign hanging on two rods (plane facing +/-y)."""
    if b.detail == 2:
        return
    h = width / 8
    b.card((x - width / 2, y + 0.01, z_top - 0.25 - h), X * width, Z * h, ENAMEL[text], double=False)
    b.card((x + width / 2, y - 0.01, z_top - 0.25 - h), X * -width, Z * h, ENAMEL[text], double=False)
    if b.detail == 0:
        for xr in (x - width / 2 + 0.15, x + width / 2 - 0.15):
            b.bar((xr, y, z_top), (xr, y, z_top - 0.25), 0.01, "iron", sides=4)


def clock(b, x, y, z_ceiling):
    """Double-faced platform clock hanging from the canopy beam."""
    if b.detail == 2:
        return
    zc, r = z_ceiling - 0.85, 0.36
    b.bar((x, y - 0.09, zc), (x, y + 0.09, zc), r + 0.03, "iron", sides=16 if b.detail == 0 else 8)
    b.disc((x, y - 0.091, zc), -Y, Z, r, "clock", sides=16 if b.detail == 0 else 8)
    b.disc((x, y + 0.091, zc), Y, Z, r, "clock", sides=16 if b.detail == 0 else 8)
    if b.detail == 0:
        b.bar((x, y, z_ceiling), (x, y, zc + r + 0.03), 0.03, "iron", sides=4)
        b.prism((x, y), 0.05, zc + r + 0.02, zc + r + 0.12, "iron", sides=6, r1=0.02)


def poster_board(b, wall, h0, z, w=2.0, h=1.3):
    if b.detail == 2:
        return
    s0 = wall.s_of(h0)
    s0, s1 = sorted((s0, s0 + w)) if wall.u.x + wall.u.y > 0 else sorted((s0 - w, s0))
    b.card(wall.P(s0, z, 0.04), wall.u * (s1 - s0), Z * h, "posters", double=False)
    if b.detail == 0:
        for t0, t1 in ((z - 0.05, z), (z + h, z + h + 0.05)):
            wall.box(b, s0 - 0.05, s1 + 0.05, t0, t1, 0, 0.06, "timber")
        for a in (s0 - 0.05, s1):
            wall.box(b, a, a + 0.05, z, z + h, 0, 0.06, "timber")


def paling_fence(b, x0, x1, y, h=1.2):
    """Double-sided alpha paling fence along x at y, with a post every 4 m."""
    if b.detail == 2:
        return
    b.both([(x0, y, PH), (x1, y, PH), (x1, y, PH + h), (x0, y, PH + h)], X, "paling")
    if b.detail == 0:
        x = x0
        while x <= x1 + 1e-6:
            b.box((x - 0.05, y - 0.12, PH), (x + 0.05, y - 0.02, PH + h + 0.05), "white", skip=("-z",))
            x += 4.0


def warning_sign(b, x, y, facing_x):
    """Cast-iron 'PASSENGERS MUST NOT CROSS THE LINE' sign on a post at a platform end."""
    if b.detail == 2:
        return
    z = PH + 1.25
    b.box((x - 0.04, y - 0.04, PH), (x + 0.04, y + 0.04, z + 0.65), "iron", skip=("-z",))
    s = facing_x
    b.card((x + s * 0.05, y + s * 0.45, z), Y * (-s * 0.9), Z * 0.6, "warning", double=False)
    b.card((x - s * 0.05, y - s * 0.45, z), Y * (s * 0.9), Z * 0.6, "warning", double=False)


# ---- components ---------------------------------------------------------------------------
def platform(b, y0, y1, track_side, covered=()):
    """Platform y0..y1, track_side = +1 if the track is at y1, -1 if at y0.

    covered: x-ranges under a canopy/shelter, surfaced with the snow-free tarmac variant.
    """
    if track_side > 0:
        cy0, cy1, ty0, ty1 = y1 - COPING, y1 + LIP, y0, y1 - COPING
    else:
        cy0, cy1, ty0, ty1 = y0 - LIP, y0 + COPING, y0 + COPING, y1
    # top surface, split where it's covered
    cuts = [-PX]
    for a, c in sorted(covered):
        cuts += [a, c]
    cuts.append(PX)
    for k, (xa, xb) in enumerate(zip(cuts, cuts[1:])):
        if xb - xa > 1e-6:
            mat = "tarmac_cov" if k % 2 == 1 else "tarmac"
            b.tiled([(xa, ty0, PH), (xb, ty0, PH), (xb, ty1, PH), (xa, ty1, PH)], X, mat)
    b.tiled([(-PX, cy0, PH), (PX, cy0, PH), (PX, cy1, PH), (-PX, cy1, PH)], X, "coping", flip_v=track_side < 0)
    # coping lip (front face + underside) and the platform wall below it
    yt = y1 if track_side > 0 else y0
    yl = yt + track_side * LIP
    zl = PH - 0.12
    sgn = track_side
    if b.detail < 2:
        b.rect((PX if sgn > 0 else -PX, yl, zl), X * (-2 * PX * sgn), Z * 0.12, "concrete")
        und = [(-PX, yt, zl), (PX, yt, zl), (PX, yl, zl), (-PX, yl, zl)]
        b.tiled(sorted_ccw(und, -Z), X, "concrete")
    b.rect((PX if sgn > 0 else -PX, yt, 0), X * (-2 * PX * sgn), Z * (zl if b.detail < 2 else PH), "engbrick")
    yb = y0 if track_side > 0 else y1
    if sgn > 0:
        b.rect((-PX, yb, 0), X * 2 * PX, Z * PH, "engbrick")
    else:
        b.rect((PX, yb, 0), X * (-2 * PX), Z * PH, "engbrick")
    for e in (-1, 1):
        xe, xr = e * PX, e * (PX + RAMP)
        b.tiled(sorted_ccw([(xe, y0, PH), (xr, y0, 0), (xr, y1, 0), (xe, y1, PH)], Z), X, "tarmac")
        for yy, s in ((y0, -1), (y1, 1)):
            b.tiled(sorted_ccw([(xe, yy, 0), (xr, yy, 0), (xe, yy, PH)], Y * s), X, "engbrick")
        if b.detail < 2:  # coping lip end
            b.tiled(sorted_ccw([(xe, yt, zl), (xe, yl, zl), (xe, yl, PH), (xe, yt, PH)], X * e), Y, "concrete")


def building(b, win):
    hx, hy, he = HALL["x"], HALL["y"], HALL["eaves"]
    ox, oy, oe = HOUSE["x"], HOUSE["y"], HOUSE["eaves"]
    # stone plinth (ground to floor level) around both blocks
    b.box((hx[0], hy[0] - 0.05, 0), (hx[1] + 0.05, hy[1], FLOOR), "stone", skip=("-z", "-x", "+y", "+z"))
    b.box((ox[0] - 0.05, oy[0] - 0.05, 0), (ox[1], oy[1], FLOOR), "stone", skip=("-z", "+y", "+z"))
    b.tiled([(hx[0], hy[1], PH), (hx[1] + 0.05, hy[1], PH), (hx[1] + 0.05, hy[1], FLOOR), (hx[0], hy[1], FLOOR)],
            X, "stone")
    b.tiled([(ox[0] - 0.05, oy[1], FLOOR), (ox[0] - 0.05, oy[1], PH), (ox[1], oy[1], PH), (ox[1], oy[1], FLOOR)][::-1],
            X, "stone")
    # weathered (chamfered) plinth tops
    cz = FLOOR
    if b.detail < 2:  # only where the plinth projects beyond the wall
        for p0, p1, o in (((ox[1], hy[0] - 0.05, cz), (hx[1] + 0.05, hy[0] - 0.05, cz), -Y),
                          ((hx[1] + 0.05, hy[0] - 0.05, cz), (hx[1] + 0.05, hy[1], cz), X),
                          ((ox[0] - 0.05, oy[0] - 0.05, cz), (ox[1], oy[0] - 0.05, cz), -Y),
                          ((ox[0] - 0.05, oy[1], cz), (ox[0] - 0.05, oy[0] - 0.05, cz), -X)):
            chamfer(b, p0, p1, o)
    win_t = (FLOOR + 0.9, FLOOR + 3.0)
    # booking hall: road side (-y)
    front = Wall((0, -1, 0), -hy[0])
    facade(b, win, front, hx, (FLOOR, he), [
        dict(h=(-4.6, -3.4), t=win_t, kind="window", room=0),
        dict(h=(-1.6, -0.4), t=win_t, kind="window", room=0),
        dict(h=(2.2, 3.8), t=(FLOOR, FLOOR + 2.5), kind="door", room=0),
        dict(h=(5.6, 6.8), t=win_t, kind="window", room=0),
        dict(h=(8.6, 9.8), t=win_t, kind="window", room=0),
    ])
    # booking hall: platform side (+y), under the canopy
    back = Wall((0, 1, 0), hy[1])
    facade(b, win, back, hx, (FLOOR, he), [
        dict(h=(-3.2, -2.0), t=(FLOOR, FLOOR + 2.3), kind="door"),
        dict(h=(0.0, 1.2), t=win_t, kind="window", room=0),
        dict(h=(3.9, 5.5), t=(FLOOR, FLOOR + 2.5), kind="door", room=0),
        dict(h=(7.2, 8.4), t=win_t, kind="window", room=1),
        dict(h=(9.8, 11.0), t=win_t, kind="window", room=1),
    ])
    # booking hall: gable end (+x)
    end = Wall((1, 0, 0), hx[1])
    facade(b, win, end, hy, (FLOOR, he), [dict(h=(-11.9, -10.6), t=win_t, kind="window", room=1)])
    quoins(b, (hx[1], hy[0]), -X, Y, FLOOR, he)
    quoins(b, (hx[1], hy[1]), -X, -Y, FLOOR, he)
    if b.detail < 2:  # stone eaves cornice
        band(b, front, hx, he - 0.22, he, 0.06)
        band(b, back, hx, he - 0.22, he, 0.06)
    zr = gable_roof(b, hx, hy, he, HALL["pitch"], "x", skip_gable=("-x",))
    chimney(b, 7.5, (hy[0] + hy[1]) / 2, zr - 0.6, zr + 1.3, zr)

    # station master's house
    up_t = (FLOOR + 4.1, FLOOR + 5.8)
    hf = Wall((0, -1, 0), -oy[0])
    facade(b, win, hf, ox, (FLOOR, oe), [
        dict(h=(-12.8, -11.6), t=win_t, kind="window", room=6, keystone=True),
        dict(h=(-9.4, -8.4), t=(FLOOR, FLOOR + 2.3), kind="door", keystone=True),
        dict(h=(-12.8, -11.6), t=up_t, kind="window", room=7, keystone=True),
        dict(h=(-9.5, -8.3), t=up_t, kind="window", room=8, keystone=True),
    ])
    hs = Wall((-1, 0, 0), -ox[0])
    facade(b, win, hs, oy, (FLOOR, oe), [
        dict(h=(-13.0, -11.8), t=win_t, kind="window", room=12, keystone=True),
        dict(h=(-11.0, -9.8), t=up_t, kind="window", room=13, keystone=True),
    ])
    hb = Wall((0, 1, 0), oy[1])
    facade(b, win, hb, ox, (FLOOR, oe), [
        dict(h=(-12.6, -11.4), t=win_t, kind="window", room=17, keystone=True),
        dict(h=(-12.6, -11.4), t=up_t, kind="window", room=18, keystone=True),
        dict(h=(-9.0, -7.8), t=up_t, kind="window", room=19, keystone=True),
    ])
    he_ = Wall((1, 0, 0), ox[1])   # side facing the hall roof: plain wall above the hall roof line
    facade(b, win, he_, (oy[0], hy[0]), (FLOOR, oe), [])
    facade(b, win, he_, (hy[0], oy[1]), (he - 0.6, oe), [])
    quoins(b, (ox[0], oy[0]), X, Y, FLOOR, oe)
    quoins(b, (ox[1], oy[0]), -X, Y, FLOOR, oe)
    quoins(b, (ox[0], oy[1]), X, -Y, FLOOR, oe)
    if b.detail < 2:  # first-floor string course on the house
        sz = FLOOR + 3.55
        band(b, hf, ox, sz, sz + 0.18, 0.05)
        band(b, hs, oy, sz, sz + 0.18, 0.05)
        band(b, hb, ox, sz, sz + 0.18, 0.05)
        band(b, he_, (oy[0], hy[0]), sz, sz + 0.18, 0.05)
    zr2 = gable_roof(b, ox, oy, oe, HOUSE["pitch"], "y")
    chimney(b, (ox[0] + ox[1]) / 2, oy[0] + 2.2, zr2 - 1.5, zr2 + 1.0, zr2)
    if b.detail == 0:
        # lead flashing where the hall roof meets the house wall
        tan = math.tan(math.radians(HALL["pitch"]))
        ym = (hy[0] + hy[1]) / 2
        zr_h = he + (hy[1] - hy[0]) / 2 * tan
        for (ya, za), (yb, zb) in (((hy[0] - 0.35, he - 0.35 * tan), (ym, zr_h)),
                                   ((ym, zr_h), (hy[1] + 0.35, he - 0.35 * tan))):
            p0 = Vector((ox[1] + 0.015, ya, za - 0.02))
            run = Vector((0, yb - ya, zb - za))
            b.tiled(sorted_ccw([p0, p0 + run, p0 + run + Z * 0.18, p0 + Z * 0.18], X), run, "lead", stretch=True)
        # downpipes
        tan2 = math.tan(math.radians(HOUSE["pitch"]))
        hz = he - 0.35 * tan - 0.1
        oz = oe - 0.35 * tan2 - 0.1
        downpipe(b, hx[1] - 0.25, hy[0], hz, -Y)
        downpipe(b, hx[0] + 0.3, hy[0], hz, -Y)
        downpipe(b, hx[1] - 0.25, hy[1], hz, Y, z_ground=PH)
        downpipe(b, ox[0], oy[0] + 0.3, oz, -X)
        downpipe(b, ox[0], oy[1] - 0.3, oz, -X, z_ground=PH)
        downpipe(b, ox[1], oy[0] + 0.3, oz, X)

    # entrance steps (road side, ground -> floor) with handrails
    if b.detail == 0:
        n = 6
        for k in range(n):
            z = FLOOR * (k + 1) / n
            yk = hy[0] - 0.05 - (n - k) * 0.3
            b.box((1.8, yk, 0 if k == 0 else FLOOR * k / n), (4.2, hy[0] - 0.05, z), "stone", skip=("-z", "+y"))
        y_bot = hy[0] - 0.05 - n * 0.3
        for xr in (1.75, 4.25):
            b.bar((xr, y_bot + 0.1, 0), (xr, y_bot + 0.1, 0.95), 0.025, "iron", sides=6)
            b.bar((xr, hy[0] - 0.15, FLOOR), (xr, hy[0] - 0.15, FLOOR + 0.9), 0.025, "iron", sides=6)
            b.bar((xr, y_bot + 0.1, 0.95), (xr, hy[0] - 0.15, FLOOR + 0.9), 0.025, "iron", sides=6)
        planter(b, 0.5, 1.6, hy[0] - 0.6, hy[0] - 0.15, 0.0)
        planter(b, 4.4, 5.5, hy[0] - 0.6, hy[0] - 0.15, 0.0)
    elif b.detail == 1:
        b.tiled(sorted_ccw([(1.8, hy[0] - 1.85, 0), (4.2, hy[0] - 1.85, 0), (4.2, hy[0], FLOOR),
                            (1.8, hy[0], FLOOR)], Vector((0, -1, 1))), X, "stone")
    if b.detail == 0:  # stone thresholds at the platform-side doors (platform 0.85 -> floor 1.0)
        for a, c in ((-3.2, -2.0), (3.9, 5.5)):
            b.box((a - 0.08, hy[1], PH), (c + 0.08, hy[1] + 0.3, FLOOR), "stone", skip=("-z", "-y"))

    # signage and furniture on the building
    if b.detail < 2:
        b.card((0.72, hy[0] - 0.03, FLOOR + 2.86), X * 4.56, Z * 0.38, "frieze", double=False)  # road frieze
        enamel_sign(b, back, -2.6, FLOOR + 2.68, "WAITING ROOM")
        enamel_sign(b, back, 4.7, FLOOR + 2.88, "BOOKING OFFICE")
        enamel_sign(b, hf, -8.9, FLOOR + 2.68, "STATION MASTER", width=1.2)
        enamel_sign(b, end, -9.2, FLOOR + 1.9, "GENTLEMEN", width=1.2)
        enamel_sign(b, hb, -8.7, FLOOR + 2.3, "LADIES", width=0.96)
        poster_board(b, back, 1.6, FLOOR + 0.75)
    fire_buckets(b, hb, -9.4, FLOOR + 1.0)
    if b.detail == 0:
        for xc in (-12.6, -12.1, -11.65):
            churn(b, xc, -7.25)
        bench(b, 7.8, -7.55, +1)
        bench(b, 10.4, -7.55, +1)
        barrow(b, 14.2, -6.3)


def canopy(b):
    x0, x1 = CANOPY["x"]
    yw, yf = HALL["y"][1], CANOPY["y_front"]
    zw, zf, vh = CANOPY["z_wall"], CANOPY["z_front"], CANOPY["valance"]
    t = 0.15
    top = [(x0, yw, zw), (x1, yw, zw), (x1, yf, zf), (x0, yf, zf)]          # faces up
    b.tiled(top, X, "slate")
    under = [(x0, yf, zf - t), (x1, yf, zf - t), (x1, yw, zw - t), (x0, yw, zw - t)]  # faces down
    b.tiled(under, X, "boards")
    b.rect((x0, yf, zf - t), X * (x1 - x0), Z * t, "white")
    b.tiled(sorted_ccw([(x1, yf, zf - t), (x1, yw, zw - t), (x1, yw, zw), (x1, yf, zf)], X), Y, "white")
    vt = zf - t
    b.rect((x0, yf - 0.01, vt - vh), X * (x1 - x0), Z * vh, "valance", stretch=b.detail == 2)
    b.rect((x1, yf + 0.01, vt - vh), X * (x0 - x1), Z * vh, "valance", stretch=b.detail == 2)
    end_out = [(x1 + 0.01, yf, vt - vh), (x1 + 0.01, yw, zw - t - vh), (x1 + 0.01, yw, zw - t), (x1 + 0.01, yf, vt)]
    b.tiled(sorted_ccw(end_out, X), -Y, "valance")
    end_in = [(p[0] - 0.02, p[1], p[2]) for p in end_out]
    b.tiled(sorted_ccw(end_in, -X), Y, "valance")
    if b.detail == 2:
        return
    yb = yf - 0.6
    zb = zw + (zf - zw) * (yb - yw) / (yf - yw) - t
    b.box((x0, yb - 0.12, zb - 0.3), (x1 - 0.3, yb + 0.12, zb), "paint", skip=("+z",))
    if b.detail == 0:
        b.box((x0, yw, zw - 0.02), (x1, yw + 0.025, zw + 0.2), "lead", skip=("-y", "-z"))   # wall flashing
    for xc in range(int(x0) + 2, int(x1), 4):
        if b.detail == 0:
            b.prism((xc, yb), 0.17, PH, PH + 0.06, "paint", sides=8)                       # base
            b.prism((xc, yb), 0.14, PH + 0.06, PH + 0.42, "paint", sides=8, r1=0.11, cap=False)
            b.prism((xc, yb), 0.09, PH + 0.42, zb - 0.55, "paint", sides=8, cap=False)       # shaft
            b.prism((xc, yb), 0.1, zb - 0.55, zb - 0.5, "paint", sides=8)                    # necking
            b.prism((xc, yb), 0.1, zb - 0.5, zb - 0.3, "paint", sides=8, r1=0.17)            # capital
            # cantilever bracket back to the wall
            b.box((xc - 0.06, yw, zb - 0.28), (xc + 0.06, yb - 0.12, zb), "paint", skip=("+z", "-y"))
        else:
            b.prism((xc, yb), 0.09, PH, zb - 0.3, "paint", sides=4)
        for s in (-1, 1):  # pierced spandrels, both faces
            for yy, nrm in ((yb - 0.125, -Y), (yb + 0.125, Y)):
                pts = [(xc, yy, zb - 1.3), (xc + s * 1.1, yy, zb - 0.3), (xc, yy, zb - 0.3)]
                uvs = [(0, 0), (1, 1), (0, 1)]
                if (Vector(pts[1]) - Vector(pts[0])).cross(Vector(pts[2]) - Vector(pts[0])).dot(nrm) < 0:
                    pts, uvs = pts[::-1], uvs[::-1]
                (u0, v0, u1, v1), _ = MATS["spandrel"]
                b.poly([Vector(p) for p in pts], [(u0 + a * (u1 - u0), v0 + c * (v1 - v0)) for a, c in uvs])
    # lamps, clock and signs under the canopy
    zc = zw + (zf - zw) * (yb - 1.2 - yw) / (yf - yw) - t
    for xl in (2.0, 10.0):
        pendant_lamp(b, xl, yb - 1.2, zc)
    pendant_lamp(b, -2.0, yb - 1.2, zc)
    clock(b, 4.7, yb, zb - 0.3)
    hanging_sign(b, -1.0, yb, zb - 0.3, "WAY OUT")
    if DOUBLE:
        hanging_sign(b, 13.0, yb, zb - 0.3, "TO PLATFORM 2")


def shelter(b):
    x0, x1 = SHELTER["x"]
    y0, y1 = SHELTER["y"]
    zf, zb = SHELTER["z_front"], SHELTER["z_back"]
    tw = 0.1
    b.rect((x1, y1, PH), X * (x0 - x1), Z * (zb - PH), "boards")
    b.rect((x0, y1 - tw, PH), X * (x1 - x0), Z * (zb - PH), "boards")
    for xs, s in ((x0, -1), (x1, 1)):
        side = [(xs, y0, PH), (xs, y1, PH), (xs, y1, zb), (xs, y0, zf)]
        b.tiled(sorted_ccw(side, X * s), Y, "boards")
        inner = [(xs - s * tw, y0, PH), (xs - s * tw, y1, PH), (xs - s * tw, y1, zb), (xs - s * tw, y0, zf)]
        b.tiled(sorted_ccw(inner, -X * s), Y, "boards")
        b.tiled(sorted_ccw([(xs, y0, PH), (xs - s * tw, y0, PH), (xs - s * tw, y0, zf), (xs, y0, zf)], -Y), X,
                "white", stretch=True)
    ov = 0.7
    yf = y0 - ov
    zff = zf + (zf - zb) * ov / (y1 - y0)
    b.tiled([(x0 - 0.3, yf, zff), (x1 + 0.3, yf, zff), (x1 + 0.3, y1 + 0.15, zb - 0.03),
             (x0 - 0.3, y1 + 0.15, zb - 0.03)], X, "slate")
    b.tiled([(x0 - 0.3, y1 + 0.15, zb - 0.15), (x1 + 0.3, y1 + 0.15, zb - 0.15), (x1 + 0.3, yf, zff - 0.12),
             (x0 - 0.3, yf, zff - 0.12)], X, "boards")
    b.rect((x0 - 0.3, yf - 0.01, zff - 0.12 - 0.45), X * (x1 - x0 + 0.6), Z * 0.45, "valance", stretch=b.detail == 2)
    b.rect((x1 + 0.3, yf + 0.01, zff - 0.12 - 0.45), X * -(x1 - x0 + 0.6), Z * 0.45, "valance", stretch=b.detail == 2)
    if b.detail == 2:
        return
    b.rect((x0 - 0.3, yf, zff - 0.12), X * (x1 - x0 + 0.6), Z * 0.12, "white")      # fascia
    b.prism(((x0 + x1) / 2, y0), 0.08, PH, zf, "paint", sides=8 if b.detail == 0 else 4)
    if b.detail == 0:
        # skirting, corner posts, benches, poster, lamp
        b.box((x0 - 0.02, y1 - 0.02, PH), (x1 + 0.02, y1 + 0.02, PH + 0.18), "timber", skip=("-z", "-y"))
        for xs in (x0, x1):
            b.box((xs - 0.06, y0 - 0.06, PH), (xs + 0.06, y0 + 0.06, zf), "white", skip=("-z",))
        bench(b, (x0 + x1) / 2 - 2.2, y1 - 0.45, -1, length=3.6)
        bench(b, (x0 + x1) / 2 + 2.2, y1 - 0.45, -1, length=3.6)
    poster_board(b, Wall((0, -1, 0), -(y1 - tw)), 10.0, PH + 1.15, w=1.6, h=1.04)
    pendant_lamp(b, (x0 + x1) / 2, y0 + 0.6, zf - 0.15, drop=0.6)


def stair(b, x_top, y0, y1, z_bottom, z_top, flights=2, landing=1.5):
    """Straight stair running from x_top (top) towards -x, with an intermediate landing."""
    n = 20
    rise = (z_top - z_bottom) / (flights * n)
    go = 0.28
    x, z = x_top, z_top
    (tu0, tv0, tu1, tv1), _ = MATS["tread"]
    for f in range(flights):
        xs, zs = x, z
        if b.detail == 0:
            for k in range(n):
                # riser faces -x (down the stair); tread with its nosing at the lower (-x) edge
                b.tiled(sorted_ccw([(x, y0, z - rise), (x, y1, z - rise), (x, y1, z), (x, y0, z)], -X), Y, "concrete")
                zt = z - rise
                b.poly([Vector((x - go, y1, zt)), Vector((x - go, y0, zt)), Vector((x, y0, zt)), Vector((x, y1, zt))],
                       [(tu1, tv0), (tu0, tv0), (tu0, tv1), (tu1, tv1)])
                x -= go
                z -= rise
        else:
            xe, ze = x - n * go, z - n * rise
            b.tiled(sorted_ccw([(x, y0, z), (x, y1, z), (xe, y1, ze), (xe, y0, ze)], Vector((-rise, 0, go))),
                    Y, "concrete")
            x, z = xe, ze
        for yy, s in ((y0, -1), (y1, 1)):
            pts = [(xs, yy, zs), (x, yy, z), (x, yy, z + 1.1), (xs, yy, zs + 1.1)]
            b.both(sorted_ccw(pts, Y * s), X, "lattice", stretch=b.detail > 0)
            # stringer: outer face, inner face and top edge
            und = [(xs, yy, zs - 0.35), (x, yy, z - 0.35), (x, yy, z), (xs, yy, zs)]
            b.tiled(sorted_ccw(und, Y * s), X, "paint", stretch=True)
            if b.detail == 0:
                yi = yy - s * 0.06
                b.tiled(sorted_ccw([(xs, yi, zs - 0.35), (x, yi, z - 0.35), (x, yi, z - 0.05), (xs, yi, zs - 0.05)],
                                   -Y * s), X, "paint", stretch=True)
                b.bar((xs, yy, zs + 1.12), (x, yy, z + 1.12), 0.035, "paint", sides=4)          # handrail
        b.tiled(sorted_ccw([(xs, y0, zs - 0.35), (xs, y1, zs - 0.35), (x, y1, z - 0.35), (x, y0, z - 0.35)],
                           Vector((rise, 0, -go))), Y, "paint", stretch=True)
        if f < flights - 1:
            b.box((x - landing, y0, z - 0.3), (x, y1, z), {"+z": "concrete", "-z": "paint", "-y": "paint",
                                                           "+y": "paint", "-x": "paint"})
            for yy, s in ((y0, -1), (y1, 1)):          # landing parapets
                pts = [(x - landing, yy, z), (x, yy, z), (x, yy, z + 1.1), (x - landing, yy, z + 1.1)]
                b.both(sorted_ccw(pts, Y * s), X, "lattice", stretch=b.detail > 0)
            for yy in (y0 + 0.12, y1 - 0.12):
                b.box((x - landing + 0.05, yy - 0.1, z_bottom), (x - landing + 0.25, yy + 0.1, z - 0.3), "paint",
                      skip=("-z", "+z"))
            x -= landing


def footbridge(b):
    x0, x1 = BRIDGE_X, BRIDGE_X + 2.2
    ya, yb = P1[0] + 0.4, P2[1] - 0.2
    zt, zu = DECK_Z, DECK_Z - 0.25
    b.box((x0, ya, zu), (x1, yb, zt), {"+z": "timber", "-z": "paint", "-y": "paint", "+y": "paint",
                                       "-x": "paint", "+x": "paint"})
    gh = 1.6
    for xx, s in ((x0, -1), (x1, 1)):
        pts = [(xx, yb, zt), (xx, ya, zt), (xx, ya, zt + gh), (xx, yb, zt + gh)]
        b.both(sorted_ccw(pts, X * s), Y, "lattice", stretch=b.detail == 2)
        if b.detail < 2:
            b.box((xx - 0.07, ya, zt + gh), (xx + 0.07, yb, zt + gh + 0.12), "paint")                # top chord
            b.box((xx - 0.07, ya, zu - 0.1), (xx + 0.07, yb, zt + 0.05), "paint", skip=("+z",))      # bottom chord
        if b.detail == 0:
            y = ya
            while y <= yb + 1e-6:                                                                     # stiffeners
                b.box((xx - 0.09, y - 0.05, zt), (xx + 0.09, y + 0.05, zt + gh), "paint", skip=("-z", "+z"))
                y += 1.6
    if b.detail < 2:
        for yc in (TRACK_Y - 6.2, TRACK_Y + 6.2):
            for xc in (x0 + 0.15, x1 - 0.15):
                if b.detail == 0:
                    b.prism((xc, yc), 0.2, PH, PH + 0.4, "paint", sides=8, r1=0.14)
                    b.prism((xc, yc), 0.12, PH + 0.4, zu - 0.45, "paint", sides=8, cap=False)
                    b.prism((xc, yc), 0.12, zu - 0.45, zu - 0.1, "paint", sides=8, r1=0.22)
                else:
                    b.box((xc - 0.12, yc - 0.12, PH), (xc + 0.12, yc + 0.12, zu), "paint", skip=("-z", "+z"))
    stair(b, x0, P1[0] + 0.4, P1[0] + 2.4, PH, zt)
    stair(b, x0, P2[1] - 2.2, P2[1] - 0.2, PH, zt)


def name_board(b, x, y, facing):
    """Running-in board on two posts with ball finials."""
    w, z0, z1 = 4.0, 2.1, 3.0
    for xp in (x - w / 2 + 0.3, x + w / 2 - 0.3):
        b.box((xp - 0.05, y - 0.05, PH), (xp + 0.05, y + 0.05, z1 + 0.15), "iron", skip=("-z",))
        if b.detail == 0:
            b.prism((xp, y), 0.07, z1 + 0.15, z1 + 0.22, "iron", sides=6, r1=0.03)
    for sgn in (1, -1):  # one outward-facing board face on each side, text reading left-to-right
        yy = y + sgn * 0.06
        b.rect((x + sgn * w / 2, yy, z0), X * (-sgn * w), Z * (z1 - z0), "sign", stretch=True)
    b.box((x - w / 2, y - 0.06, z1), (x + w / 2, y + 0.06, z1 + 0.05), "iron")
    b.box((x - w / 2, y - 0.06, z0 - 0.05), (x + w / 2, y + 0.06, z0), "iron")
    for xe in (x - w / 2 - 0.04, x + w / 2):
        b.box((xe, y - 0.06, z0 - 0.05), (xe + 0.04, y + 0.06, z1 + 0.05), "iron")


def platform_furniture(b):
    """Lamps, benches, fences, planters and end signs along the open platforms."""
    if b.detail == 2:
        return
    hx = HALL["x"]
    # P1 (road side)
    for xl in (-72, -56, -40, -24, 24, 56, 72):
        lamp_post(b, xl, -4.8)
    paling_fence(b, -PX, HOUSE["x"][0] - 0.6, P1[0] + 0.05)
    paling_fence(b, hx[1] + 0.6, PX, P1[0] + 0.05)
    for xe, s in ((-PX + 0.6, 1), (PX - 0.6, -1)):
        warning_sign(b, xe, P1[0] + 1.2, s)
    if b.detail == 0:
        for xb in (-30, 20, -64, 64):
            bench(b, xb, P1[0] + 0.7, +1)
        planter(b, -36.0, -34.8, P1[0] + 0.25, P1[0] + 0.7, PH)
        planter(b, -45.2, -44.0, P1[0] + 0.25, P1[0] + 0.7, PH)
    if not DOUBLE:
        return
    # P2 (far side)
    for xl in (-72, -56, -24, -8, 24, 56, 72):
        lamp_post(b, xl, P2[1] - 0.8)
    paling_fence(b, -PX, SHELTER["x"][0] - 0.4, P2[1] - 0.05)
    paling_fence(b, SHELTER["x"][1] + 0.4, PX, P2[1] - 0.05)
    for xe, s in ((-PX + 0.6, 1), (PX - 0.6, -1)):
        warning_sign(b, xe, P2[0] + 2.4, s)
    if b.detail == 0:
        for xb in (-48, 64, -16):
            bench(b, xb, P2[1] - 0.7, -1)
        planter(b, -36.0, -34.8, P2[1] - 0.7, P2[1] - 0.25, PH)
        planter(b, -45.2, -44.0, P2[1] - 0.7, P2[1] - 0.25, PH)


def build_main(detail):
    b = Builder(detail)
    win = Windows()
    c0, c1 = CANOPY["x"]
    platform(b, *P1, track_side=+1, covered=[(c0, c1)])
    building(b, win)
    canopy(b)
    platform_furniture(b)
    if DOUBLE:
        platform(b, *P2, track_side=-1, covered=[SHELTER["x"]])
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


def write_textures(out, name):
    """Write the atlas once per run (cached) and copy it under this asset's names."""
    import shutil
    cache = ROOT / "build" / "atlas"
    stamp = cache / ".stamp"
    src = (HERE / "atlas.py").read_bytes()
    import hashlib
    h = hashlib.sha1(src).hexdigest()
    if not stamp.exists() or stamp.read_text() != h:
        A.save(cache, "ATLAS")
        stamp.write_text(h)
    out.mkdir(parents=True, exist_ok=True)
    for m in ("BaseColor", "ControlMask", "MaskMap", "Normal", "Emissive"):
        shutil.copyfile(cache / f"ATLAS_{m}.png", out / f"{name}_{m}.png")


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
    for f in OUT.glob("*") if OUT.exists() else []:
        f.unlink()
    for o in (main_obj, win_obj, lod1, lod1_win, lod2, lod2_win):
        o.data.transform(Matrix.Translation((0, DY, 0)))   # centre the lot on the pivot
        K.export_fbx(o, OUT, variant)
    write_textures(OUT, NAME)
    maps = ("BaseColor", "ControlMask", "MaskMap", "Normal", "Emissive")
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
