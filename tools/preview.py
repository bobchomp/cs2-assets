"""Render a textured preview of a CS2 asset folder from its exported FBX + PNGs.

Usage: <python-with-bpy> tools/preview.py <AssetFolder> <out.png> [azimuth_deg] [--lod LOD1|LOD2] [--night]
Imports the FBX files back (as the game would receive them), so it also checks the export.
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
folder, out = Path(args[0]), args[1]
az = math.radians(float(args[2])) if len(args) > 2 and not args[2].startswith("--") else math.radians(35)
lod = args[args.index("--lod") + 1] if "--lod" in args else None
night = "--night" in args
name = folder.name
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene


def img(path, data=False):
    if not path.exists():
        return None
    im = bpy.data.images.load(str(path))
    if data:
        im.colorspace_settings.name = "Non-Color"
    return im


def tinted(prefix):
    """Preview colour variations: --tint RRGGBB,RRGGBB,RRGGBB multiplies ControlMask R/G/B areas."""
    import numpy as np
    from PIL import Image
    cols = [tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) for h in args[args.index("--tint") + 1].split(",")]
    b = np.asarray(Image.open(folder / f"{prefix}_BaseColor.png").convert("RGBA"), np.float32) / 255
    cm = folder / f"{prefix}_ControlMask.png"
    m = np.asarray(Image.open(cm).convert("RGBA"), np.float32) / 255 if cm.exists() else np.zeros_like(b)
    rgb = b[..., :3].copy()
    for i, c in enumerate(cols[:3]):
        k = m[..., i:i + 1]
        rgb = rgb * (1 - k) + rgb * np.array(c, np.float32) * k
    tmp = Path(out).with_name("_tinted_" + prefix + ".png")
    Image.fromarray((np.dstack([rgb, b[..., 3:]]) * 255).astype(np.uint8), "RGBA").save(tmp)
    return bpy.data.images.load(str(tmp))


def tex_mat(prefix):
    m = bpy.data.materials.new(prefix)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    def node(im):
        n = nt.nodes.new("ShaderNodeTexImage")
        n.image = im
        return n
    base = img(folder / f"{prefix}_BaseColor.png")
    if base and "--tint" in args:
        base = tinted(prefix)
    if base:
        n = node(base)
        nt.links.new(n.outputs["Color"], b.inputs["Base Color"])
        nt.links.new(n.outputs["Alpha"], b.inputs["Alpha"])
    nrm = img(folder / f"{prefix}_Normal.png", True)
    if nrm:
        nm = nt.nodes.new("ShaderNodeNormalMap")
        nt.links.new(node(nrm).outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    mask = img(folder / f"{prefix}_MaskMap.png", True)
    if mask:
        n = node(mask)
        sep = nt.nodes.new("ShaderNodeSeparateColor")
        nt.links.new(n.outputs["Color"], sep.inputs["Color"])
        nt.links.new(sep.outputs["Red"], b.inputs["Metallic"])
        inv = nt.nodes.new("ShaderNodeMath")
        inv.operation = "SUBTRACT"
        inv.inputs[0].default_value = 1.0
        nt.links.new(n.outputs["Alpha"], inv.inputs[1])
        nt.links.new(inv.outputs[0], b.inputs["Roughness"])
    em = img(folder / f"{prefix}_Emissive.png")
    if em:
        nt.links.new(node(em).outputs["Color"], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = 4 if night else 1
    return m


def flat(rgb, alpha=1.0, rough=0.2, emit=0.0):
    m = bpy.data.materials.new("flat")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Alpha"].default_value = alpha
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (1.0, 0.8, 0.5, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m


tex_prefix = f"{name}_LOD2" if lod == "LOD2" else name
for f in sorted(folder.glob("*.fbx")):
    rest = f.stem[len(name):].lstrip("_")
    parts = rest.split("_") if rest else []
    this_lod = parts[0] if parts and parts[0].startswith("LOD") else None
    if this_lod != lod:
        continue
    sub = parts[-1] if parts and parts[-1] in ("Win", "Wim", "Gls", "Gra", "Wat") else None
    bpy.ops.import_scene.fbx(filepath=str(f))
    for o in bpy.context.selected_objects:
        if o.type != "MESH":
            continue
        o.data.materials.clear()
        if sub in ("Win", "Wim"):
            mat = flat((0.08, 0.1, 0.14), rough=0.05, emit=3.0 if night else 0.0)
        elif sub == "Gls":
            mat = flat((0.7, 0.8, 0.85), alpha=0.25, rough=0.02)
        elif sub == "Gra":
            mat = flat((0.25, 0.4, 0.15), rough=0.9)
        elif sub == "Wat":
            mat = flat((0.1, 0.25, 0.3), alpha=0.7, rough=0.05)
        else:
            mat = tex_mat(tex_prefix)
        o.data.materials.append(mat)

# The game renders single-sided: make back faces transparent so inverted faces show up as holes.
for m in bpy.data.materials:
    if not m.use_nodes:
        continue
    nt = m.node_tree
    outn = nt.nodes["Material Output"]
    src = outn.inputs["Surface"].links[0].from_socket
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(geo.outputs["Backfacing"], mix.inputs[0])
    nt.links.new(src, mix.inputs[1])
    nt.links.new(tr.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], outn.inputs["Surface"])

objs = [o for o in sc.objects if o.type == "MESH"]
pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
lo = Vector([min(p[i] for p in pts) for i in range(3)])
hi = Vector([max(p[i] for p in pts) for i in range(3)])
ctr = (lo + hi) / 2
rad = (hi - lo).length / 2
if "--focus" in args:  # --focus x,y,z,radius
    fx, fy, fz, fr = map(float, args[args.index("--focus") + 1].split(","))
    ctr, rad = Vector((fx, fy, fz)), fr
dist = rad * 3.4
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
sc.collection.objects.link(cam)
sc.camera = cam
cam.location = ctr + Vector((-math.sin(az) * dist, -math.cos(az) * dist, dist * 0.5))
cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 50
cam.data.clip_end = dist * 10
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
sc.collection.objects.link(sun)
sun.rotation_euler = (math.radians(50), 0, math.radians(-30))
sun.data.energy = 0.05 if night else 3.0
sc.world = bpy.data.worlds.new("w")
sc.world.use_nodes = True
bg = sc.world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.02, 0.03, 0.06, 1) if night else (0.6, 0.7, 0.8, 1)
bg.inputs["Strength"].default_value = 0.8
bpy.ops.mesh.primitive_plane_add(size=rad * 8, location=(ctr.x, ctr.y, -0.01))
sc.objects["Plane"].data.materials.append(flat((0.3, 0.33, 0.25), rough=0.9))
sc.render.engine = "CYCLES"
sc.cycles.samples = 32
sc.cycles.device = "CPU"
sc.render.resolution_x, sc.render.resolution_y = (512, 512) if "--square" in args else (1200, 700)
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print("rendered", out, "bounds", [round(v, 2) for v in lo], [round(v, 2) for v in hi])
