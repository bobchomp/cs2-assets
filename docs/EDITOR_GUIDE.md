# Ashcombe stations: from files to a working station

Step by step, for someone new to the Asset Editor. Follow the parts in order. 📸 = send me a screenshot,
especially if something doesn't match what's written here. Several steps (tracks, passenger routes)
depend on things only visible in-game, so expect a round or two of "here's what I see" → "do this".

Budget roughly 15 min (Part A) + 30–60 min per station the first time.

What you're making:
- **AshcombeStation01**: two platforms + footbridge, lot 25 × 5 cells
- **AshcombeStation02**: single platform, lot 25 × 3 cells

---

## Part A: Calibration test (once, before anything else)

Follow **`docs/CALIBRATION.md`** with `CS2Calib.zip`, then tell me which cube variant (**A / B / C**)
stands upright, the right size, and not mirrored.

- If it's **C**, the station files you already have are correct. Go straight to Part B.
- If it's **A** or **B**, wait: I'll re-export the stations (about a minute) and send new files.

---

## Part B: Put the files in place

1. Download **`Ashcombe_Stations.zip`** (sent in the chat).
2. Unzip it into the same `ProjectFiles` folder you used for the calibration test, so you get:
   ```
   Documents\CS2\ProjectFiles\
       AshcombeStation01\      (6 .fbx, 5 .png, settings.json)
       AshcombeStation02\      (6 .fbx, 5 .png, settings.json)
   Documents\CS2\Thumbnails\   (icons: keep these OUTSIDE ProjectFiles)
   ```
   Put the `Thumbnails` folder *next to* `ProjectFiles`, not inside it. Don't rename anything.

---

## Part C: Import

Do this once per station. The steps below use 01; repeat for 02.

1. Start the game → **Editor** → Asset Editor (empty world).
2. Click **Asset Importer** (bottom-centre).
3. **Project Root** → `Documents\CS2\ProjectFiles` → *Select Directory*.
4. **Assets Folder** → `AshcombeStation01` → *Select Directory*.
5. Check the file list:
   - 6 meshes: main, `_Win`, `_LOD1`, `_LOD1_Win`, `_LOD2`, `_LOD2_Win`
   - 5 textures: BaseColor, ControlMask, MaskMap, Normal, Emissive
   - under `settings.json`, the LOD1/LOD2 textures it shares
   - 📸 the list
6. **Prefab Preset:** choose **Existing Prefab in Project** and pick the base game's **Train Station**
   (the standard one, e.g. "Train Station 01"). This copies all of its game components (train station
   function, capacity, costs, UI category) onto ours. It copies everything except the props, tracks and
   paths, which we add ourselves.
   *If that preset isn't offered or you can't find the station, use **City Service** instead and tell me.*
7. **Write down the Import Seed** (keep it private). Needed to update the asset later.
8. Click **Import**. 📸 any error.
9. Open the asset browser, search **AshcombeStation01**, and place it on flat ground with space around it.
   📸 from above, showing the whole lot.

