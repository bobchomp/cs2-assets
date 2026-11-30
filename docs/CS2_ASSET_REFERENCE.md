# Cities: Skylines II — Asset Creation Reference

Our working spec. It is condensed from the official wiki pages captured in [`docs/wiki/`](wiki/INDEX.md)
on 2026-11-29. The pages are "Verified by Paradox for 1.5.2f1" and were last edited Apr–Jul 2026. The game
is now at 1.6.4f1. When this doc and the wiki disagree, the wiki wins. Tags:

- **[W]** official wiki (file in `docs/wiki/` given where useful)
- **[C]** community source (CS2 Modding Suite Blender add-on, Aug 2026)
- **[?]** not documented anywhere, so it must be checked in-game

## 0. Tooling status (Nov 2026)

- The Asset Editor ships with the game. Iceflake Studios develops the game from 2026.
- 1.6.2f1 (Sep 2026) added per-window-type import settings, the `-startEditor` launch flag, and
  Parent Mesh / Group Index / Probability overrides.
- 1.6.4f1 (Nov 2026): uploads are **hidden by default**, and visibility is set on PDX Mods web. The wiki's
  upload page still shows the old Visibility field.
- 2 Dec 2026 update: editor biomes, tree-age controls, colour choices and palettes.

## 1. Workflow [W: Assets_Importing, Package_Share_and_Upload]

```
Blender → ProjectFiles/<AssetName>/  (FBX meshes + PNG textures + settings.json)
  → Editor ▸ Asset Importer: Project Root = ProjectFiles, Asset Folder = <AssetName>
      (or a parent folder for batch import) ▸ Prefab Preset ▸ Import
  → configure (Object Info / inspector, props, markers, areas, colour variations, emissive, UI Object)
  → Save (⋯ menu) → Share (Method 1) or Package → test .cok → Share (Method 2)
```

- **Folder name = main mesh name = prefab name.** Keep the Project Root clean, with one sub-folder per asset.
- **Prefab presets:** No Preset (mesh only or re-import), Building, Signature, City Service,
  Spawnable, Building Extension, City Service Extension, Static Object (props), Aging Tree,
  Simple Plant, Existing Prefab in Project.
- **Import Seed:** comes from the Project Root location and feeds every asset's GUID. Don't share it.
  **Write it down per asset**, because a moved or new Project Root gives a new seed and breaks re-imports.
- **Re-import:** the folder contents must stay identical (same file names). Start the editor fresh, touch
  nothing, use **No Preset** and Import, then place and save the asset and restart the game.
