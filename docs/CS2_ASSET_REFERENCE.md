# Cities: Skylines II — Asset Creation Reference

Research compiled 2026-11-29 (game patch 1.6.4f1, 10 Nov 2026). The official source is the
CS2 wiki (cs2.paradoxwikis.com, "Asset Pipeline: Buildings / Props / Decals / Surfaces",
"Assets: Importing", "Assets: Common Asset Principles"). Each fact is tagged:

- **[W]** stated on the official wiki (seen via search excerpts, not a full page read)
- **[C]** community source (e.g. the CS2 Modding Suite Blender add-on, Aug 2026)
- **[?]** unverified / inferred, so test in-game before relying on it

## 0. Current state of the tooling

- The Asset Editor is out. Colossal Order stepped back in Nov 2025; Iceflake Studios develops the game from 2026. [W/news]
- 1.6.2f1 (Sep 2026): per-window-type asset import settings, `-startEditor` launch flag,
  Parent Mesh / Group Index / Probability overrides when placing items on assets.
- 1.6.4f1 (Nov 2026): Visibility field removed from upload panel. Uploaded mods are **hidden by default** and
  visibility is set from the PDX Mods UI.
- Upcoming 2 Dec 2026: editor biomes (Alpine, Arid, Mediterranean, Tropical), tree-age controls,
  colour choices for placed objects, editor palettes.
- Publishing: Asset Editor → summary + screenshots → Submit → Paradox Mods.

## 1. Pipeline overview

```
Blender (model, UV, bake)  →  FBX meshes + PNG textures in one folder per asset
  →  Asset Importer (Project Root + Assets Folder → Import)
  →  Asset Editor (Object Info Panel: cost, capacity, consumption, …; place props/decor)
  →  Save → Publish to Paradox Mods
```

Put every file for one asset (meshes, LODs, sub-meshes, textures, settings) in **its own folder**. [W]
Before you import, check that the importer lists every texture and mesh and skips none. [W]

## 2. Naming (case sensitive) [W]

| Item | Example |
|---|---|
| Main mesh file / object | `ExampleAsset.fbx` / `ExampleAsset` |
| LOD1 | `ExampleAsset_LOD1.fbx`, object `ExampleAsset_LOD1`, material `ExampleAsset_LOD1` or `ExampleAsset_LOD1_Mtl` |
| LOD2 | `ExampleAsset_LOD2.fbx` (same pattern) |
| Sub-meshes | `ExampleAsset_<Shader>.fbx` e.g. `_Win`, `_Wim`, `_Wat` |
| Textures | `ExampleAsset_BaseColor.png`, `_Normal`, `_MaskMap`, `_ControlMask`, `_Emissive` |

Recommended asset name pattern: `Theme_AssetName_Level_LotSize_Module_LOD_Material`
(LOD part optional). [W]

### Sub-mesh shader suffixes

| Suffix | Meaning | Source |
|---|---|---|
| `_Win` | Opaque window with parallax interior ("room") map | [W] |
| `_Wim` | Milky/frosted glass with blurred interior (currently same parallax as Win) | [W] |
| `_Gls` | Clear transparent glass | [C] (wiki confirms a glass shader, exact suffix via add-on) |
| `_Gra` | Grass | [C] (same caveat) |
| `_Wat` | Water | [W] |

- **Main mesh: exactly one material. Sub-meshes (windows, glass, grass…): NO material.** [W]
- Export main and sub meshes as **FBX "2018" version**. [W]
  Blender's exporter writes FBX **7.4**. Blender-based creators report working imports,
  but this is **[?]** until we confirm it in-game.

## 3. Textures

General [W]:
- **PNG only.** Power-of-two sizes.
- Buildings: 512² – 4096². LOD2: 512² – 1024². Surfaces: 512²/1024²/2048², all maps same
  resolution. Decals: up to 4096². Props: any size (virtual texturing downscales per user setting).