**Check:** the building's road side (steps, "ASHCOMBE STATION" sign) should face the lot's front/road edge.
If it faces the back, tell me (that's a one-line fix on my side).

---

## Part D: Basic settings (inspector / Object Info panel)

Select the placed station; its components appear in the inspector on the right.

1. **Lot size:** in the building component, set **Lot Width 25** and **Lot Depth 5** (02: **25 × 3**).
   The lot outline should frame the model: platforms run nearly end to end, and the road edge is just
   in front of the steps. 📸
2. **Costs & capacity:** leave what was copied from Train Station 01 for now. We can tune it later
   (a rural station should probably be cheaper with lower capacity).
3. **UI Object** component (add it if missing):
   - **Group:** same as the base train station (Transportation → Train). If unsure, 📸 the base
     station's UI Object and copy it.
   - **Icon:** click the icon → *select from disk* → `Thumbnails\AshcombeStation01_Icon.png`.
4. Use the **⋯** menu next to the asset in the workspace → **Save**. Save after every part from here on.

---

## Part E: Colours and lamp glow (on the mesh)

### Colour variations (livery)

1. Open **Asset Browser → Render Prefabs**, search `AshcombeStation01` and select the **main mesh**
   (not `_LOD1`/`_LOD2`, not `_Win`).
2. **Add Component → Color Properties.**
3. Under **Color Variations**, add one item per livery. In each item:
   - Channel 0 = paintwork
   - Channel 1 = timber boarding
   - Channel 2 = unused, leave white

   Type the HEX values:

   | Livery | Channel 0 | Channel 1 | Channel 2 |
   |---|---|---|---|
   | Brunswick green & cream | `2E5E3E` | `EFE6C8` | `FFFFFF` |
   | Midland maroon & cream | `5E1F24` | `EDE3C6` | `FFFFFF` |
   | GWR light & dark stone | `7A5A3A` | `E3D2A8` | `FFFFFF` |
   | Southern green & cream | `3F7A45` | `F0E9CC` | `FFFFFF` |
   | BR blue & white | `2C4A78` | `F2F2EE` | `FFFFFF` |

   Keep **A (alpha) fully opaque** on every channel. Lower alpha makes the paint matte.
4. Optional: **Hue / Saturation / Brightness Randomness** ≈ 3% for subtle variety.
5. Each placement now picks one livery at random. To favour one, duplicate it.
6. 📸 the station with a colour set showing. Save.

### Lamp glow

1. On the same main-mesh Render Prefab, find **Emissive Properties** (added automatically; if not:
   Add Component → Emissive Properties).
2. Element 0 → **Purpose:** pick the one used by base-game street/platform lamps so they switch on at
   night. 📸 the dropdown if unsure and I'll tell you which.
3. **Color:** `FFB860` (warm gaslight). **Intensity:** start around 2, then judge it at night.
4. Set the editor time to night and check: the lamp lanterns glow, booking-hall windows are always lit,
   and the house windows vary. 📸. Save.

---

## Part F: Tracks

The tracks are a real rail network placed through the lot, so trains can stop here (see the chat for why).
This is the step most worth copying from the base game.

1. **Look first:** place the base game **Train Station 01** somewhere empty, select it, and open its
   **Object Sub Nets** component. 📸 the list: which net prefab(s) it uses for the station tracks, plus one
   element expanded (Bezier points, Parent Mesh). I'll write the exact values for our station from that.
2. Expected result for ours, which I'll confirm from your screenshot:
   - **01:** a **double** station track along the lot, centred **2.0 m behind** the lot centre (away
     from the road). End nodes **6 m beyond each lot end**: X = −106 and +106, so ≥ 212 m between them.
   - **02:** a **single** track **1.875 m** from the platform edge, about **4.1 m behind** the lot centre,
     with the same end-node positions.
3. Draw it with the same net prefab, with snapping **"Binds overlapping items to a building"** on, then
   type the exact positions into the Sub Net's Bezier points. The trains' stop positions come from that
   station track piece, as in the base game.
4. 📸 from above and from platform level. Trains must not clip the platform edge, and there must be no
   big gap. **On 02 this checks my 1.875 m guess.**

---

## Part G: Passenger routes

Passengers need a connected route: road → door → building → platforms, and on 01 also up the
footbridge to platform 2. Base-game reference is again Train Station 01. 📸 its **Object Sub Areas** and
markers if things don't connect.

1. **Road side:** a **Pedestrian Spawn Location** just *inside* the main double door (behind the door, so
   people appear/disappear out of sight). A short **Walking Area** from the lot's road edge to the steps.
2. **Platform side:** a **Pedestrian Spawn Location** inside each platform-side door, with a
   **Pedestrian Access Location** where each door meets the platform.
3. **Platforms:** cover each platform top with a **Hangaround Area**. That's where passengers wait,
   as on base-game platforms. Keep all of its nodes at the same height, parented to the same mesh.
4. **Footbridge (01 only):** a pedestrian path (network) from platform 1, up the stairs, across the deck
   and down to platform 2, with **Pedestrian Access Locations** where it meets each Hangaround Area.
   This is the fiddliest part; 📸 what you get and we'll adjust.
5. **Check it:** enable Developer Mode (Steam launch option, see the wiki's Developer mode page). In the
   editor press **Tab → Gizmo → Pathfind Debug System → Enable** (*not* "Path Debug System"), then set
   **Visualize Queries → Disable**. Green lines = pedestrian lanes. Every area and door should be linked.
   📸.
6. **Left-hand traffic:** the UK drives on the left. On the **Object Sub Nets** component set
   **Invert When → LeftHandTraffic**, so lane directions flip on LHT maps.

Save.

---

## Part H: Optional extras

- **Benches citizens actually use:** the modelled benches are decoration. Add a few base-game benches
  (search "Bench") on the platforms if you want people sitting. They need to touch the Hangaround Area.
- **Real light on the platforms:** the lanterns glow but don't light the ground. You can add a few
  **Light Source** effects at lamp positions, used sparingly (too many cause rendering artefacts).
- **Fire effects** (shown when the building burns): a couple of smoke/fire effects at the chimneys and doors.

---

## Part I: Test in a real game

1. Save the asset (⋯ → Save).
2. Follow the wiki's **"Method 2: Package, Test Locally, then Share"** (`docs/wiki/Assets_Package,_Share_and_Upload.md`):
   package → move files as described → start a city.
3. In a test city, connect the station to a railway, add a train line that stops here, and watch:
   - trains stop with doors along the platforms
   - passengers walk in from the road and wait on the platforms
   - (01) people cross the footbridge
   - night lights, snow, distance views (the far LOD should stay convincing)

   📸 anything odd.

---

## Part J: Publish (when you're ready)

Wiki *Method 1/2* (Share). The values for the upload panel:

| Field | Suggestion |
|---|---|
| Thumbnail | `Thumbnails\AshcombeStation01_ModThumbnail.jpg` (square, < 2 MB) |
| Name (≤ 60) | `Ashcombe Rural Railway Station` |
| Short description (≤ 200) | `Victorian red-brick country station with canopy, footbridge and two 160 m platforms. Includes a single-platform version.` |
| Screenshots | up to 10 in-game .jpg (I can suggest shots) |
| Visibility | uploads are hidden by default; set it on the Paradox Mods website after checking the page |

Package **both stations in one upload**. If you change any file name later, the asset loses its identity
in existing saves (see "Obsolete Identifiers" on the wiki), so keep names fixed.

---

### If something goes wrong

- **Import list is missing files:** a folder or name doesn't match. 📸 the list and the folder.
- **Model huge/tiny/sideways/mirrored:** wrong export variant. Redo Part A.
- **Windows dark after importing several assets:** restart the game (known editor issue).
- **Need to update a mesh later:** see wiki "Re-importing": same Project Root (same seed), **No Preset**, import.
