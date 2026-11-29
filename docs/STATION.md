# "Ashcombe" rural British station (two layouts)

| Asset | Layout | Lot | Main / LOD1 / LOD2 tris |
|---|---|---|---|
| `UK_RuralStation01` | two platforms, double track, footbridge, shelter | 25 × 5 cells (200 × 40 m) | 10 327 / 4 903 / 165 |
| `UK_RuralStation02` | single platform, single track | 25 × 3 cells (200 × 24 m) | 7 449 / 2 993 / 51 |

The single-platform version puts the track centre 1.875 m from the platform edge, half the wiki's
double-track spacing. **Verify in-game** that trains don't clip the platform or leave a gap. Its geometry is the same
building, canopy and up platform shifted 4 m back so the 3-cell lot stays centred. It has name boards at x = ±40.

The sections below describe the full two-platform layout.

Status: **v0.1 model built, waiting on the calibration result** (export variant). The editor setup
steps (track, paths, markers, colours) will be written once calibration confirms orientation.

Source: `src/UK_RuralStation01/` (`build.py` geometry for both layouts, `atlas.py` textures). Output: `ProjectFiles/UK_RuralStation01/` and `ProjectFiles/UK_RuralStation02/`.

QA: `tools/preview.py` renders single-sided like the game, so an inverted face shows as a hole.

## Design

| Element | Detail |
|---|---|
| Lot | 25 × 5 cells (200 × 40 m), City Service (train station) |
| Track | Double track along the lot, centreline 2 m behind lot centre (away from the road). Platform edges 7.5 m apart (wiki measurements). Nodes ≥ 212 m apart, 6 m outside the lot ends |
| Platforms | 160 m long, 0.85 m high, ramps 6.8 m at each end. Up platform 6.25 m wide (road side), down platform 4.5 m. Concrete coping with white edge + yellow line, blue engineering-brick walls |
| Station building | Red-brick single-storey booking hall (18 × 6.5 m, slate roof 40°, stone plinth/quoins/lintels/sills, 2-over-2 sashes) with a two-storey station-master's house (8 × 7.5 m, gable to the road). Entrance steps on the road side |
| Canopy | 22 m long cantilevered lean-to over the up platform, cast-iron columns with brackets, fretted valance boards |
| Waiting shelter | Timber shelter with bench and valance on the down platform |
| Footbridge | Lattice footbridge, deck underside 7.75 m (clears 7.7 m catenary poles), 2 × 20-step flights with landings each side |
| Name boards | "ASHCOMBE" running-in boards, one per platform |

## Budgets (v0.1)

| Mesh | Tris | Rule |
|---|---|---|
| Main | 10 327 | service building, placed rarely (no hard limit) |
| LOD1 | 4 903 | < 50 % of main ✓ |
| LOD2 | 165 | ≤ 500 ✓ |
| Win / LOD1_Win / LOD2_Win | 32 each | 16 windows |

Textures: one 2048² trim-sheet atlas (BaseColor, ControlMask, MaskMap, Normal). LOD1 and LOD2 share
it via `settings.json`.

## Colour variations (ControlMask)

- **R = paint** (doors, canopy columns and beam, footbridge, lattice): livery colour.
- **G = timber boarding** (shelter, valances, canopy soffit): cream / light shade.
- **B** unused.

Suggested colour sets (R, G):

| Livery | R | G |
|---|---|---|
| Brunswick green & cream | `#2E5E3E` | `#EFE6C8` |
| GWR light/dark stone | `#7A5A3A` | `#E3D2A8` |
| Midland maroon & cream | `#5E1F24` | `#EDE3C6` |
| Southern green & cream | `#3F7A45` | `#F0E9CC` |
| BR (Eastern) blue & white | `#2C4A78` | `#F2F2EE` |

## Window rooms

Booking hall = "Always on" (staffed). The house uses rooms 6–8, 12–13 and 17–19, so its
lights vary at night.

## To do after calibration

1. Re-export with the confirmed variant (`build.py <variant>`).
2. Write the step-by-step editor setup: import preset, lot size, track sub-net, pedestrian
   paths/areas over platforms, stairs and bridge, spawn/access markers, colour sets, UI thumbnail.
3. In-game review: scale, night windows, LOD switching, pathing (gizmo).
4. Props pass in the editor (benches, lamps, bins, fences) using base-game props.