- Normal map: **tangent space, OpenGL convention (Y+)**. Flat = (128,128,255). In Substance set Normal Map Format = OpenGL.
- Shading is PBR metallic/**glossiness** (not roughness): invert roughness when baking.
- Keep texel density consistent across UV islands. [W]
- UI thumbnails: square, usually 128×128. [W]

Required set for buildings/props: **BaseColor, ControlMask, MaskMap, Normal, Emissive**. [W]
Surfaces: BaseColor, MaskMap, Normal (with a different MaskMap layout from buildings). [W]

### Channel packing

| Map | R | G | B | A |
|---|---|---|---|---|
| ControlMask | colour-variation mask 1 | mask 2 | mask 3 | SnowRemove (darker = more snow; **not implemented yet**) |
| MaskMap | Metallic | Coat (extra gloss layer) | unused [C] | Glossiness [C] |

- ControlMask R/G/B areas must not overlap. Grey values multiply the tint. [W]
- Colour-variation alpha multiplies MaskMap metallic/gloss/coat (0 = off). [W]
- Emissive: **Emissive + Emissive ID** textures form a pair; up to **4 pairs**. Props have two
  mutually exclusive emissive pipelines. Decals recommend the single-source one. [W]
  The full emissive spec is still **[?]**. Read the wiki page before making night-lit assets.

### Windows (night lighting) [C]
Window faces (`Win`/`Wim`) are UV-mapped onto a **5×5 grid**. Each cell sets when that window's
"room" lights up at night. Spreading windows randomly across cells gives a natural night look. Each
window-type now has its own import settings (1.6.2).

## 4. LODs [W]

| | Buildings | Props |
|---|---|---|
| LOD1 | required; simplified main mesh, **shares main textures**; target **< 50 %** of main tris | required |
| LOD2 | required; **≤ 500 tris**, own baked textures 512–1024 (or reuse main textures if UVs fit) | optional (without it the prop vanishes at distance) |

## 5. Geometry & budget [W unless noted]

- No hard triangle limit. Compare with similar base-game assets for an average and a soft maximum.
- The "skip details < ~5 cm" rule is a guide, not a hard rule. Large assets may need coarser cuts.
- Auto-smooth ≥ 60° on curved small details (gutters, handles).
- Fences and railings: alpha-mapped planes, model only the support frame.
- Too many decor props on an asset hurts performance. There is no cap.

## 6. Scale, axes, pivot

- Units: metres, 1 Blender unit = 1 m. [C/?]
- Pivot: **bottom-centre** of the asset (ground level). [C]
- FBX export (CS2 Modding Suite add-on): `axis_up='Y'`, `axis_forward='-Z'`,
  `apply_unit_scale=True`, `apply_scale_options='FBX_SCALE_ALL'`, mesh only, no leaf bones.
  The add-on also rotates −90° X and scales ×100 before exporting. **[?] Unclear whether that is
  needed. We'll calibrate with a known 8 m cube in-game first.**
- Apply all transforms before export.

## 7. Lots & zoning [W]

- Zoned (spawnable) buildings: lot **1×2 (8×16 m) to 6×6 (48×48 m)**, 8 m cells. The zone
  algorithm prefers the largest lot that fits, so give a style a set of lot sizes.
- Signature / player-placed buildings: no zoned-lot limits. Editor max lot 1000×1000 tiles.
- Function values (cost, capacity, upkeep, consumption) are set in the Object Info Panel.

## 8. Open questions to verify (need the game, or a full wiki read)

1. Complete sub-mesh suffix table and exact casing (`_Gls`, `_Gra`, others like decals or lights?).
2. MaskMap B/A semantics and whether glossiness lives in A.
3. Correct export scale/rotation (calibration cube).
4. FBX 7.4 (Blender) acceptance vs the "2018" requirement.
5. Emissive / Emissive-ID encoding.
6. Importer `settings.json` keys (e.g. `materialTemplate`, texture sharing between assets).

## 9. Quality checklist (per asset)

- [ ] Folder = asset name. All files follow `Name[_Suffix].fbx/png`, case exact.
- [ ] Main mesh 1 material. Sub-meshes have none. Transforms applied. Pivot bottom-centre.
- [ ] Tris in line with comparable base-game asset. LOD1 < 50 %, LOD2 ≤ 500.
- [ ] No n-gons/non-manifold/degenerate faces. Normals outward. Auto-smooth set.
- [ ] Textures PNG, power of two, correct colour space (BaseColor sRGB, others linear), OpenGL normals.
- [ ] ControlMask channels non-overlapping. Glossiness (not roughness) in MaskMap.
- [ ] Windows on 5×5 grid. Emissive pairs ≤ 4.
- [ ] Lot size within 1×2–6×6 for zoned. Fits the 8 m grid.
- [ ] In-game check: day, night, snow, all LOD distances, colour variations.
- [ ] Thumbnail 128×128, screenshots, description. Published hidden, then made visible.

## Sources
- Official CS2 wiki: Asset Pipeline: Buildings / Props / Decals / Surfaces; Assets: Importing; Assets: Common Asset Principles; Substance 3D Painter Setup.
- Paradox dev diary "Adding Custom Assets".
- SteamDB patch notes 1.6.2f1 (15 Sep 2026), 1.6.4f1 (10 Nov 2026).
- CS2 Modding Suite for Blender — github.com/DanOkami/CS2-Exporter-for-Blender (Aug 2026).