- Imported data lives in `%LOCALAPPDATA%Low\Colossal Order\Cities Skylines II\ImportedData\`.
  **Never rename or move** anything there. Share only packaged `.cok` files.
- Assets that share textures must be in **the same `.cok`**. Built-in textures can't be shared.
- Local props used on an asset are packaged into the same `.cok` automatically.
  Subscribed props become Mod Dependencies.
- After uploading, move the local ImportedData files out of the game folder so they don't
  collide with the subscribed copy.

## 2. Naming (case sensitive) [W: Asset_Pipeline_Buildings]

- **No underscores inside the asset name itself.** The importer splits names at `_` into
  `Theme_Name_Level_LotSize_Module_LOD_Material` fields plus a known suffix. An unknown field makes it skip the whole
  folder: `CS2Calib_B_LOD1_Win` failed with *FormatException: Parsing ... suffix:'_B' extra:'_LOD1'* (seen in-game,
  Nov 2026). Use `CS2CalibB`, `AshcombeStation01`. Underscores only for real fields/suffixes. [in-game]
- The FBX filename **must equal** the mesh object name.
- Material name = mesh name, or `<mesh>_Mtl`.
- Pattern: `Theme_AssetName_Level_LotSize_Module_LOD_Material`, for example `EU_Townhouse_L1_2x3`.

| Part | File / object | Material |
|---|---|---|
| Main | `X.fbx` | **exactly 1**: `X` or `X_Mtl` |
| Windows (interior parallax) | `X_Win.fbx` | none |
| Windows, milky glass | `X_Wim.fbx` (currently renders same as Win) | none |
| Clear glass | `X_Gls.fbx` | none |
| Terrain grass | `X_Gra.fbx` | none |
| Water | `X_Wat.fbx` | none |
| LOD1 | `X_LOD1.fbx` + `X_LOD1_Win/Gls/Gra/Wat.fbx` | `X_LOD1[_Mtl]` |
| LOD2 | `X_LOD2.fbx` + optional `X_LOD2_Win/Gra/Wat.fbx` | `X_LOD2[_Mtl]` |

- Sub-meshes must share the parent's **position, rotation and pivot**.
- Sub-meshes need no textures because they use shaders.
- Export everything as **FBX 2018**. Blender writes FBX 7.4 **[?]**, so we check this with the calibration test.

## 3. Geometry [W]

- **Pivot at bottom-centre. Ground = exactly 0 on the vertical axis.** Model with correct rotation,
  because a rotated mesh can break animations.
- **Auto foundation:** the game generates a foundation from vertices and edges at y=0. For visible
  underground parts, keep no edge at 0. Downward-facing polygons at y=0 cancel the foundation.
- **What to model:** inset windows, frames, doors, handles (about 5 cm), gutters, chimneys and eaves.
  Detail under 5 cm goes in the normal map, unless it changes the silhouette.
- **Make these props instead:** AC units, fire escapes, vents, mailboxes.
- **Fences:** alpha-mapped planes with a modelled frame. Intersect meshes instead of joining topology.
- Auto-smooth ≥ 60°.
- UVs in 0–1 with mip-safe padding (more padding for mirrored islands). Separate dark and light materials.
  Consistent texel density. Overlapping or stacked UVs are OK on the main mesh.
- **Glass (`_Gls`):** give it thickness, because it is single sided. No overlapping UVs. Hand-UV big canopies.
- **Water (`_Wat`):** maximise UV space, since UV size sets the ripple scale. Model the floor under it.
  Water enclosed in glass does not render.
- **Grass (`_Gra`):** projects the terrain texture. Auto-UV is fine, no overlaps.
- **Vehicle bays:** at least 3 m wide, clearance ≤ 4.6 m (the tram-wire limit).
- **Helipads:** have airspace that blocks nearby zone growth.

### Triangle budgets, main mesh only (base-game average / soft max) [W]

| Zone | Avg | Soft max |
|---|---|---|
| Low density housing / business / office | 8 000 | 15 000 |
| Medium density row housing | 6 000 | 14 000 |
| Mixed housing (excl. storefront) | 15 000 | 28 000 |
| Medium density housing | 35 000 | 75 000 |
| High density business | 14 000 | 30 000 |
| High density housing | 50 000 | 95 000 |
| High density offices | 40 000 | 78 000 |
| Specialized industry hubs | 20 000 | 62 000 |
| Industrial manufacturing / warehouses | 3 000 | 6 000 |
| Industrial storage | 15 000 | 35 000 |
| Low rent housing | 15 000 | 25 000 |

- **Signature buildings:** higher budget, since each is placed once.
- **Service buildings:** budget by how often players place them.
- **Props:** "common sense".
- **Decals:** about 12 tris (a projection cube).

## 4. Windows & night lighting [W]

- Each window opening gets its **own polygon**. One polygon may cover several panes in a frame.
  Don't use one polygon across multiple openings. Align it to the frames, or scale it up slightly.
- Window UVs drive both the parallax rooms and the night lights. The UV square is a **5×5 grid of
  25 cells**, read left→right, top→bottom:
  - top-left cell = **Always on**
  - Room 01–23 = randomly lit, based on occupancy
  - bottom-right cell = **Always off**
  - Reference image: `Assetcreation_Window_Illumination_Room_Map_Reference.png`.
- Rules for window UVs:
  - **No overlapping** window UVs.
  - The island's **top edge = the window's world top**.
  - Keep the aspect ratio (scale down, never stretch). Size is free.
  - Use as many rooms as is plausible.
  - Neighbouring windows in the same cell read as one room.
- Interior style comes from the mesh name. Include one of `Industrial`, `Office`, `ResidentialHigh`,
  `ResidentialLow`, `CommercialHigh`, `CommercialLow`. Otherwise you get Office.
- **LOD1:** don't simplify `_Win`.
- **LOD2:** `_LOD2_Win` may reuse the full window mesh, with **identical UVs**. It floats slightly
  above the LOD2 shell. Keep only the windows visible at distance.

## 5. Textures [W]

- **PNG, power of two, 512²–4096²**, the same for buildings, props and decals.
  **All maps in a set must share one resolution.**
- Virtual texturing downsizes the textures in game.
- Use smaller textures for small props and decals.
- **Surfaces:** 512/1024/2048, seamless tiling.
- **LOD2:** 512²–1024².
- Base-game look is "clean". Use grunge sparingly and avoid visible repetition on roofs and walls.
- Required for buildings and props: **BaseColor, ControlMask, MaskMap, Normal**, plus Emissive if the asset is lit.

| Map | R | G | B | A |
|---|---|---|---|---|
| `_BaseColor` | diffuse | ← | ← | opacity, clip at 50 % (binary) |
| `_ControlMask` | colour mask 1 | colour mask 2 | colour mask 3 | SnowRemove: white = no snow (**not implemented**, futureproof) |
| `_MaskMap` (buildings/props/decals) | metallic | coat | **black (unused)** | **glossiness** (= 1 − roughness) |
| `_MaskMap` (**surfaces**) | metallic | metallic/smoothness mask | normal mask | glossiness |
| `_Normal` | tangent-space **OpenGL** (Y+), linear, flat = 128,128,255 | | | |

- ControlMask R/G/B areas must be **mutually exclusive**. Grey values multiply-tint the diffuse.
- Decals: darken and desaturate the BaseColor. Keep metallic and coat black.

### Emissive [W] — choose ONE pipeline per asset

- **Single:** `X_Emissive.png`, RGB colour × brightness. Purpose is set in the editor
  (Decorative, NeonSign, …).
- **Multiple:** up to 4 pairs `X_Emissive0..3.png` + `X_EmissiveID0..3.png`.
  - The ID map is grayscale, 1–255, with 0 = no light. Space IDs apart, e.g. 10, 20, 30.
  - Neighbouring values can merge.
  - ID maps must be **pixel-perfect**: no AA and no dilation. Emissive maps may dilate.
  - **At most 4 lights per triangle**, including shared-vertex neighbours.
- Emissive is screen-space glow, not a real light. Use Light props/effects for real light, sparingly.
- Emissive Properties and Color Properties go on the **main mesh Render Prefab only**. LODs inherit them.

### Texture sharing via `settings.json` [W: Assets_Texture_Sharing]
LOD1 normally shares the main textures:

```json
{ "sharedAssets": {
  "X_LOD1_BaseColor.png": "X_BaseColor.png",
  "X_LOD1_ControlMask.png": "X_ControlMask.png",
  "X_LOD1_MaskMap.png": "X_MaskMap.png",
  "X_LOD1_Normal.png": "X_Normal.png",
  "X_LOD1_Emissive.png": "X_Emissive.png" } }
