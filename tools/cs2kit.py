"""Shared helpers for building CS2 assets headlessly with Blender's bpy.

Model in Blender's native space: metres, Z up, ground at z=0, pivot at the origin
(bottom-centre). The asset's front (road side) faces -Y, the way Blender's Front view looks.
export_fbx() converts to what the CS2 importer expects; the variant is set by the
calibration test (docs/CALIBRATION.md).
"""
import math
from pathlib import Path

import bpy  # must come first: bmesh is provided by bpy
import bmesh
from mathutils import Vector

# Settled by the in-game calibration test. Until then, "C" is the best guess.
DEFAULT_VARIANT = "C"


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


class MeshBuilder:
    """Accumulates quads/polys with UVs into one bmesh, then becomes an object."""

    def __init__(self):
        self.bm = bmesh.new()
        self.uv = self.bm.loops.layers.uv.new("UVMap")

    def poly(self, pts, uvs):
        verts = [self.bm.verts.new(Vector(p)) for p in pts]
        face = self.bm.faces.new(verts)
        for loop, uv in zip(face.loops, uvs):
            loop[self.uv].uv = uv
        return face

    def quad(self, bl, br, tr, tl, rect):
        """Quad from 4 corners (counter-clockwise seen from outside) mapped to UV rect (u0, v0, u1, v1)."""
        u0, v0, u1, v1 = rect
        return self.poly([bl, br, tr, tl], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)])

    def box(self, lo, hi, rects):
        """Axis-aligned box. rects: dict side -> UV rect for sides in front/back/left/right/top/bottom.

        front = -Y, back = +Y, left = -X, right = +X. Missing sides are skipped.
        """
        x0, y0, z0 = lo
        x1, y1, z1 = hi
        faces = {
            "front": ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)),
            "back": ((x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)),
            "left": ((x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)),
            "right": ((x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)),
            "top": ((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)),
            "bottom": ((x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)),
        }
        for side, corners in faces.items():
            if side in rects:
                self.quad(*corners, rects[side])

    def to_object(self, name, material=True, recalc_normals=False, merge=False):
        # Merging is off by default: it collapses back-to-back faces of double-sided cards
        # (fences, lattice, valances) into one, leaving them invisible from one side in-game.
        if merge:
            bmesh.ops.remove_doubles(self.bm, verts=self.bm.verts, dist=1e-5)
        bmesh.ops.triangulate(self.bm, faces=self.bm.faces, quad_method="BEAUTY", ngon_method="BEAUTY")
        if recalc_normals:  # only safe for closed meshes; faces are built outward-facing anyway
            bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces)
        mesh = bpy.data.meshes.new(name)
        self.bm.to_mesh(mesh)
        self.bm.free()
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(obj)
        if material:
            mesh.materials.append(bpy.data.materials.new(name + "_Mtl"))
        return obj


def cell_rect(col, row, cols, rows, pad=0.0):
    """UV rect of atlas cell (col, row), row 0 = top of the image."""
    u0, u1 = col / cols, (col + 1) / cols
    v1, v0 = 1 - row / rows, 1 - (row + 1) / rows
    pu, pv = pad / cols, pad / rows
    return (u0 + pu, v0 + pv, u1 - pu, v1 - pv)


def tris(obj):
    return sum(len(p.vertices) - 2 for p in obj.data.polygons)


def export_fbx(obj, folder, variant=DEFAULT_VARIANT):
    """Export one object to <folder>/<obj.name>.fbx using a calibration variant.

    A: Blender defaults (axis change stored as a -90deg X node rotation, metres).
    B: CS2 Modding Suite add-on method (pre-rotate -90deg X, x100, FBX_SCALE_ALL).
    C: bake axis into vertices, no node rotation, FBX_SCALE_NONE (raw Y-up centimetres).
    """
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    bpy.ops.object.select_all(action="DESELECT")
    tmp = obj.copy()
    tmp.data = obj.data.copy()
    bpy.context.scene.collection.objects.link(tmp)
    bpy.context.view_layer.objects.active = tmp
    tmp.select_set(True)
    opts = dict(use_selection=True, axis_up="Y", axis_forward="-Z", apply_unit_scale=True,
                object_types={"MESH"}, use_mesh_modifiers=True, add_leaf_bones=False,
                mesh_smooth_type="FACE", use_tspace=True)
    if variant == "B":
        tmp.rotation_euler = (math.radians(-90), 0, 0)
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
        tmp.scale = (100, 100, 100)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        opts["apply_scale_options"] = "FBX_SCALE_ALL"
    elif variant == "C":
        opts.update(bake_space_transform=True, apply_scale_options="FBX_SCALE_NONE")
    else:
        opts["apply_scale_options"] = "FBX_SCALE_ALL"
    # The FBX object must carry the asset name exactly.
    name = obj.name
    obj.name = name + "__src"
    tmp.name = name
    tmp.data.name = name
    bpy.ops.export_scene.fbx(filepath=str(folder / f"{name}.fbx"), **opts)
    bpy.data.objects.remove(tmp, do_unlink=True)
    obj.name = name


def auto_smooth(obj, angle_deg=60):
    """Mark edges sharper than angle as sharp and smooth the rest (wiki: >= 60 deg)."""
    mesh = obj.data
    for p in mesh.polygons:
        p.use_smooth = True
    bm = bmesh.new()
    bm.from_mesh(mesh)
    lim = math.radians(angle_deg)
    for e in bm.edges:
        if len(e.link_faces) != 2 or e.calc_face_angle(0) > lim:
            e.smooth = False
    bm.to_mesh(mesh)
    bm.free()
