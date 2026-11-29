# cs2-assets

Custom assets for Cities: Skylines II, built in Blender and imported with the in-game Asset Editor.

- `docs/CS2_ASSET_REFERENCE.md`: technical spec: naming, textures, channel packing, LODs, lots, checklist, open questions.
- `tools/validate_asset.py`: checks an asset folder's file names, textures and FBX headers (no dependencies).
- `tools/blender_check.py`: geometry checks (tris, materials, LOD ratios, pivot). Needs Blender's `bpy`.
- `assets/<AssetName>/`: one folder per asset, holding exactly what the CS2 Asset Importer reads.

## Setup

```bash
python3 -m venv .venv && .venv/bin/pip install bpy
python3 tools/validate_asset.py assets/MyAsset --type building
.venv/bin/python tools/blender_check.py assets/MyAsset
```