```

- Share a **whole set**, with **relative** paths like `../Other/Other_BaseColor.png`.
- Share between assets seen together, such as a building and its extensions.
- Decals need `"materialTemplate": "DefaultDecal"` in `settings.json`.
- After importing assets that share textures one by one, windows may go dark until a restart.

## 6. LODs [W]

| | LOD1 | LOD2 |
|---|---|---|
| Buildings | required, **< 50 %** of main tris, shares textures, keep silhouette (avoid popping), needs LOD1 sub-meshes | required, **≤ 500 tris**, silhouette only, own baked 512–1024 textures (or main textures if UVs fit) |
| Props | required | optional (prop vanishes at distance without it); ≤ 500 for the largest, as low as ~10 for tiny |
| Decals | none | none |

## 7. Zoning, lots, levels [W]

- **Zones:**
  - Residential: Low, Med Row, Med, High, Mixed, Low Rent
  - Commercial: Low (incl. gas stations, motels), High (incl. hotels)
  - Office: Low, High
  - Industrial: Manufacturing (incl. warehouses)
- **Cell = 8×8 m.** Lots are Width (along the road) × Depth.
- **Zoned buildings: 1×2 to 6×6.** The spawner picks the largest lot that fits, deepest first, then widest.
  As land value rises, the spawner splits big lots into smaller ones.
- **For a zoned pack:**
  - Cover many lot sizes.
  - Give **every lot size a full level 1–5 set**.
  - Base game uses unique meshes for L1, L3 and L5, with L2 and L4 as non-visual upgrades.
  - Show levels through size on the lot, floor count, detail, dormers, gutters, porches and material quality.
- **Service buildings:** max lot 1000×1000 cells. Upgrades can be:
  - Operational: no mesh.
  - Extensions: fixed slot, can delete props using Clear Area.
  - Sub-buildings: placed around the lot. Their road side faces the lot centre.
- **Signature buildings:** no lot limit, one per city. Cost, upkeep and effects are set by the creator.

## 8. Decorating in the editor [W: Assets_Common_Asset_Principles]

- **Snapping:** turn on **"Binds overlapping items to a building"**. It is a per-tool setting.
- **Pedestrians:** Walking, Hangaround, Gympark or Park areas, linked by Pedestrian Access Location markers.
- **Doors:** Pedestrian or Restricted Spawn Locations, placed inside the mesh behind doors and away from the lot edge.
- **Vehicles:** Invisible Car/Road Paths with Car Spawn or Garage Locations, placed deep inside the lot.
- **Testing paths:** Developer Mode (Tab) ▸ Gizmo ▸ **Pathfind Debug System**. Not "Path Debug System".
- **Sub-object parent mesh:** −1 = terrain, 0..n = mesh element, 1000+ = another sub-object.
- **Grouping:** a Group Index links spawning across sub-objects. The group uses the lowest probability.
  Markers stay at 100 %.
- **Sub-nets:** set Invert When = LeftHandTraffic to support left-hand-drive maps.
- **Fences and hedges:** use Lanes. They dedupe across neighbouring lots.
- **Sound:** one per service or signature asset. Zoned buildings get theirs from the zone.
- **Thumbnails:** UI Object, 1:1, usually 128². Upgrades use Group = none.

## 9. Publishing [W]

- **Mod thumbnail:** 512²–1024², .jpg, ≤ 2 MB, square.
- **Name:** ≤ 60 characters. **Short description:** ≤ 200. **Long description:** ≤ 20 000.
- **Screenshots:** up to 10 .jpg, ≤ 2 MB each. **Tags:** up to 10. Set the tags on the PDX Mods web.
- Allowance: 3 private and 5 unlisted mods.
- **Updates:** tick "Update previously shared asset", pick the mod, version = previous + 1, add a changelog.
- Keep file names stable. Renaming needs a manual **Obsolete Identifiers** entry, or old saves break.

## 10. Still unverified, so check with the calibration pack in-game

1. Blender's FBX export settings: axes (`Y` up, `-Z` forward?), scale (1.0 vs the add-on's ×100), apply-transform.
2. Whether Blender's FBX 7.4 imports cleanly (wiki says 2018).
3. Blender tangent space matches the game's (MikkTSpace assumed).

## 11. Per-asset checklist

- [ ] Folder = `X`. Files `X[_LODn][_Sub].fbx` / `X[_LOD2]_<Map>.png`, case exact. Object = filename.
- [ ] Main: 1 material named `X`/`X_Mtl`. Sub-meshes: no material, same pivot.
- [ ] Pivot bottom-centre, ground y=0. Foundation behaviour intended. Transforms applied.
- [ ] Tris ≤ zone soft max (aim near the average). LOD1 < 50 %. LOD2 ≤ 500.
- [ ] Clean mesh: no n-gons, non-manifold or degenerate faces. Normals out. Auto-smooth ≥ 60°.
- [ ] Textures: PNG, power of two, 512–4096, one resolution per set. MaskMap B black, A = gloss. OpenGL normals.
- [ ] ControlMask channels exclusive. SnowRemove authored for covered areas.
- [ ] Windows: one polygon per opening. 5×5 room UVs upright, no overlap. Interior keyword in name.
- [ ] Emissive: one pipeline. ID maps pixel-perfect, ≤ 4 lights per triangle.
- [ ] `settings.json` shares LOD1 textures (and any cross-asset sets).
- [ ] Zoned: lot 1×2–6×6, a full L1–L5 set per lot size.
- [ ] Editor: paths tested with the gizmo. Markers inside the mesh. LHT invert set. Colour sets checked at day, night and in weather.
- [ ] Import seed recorded. Package tested (Method 2) before sharing.

## Sources

- `docs/wiki/` (22 official and community pages, see [INDEX](wiki/INDEX.md)).
- SteamDB patch notes 1.6.2f1 and 1.6.4f1.
- [CS2 Modding Suite for Blender](https://github.com/DanOkami/CS2-Exporter-for-Blender).
