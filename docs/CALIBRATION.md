# Calibration test: step by step

**Why:** Blender can export models in several ways. The wiki doesn't say which one Cities: Skylines II
expects. This pack holds the same test cube exported 3 ways (**A**, **B**, **C**). You import all three
once and tell me which looks right. After that every asset (starting with the station) is exported the
right way. About 15 minutes, nothing is published, and nothing goes into your normal saves.

**What the cube is:** 8 m on each side, exactly one zoning cell. Each face is labelled (FRONT, BACK, LEFT,
RIGHT, TOP). A small yellow **L** block sits at the front-left corner. The letter of its variant is
printed on top.

---

## 1. Put the files in place

1. Download **`CS2Calib.zip`** (sent in the chat).
2. Create a folder for all your asset work, for example `Documents\CS2\ProjectFiles`.
   It must not be inside the game's own AppData folder.
3. Unzip so you end up with exactly this:
   ```
   Documents\CS2\ProjectFiles\
       CS2Calib\
           CS2Calib_A\   (15 files)
           CS2Calib_B\   (15 files)
           CS2Calib_C\   (15 files)
   ```
   Don't rename anything. Names are case sensitive.

## 2. Open the editor

1. Launch Cities: Skylines II. From the main menu, open the **Editor** and start the **Asset Editor**,
   which gives an empty world.
2. 📸 If you're unsure what you're looking at, send me a screenshot.

## 3. Import (one batch for all three)

1. Click **Asset Importer** (button at the bottom-centre of the screen).
2. **Project Root:** browse to `Documents\CS2\ProjectFiles` → **Select Directory**.
3. **Assets Folder:** pick **`CS2Calib`** (the parent folder, so all three import at once) → **Select Directory**.
4. Check the list. Each of the 3 assets should show 5 `.fbx` files, 9 `.png` files and `settings.json`.
   The LOD1 textures appear under settings.json.
   - 📸 **Screenshot the list.**
5. **Prefab Preset:** choose **Building**.
6. 📸 **Screenshot the panel showing the Import Seed**, or write the seed down. Keep it private,
   but we need to record it for re-imports later.
7. Click **Import**. It takes a few seconds. If any error or warning pops up, 📸 screenshot it.

## 4. Place them

1. Open the asset browser and search **`CS2Calib`**.
2. Place **A**, **B** and **C** next to each other on flat ground, with a gap between them.
   One of them may come in huge, tiny or lying on its side. That's expected, and it's what we're testing.

## 5. What to check (screenshots are best)

| # | Check | What "correct" looks like |
|---|---|---|
| 1 | 📸 All three from a distance | Upright, with **TOP** on top |
| 2 | Size | One grid cell wide (8 m), roughly as tall as a 2–3 storey house; the yellow L block about knee-to-waist height of a car |
| 3 | 📸 Look straight at the **FRONT** face | Text reads normally (not mirrored), and the yellow **L** block is at the **front-left** corner |
| 4 | Lot direction | Which face points to the lot's road/front side? (FRONT, BACK, LEFT or RIGHT) |
| 5 | 📸 **BACK** face, close up | The round bump looks **raised** (lit on its upper side), not dented. The **SHINY** half reflects more than **MATTE** |
| 6 | 📸 Night (use the time-of-day / lighting override in the editor) | On FRONT, the top-left window is **lit**, bottom-right is **never lit**, others vary. The orange **GLOW** square on RIGHT glows |
| 7 | 📸 Zoom far out slowly | At some distance the cube turns **purple with "LOD2"** (the far model) |
| 8 | (Optional) colour masks | Select the cube's mesh (Render Prefab), **Add Component → Color Properties**, add a colour set and pick 3 colours. The three bars on **LEFT** should take those colours |

Only the variant(s) that pass checks 1–3 matter for checks 4–8. You don't need all three for those.

## 6. Clean up

- Close the editor **without saving** (or save, it doesn't matter, it stays local).
- Optional: the import created folders under
  `%USERPROFILE%\AppData\LocalLow\Colossal Order\Cities Skylines II\ImportedData\`.
  You can delete the `CS2Calib…` items there later. Leaving them is harmless.

## 7. Send me

The screenshots (or just tell me) for:

- **Which variant looks right** (A, B or C), and what's wrong with the others (lying down, giant, mirrored…)
- Results of checks 4–7
- Any import errors

---

### For reference: what each variant is

| | Export method |
|---|---|
| A | Blender's default FBX export (axis change stored as an object rotation, metres) |
| B | The community "CS2 Modding Suite" add-on method (pre-rotated, ×100) |
| C | Axis change baked into the vertices, no object rotation, raw centimetres |

Rebuild with `<python-with-bpy> calibration/build_calibration.py`.
