# "Ashcombe" rural British station (two layouts)

| Asset | Layout | Lot | Main / LOD1 / LOD2 tris |
|---|---|---|---|
| `UK_RuralStation01` | two platforms, double track, footbridge, shelter | 25 × 5 cells (200 × 40 m) | 23 665 / 9 001 / 237 |
| `UK_RuralStation02` | single platform, single track | 25 × 3 cells (200 × 24 m) | 16 457 / 5 275 / 51 |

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

## Detail pass (v0.2)

Layout and buildings are unchanged from v0.1. Added:

- **Textures:** 4096² atlas (8 × 8 cells):
  - Flemish-bond brick with burnt headers, tooled and chipped ashlar, random-width slates with overlap shadows and lichen
  - engineering brick with lime bloom, tarmac with repairs, fine cracks and gum, coping with worn white edge
  - flaking paint, lead, terracotta with soot
  - unique decals: name board, "ASHCOMBE STATION" frieze, 8 enamel signs, 2 posters, clock face, lamp glass, fire bucket, cast-iron bench end, glazed 4-panel and double doors, "Passengers must not cross the line" notice
- **Building:**
  - 3D two-over-two sashes (box frame, meeting rail, glazing bar, horns), stone sills, lintels, keystones on the house
  - door frames, glazed fanlights over the tall doors (part of the window sub-mesh, so they light at night), stone thresholds
  - eaves cornice and first-floor string course, chamfered plinth
  - soffits, pierced bargeboards with finials and pendants, rolled ridge tiles, half-round gutters, swan-necked downpipes with brackets and shoes
  - corbelled chimneys with lead aprons and pots, lead flashing at the roof abutment
  - road frieze, enamel door signs, poster board, fire-bucket rack, entrance handrails and flower troughs
- **Platforms:**
  - projecting coping lip
  - snow-free tarmac under the canopy/shelter (ControlMask A, futureproof)
  - paling fences with posts, Victorian lamp posts (emissive lanterns), benches, planters, end warning signs, name boards with finials
  - milk churns and a luggage barrow
- **Canopy:** column bases, necking and capitals, cantilever brackets, pierced spandrels, wall flashing, 3 pendant lamps, double-faced clock, hanging "WAY OUT" / "TO PLATFORM 2" signs.
- **Footbridge:** top/bottom chords, stiffeners, cast columns with bases/caps, stringers, handrails, treads with non-slip nosings. Risers fixed (were inverted).
- **Shelter:** fascia, corner posts, skirting, two cast-iron benches, poster board, pendant lamp.

Benches are decorative mesh, so citizens won't sit on them. Base-game benches can be added in the editor for that.

QA fixes found by single-sided renders: inverted canopy/sign/riser faces. Two-sided cards are now 3 mm apart
(`Builder.both`), and vertex merging is off (it collapsed back-to-back faces).

## Budgets (v0.2)

| Mesh | 01 | 02 | Rule |
|---|---|---|---|
| Main | 23 665 | 16 457 | service building, placed rarely (no hard limit) |
| LOD1 | 9 001 (38 %) | 5 275 (32 %) | < 50 % ✓ |
| LOD2 | 237 | 51 | ≤ 500 ✓ |
| Win / LOD1_Win / LOD2_Win | 36 | 36 | 16 windows + 2 fanlights |

Textures: one 4096² atlas (BaseColor, ControlMask, MaskMap, Normal, **Emissive**). LOD1/LOD2 share it via
`settings.json`. Each asset folder carries its own copy (≈14 MB). If both are published in one package, `02` can
share `01`'s textures with `../UK_RuralStation01/...` paths instead.

## Emissive (single-source pipeline)

Only the lamp-lantern glass is emissive (`_Emissive.png`). After import, open the main mesh's Render Prefab →
**Emissive Properties** → Element 0. Set the Purpose to the one base-game platform/street lamps use, so it switches on
at night, with a warm colour (`#FFB860`). The window glow comes from the window sub-mesh rooms, not from this.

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
