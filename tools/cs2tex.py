"""Texture helpers for CS2 asset sets (numpy + Pillow, no bpy needed).

Conventions (docs/CS2_ASSET_REFERENCE.md §5):
  BaseColor  RGB diffuse, A opacity (clip at 50%)
  ControlMask R/G/B colour masks (mutually exclusive), A SnowRemove (white = no snow)
  MaskMap    R metallic, G coat, B black, A glossiness
  Normal     tangent-space OpenGL (green = up in image), flat (128,128,255)
Arrays are float32 HxWxC in 0..1, row 0 = top of the image (UV v = 1).
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


class TextureSet:
    def __init__(self, size):
        self.size = size
        s = size
        self.base = np.ones((s, s, 4), np.float32)          # RGB + opacity
        self.base[..., :3] = 0.5
        self.control = np.zeros((s, s, 4), np.float32)      # masks off, A = SnowRemove
        self.control[..., 3] = 0.0
        self.mask = np.zeros((s, s, 4), np.float32)         # metallic, coat, 0, gloss
        self.mask[..., 3] = 0.25
        self.height = np.zeros((s, s), np.float32)
        self.emissive = None

    def region(self, rect):
        """Pixel slice for a UV rect (u0, v0, u1, v1)."""
        u0, v0, u1, v1 = rect
        s = self.size
        x0, x1 = int(round(u0 * s)), int(round(u1 * s))
        y0, y1 = int(round((1 - v1) * s)), int(round((1 - v0) * s))
        return slice(y0, y1), slice(x0, x1)

    def ensure_emissive(self):
        if self.emissive is None:
            self.emissive = np.zeros((self.size, self.size, 3), np.float32)
        return self.emissive

    def normal(self, strength=4.0):
        h = self.height
        dx = np.roll(h, -1, 1) - np.roll(h, 1, 1)
        dy = np.roll(h, 1, 0) - np.roll(h, -1, 0)   # +v is up the image (row decreasing)
        n = np.dstack([-dx * strength, -dy * strength, np.ones_like(h)])
        n /= np.linalg.norm(n, axis=2, keepdims=True)
        return n * 0.5 + 0.5

    def save(self, folder, prefix, maps=("BaseColor", "ControlMask", "MaskMap", "Normal")):
        folder = Path(folder)
        folder.mkdir(parents=True, exist_ok=True)
        out = {
            "BaseColor": (self.base, "RGBA"),
            "ControlMask": (self.control, "RGBA"),
            "MaskMap": (self.mask, "RGBA"),
            "Normal": (self.normal(), "RGB"),
        }
        if self.emissive is not None:
            out["Emissive"] = (self.emissive, "RGB")
            maps = tuple(maps) + ("Emissive",)
        for m in maps:
            arr, mode = out[m]
            if m == "MaskMap":
                arr = arr.copy()
                arr[..., 2] = 0.0  # B must stay black
            img = Image.fromarray((np.clip(arr, 0, 1) * 255 + 0.5).astype(np.uint8), mode)
            img.save(folder / f"{prefix}_{m}.png", optimize=True)


def text_layer(size, items):
    """Rasterise [(text, (x, y) px centre, px height)] to a 0..1 mask."""
    img = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(img)
    for text, (x, y), h in items:
        font = ImageFont.truetype(FONT, int(h))
        d.text((x, y), text, fill=255, font=font, anchor="mm")
    return np.asarray(img, np.float32) / 255


def paint(arr, ys, xs, rgb, mask=None):
    """Fill region (or masked part of it) with an RGB(A) value."""
    region = arr[ys, xs]
    val = np.array(rgb, np.float32)
    if mask is None:
        region[..., : len(val)] = val
    else:
        m = mask[ys, xs][..., None] if mask.shape == arr.shape[:2] else mask[..., None]
        region[..., : len(val)] = region[..., : len(val)] * (1 - m) + val * m
    arr[ys, xs] = region


def noise(shape, scale, seed=0, octaves=4):
    """Cheap value noise in 0..1 (tileable on integer multiples of the shape)."""
    rng = np.random.default_rng(seed)
    out = np.zeros(shape, np.float32)
    amp, total = 1.0, 0.0
    for o in range(octaves):
        cells = max(1, int(scale * 2 ** o))
        g = rng.random((cells, cells)).astype(np.float32)
        img = Image.fromarray((g * 255).astype(np.uint8)).resize(shape[::-1], Image.BICUBIC)
        out += amp * np.asarray(img, np.float32) / 255
        total += amp
        amp *= 0.5
    return out / total
