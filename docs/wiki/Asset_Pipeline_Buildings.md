# Asset Pipeline: Buildings

- Source: https://cs2.paradoxwikis.com/Asset_Pipeline:_Buildings
- This page was last modified on 30 July 2026, at 07:48.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%E6%B5%81%E7%A8%8B%EF%BC%9A%E5%BB%BA%E7%AD%91)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating buildings. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

# Buildings

Buildings are of course the bread and butter of a city builder. In this guide we separate buildings into three categories:

- Zoned Buildings
- Service Buildings
- Signature Buildings

While the technical pipeline remains identical for all buildings, there are certain differences per building type which will be explained in this guide.

## Asset Design - Buildings

### Zoned Buildings

Zoned Buildings in Cities: Skylines II spawn after the player paints a zonetype on the side of the road. Here's a full list of supported zone types:

| Residential | Commercial | Office | Industrial |
| --- | --- | --- | --- |
| Low Density | Low Density<br>(*incl.* Gas Stations, Motels) | Low Density | Manufacturing<br>(*incl.*<br>Warehouses) |
| Medium Density Row Housing | High Density<br>(*incl.* Hotels) | High Density |  |
| Medium Density |  |  |  |
| High Density |  |  |  |
| Mixed Housing |  |  |  |
| Low Rent Housing |  |  |  |

: *Note: While the above table lists all currently supported zone types, custom zones can be created - and while they can be complex - they can be customized in various ways.*

#### Level Progression of Zoned Buildings

Zoned buildings progress from Level 1 to 5. Building Levels are intended to represent the progression of the building and its occupants. From the lowest to the highest level;

- The building quality improves,
- The upkeep costs get increased,
- The rents get increased,
- The wealth level of occupants (residents or companies) increases.

Base game zoned buildings contain 3 unique meshes for levels 1, 3 and 5, with level 2 and 4 featuring non-visual upgrades. It is possible to create one unique mesh per level and demonstrate level progression visually across all 5 levels.

Below is a list of ways we have differentiated between Building levels:

- Size of the building mesh compared to lot (structure is smaller on lower levels)
- Complexity of shape/topology (simpler on lower levels)
- The amount of floors (lower level building have less floors)
- Decoration amount in windows and window frames (simpler window frames on lower levels)
- Decoration amount in doors and door frames (simpler door frames on lower levels)
- Roof windows or dormers (no roof windows on lower levels)
- Gutters (no gutters on lower levels)
- Chimney cowls (no chimney cowls on lower levels)
- Terraces and porches (no terraces and porches on lower levels)
- Material type and expense in reality (more wood and raw bricks used on lower levels)
- Material cleanliness (less clean on lower levels)

If you re-use a mesh across Building Levels there are other ways to add variation. For example:

- color variations on the roof, walls and other features.
- Re-propping the same mesh with a different set of props and saving as a second version.
- Position and rotation of the mesh on the lot.

[Image:  | file: Assetcreation_Level_Comparison.jpg] — Caption: Level Comparison shows the story progression of buildings as they level up representing higher wealth for the tenants. Story of progression from level 1 being a low wealth, poorly serviced household who as they become wealthier upgrade their homes (L1-L2), demolish and rebuild (L3) and renovate (L4) and demolish and rebuild again (L5) showing an increase in complexity and size as they upgrade. — Image description (added during capture): Grey-shaded renders of one low-density residential lot at building levels 1-5 (labelled LEVEL 1 to LEVEL 5, left to right). Top row: North-American theme, Style 02; bottom row: European theme, Style 01. Each level shows the same lot footprint with the house becoming larger/more detailed as the level rises (red car on each lot for scale). — Image description (added during capture): Grey-shaded renders of one low-density residential lot at building levels 1-5 (labelled LEVEL 1 to LEVEL 5, left to right). Top row: North-American theme, Style 02; bottom row: European theme, Style 01. Each level shows the same lot footprint with the house becoming larger/more detailed as the level rises (red car on each lot for scale).

#### Triangle Counts for Zoned Buildings

There is no hard-limit that the game imposes, though you may find it useful to have an indication of the current triangle counts used in the base game buildings, for a best practice approach for your own meshes.

The table below shows the triangle average of the base game zones and a soft maximum number of triangles.

- **Triangle Average** is showing the average number of triangles in the main meshes of buildings that exist in that zone, excluding any extreme outliers and excluding any sub meshes (like _Win or _Gls etc).
- **The Soft Maximum** is a rounded figure of the highest number of triangles in a single building's main mesh in that zone.

| Zonetype | Triangle Average (excl outliers) | Soft Triangle Maximum |
| --- | --- | --- |
| Low Density Housing | 8000 | 15000 |
| Low Density Business | 〃 | 〃 |
| Low Density Offices | 〃 | 〃 |
| Medium Density Row Housing | 6000 | 14000 |
| Mixed Housing (Excluding Storefront) | 15000 | 28000 |
| Medium Density Housing | 35000 | 75000 |
| High Density Business | 14000 | 30000 |
| High Density Housing | 50000 | 95000 |
| High Density Offices | 40000 | 78000 |
| Specialized Industry Hubs | 20000 | 62000 |
| Industrial Manufacturing | 3000 | 6000 |
| Industrial Warehouses | 〃 | 〃 |
| Industrial Storage | 15000 | 35000 |
| Low Rent Housing | 15000 | 25000 |

: *Note: These numbers are indicative only and do not represent a hard limit, nor do they represent a predetermined target number of triangles for that zone.*

When creating a custom zone type, refer to the base game examples to estimate an appropriate average and soft-maximum triangle count for your buildings. Make sure you produce a wide range of lot sizes to handle all roadside cell variations in depth and width, and provide at least one complete level 1–5 set for every lot size you include. You can add extra level variations once you have a full set.

#### Lot Sizes for Zoned Buildings

Zoned buildings must adhere to minimum and maximum lot sizes.

: *Note: Lot sizes are listed as Width x Depth, where width measures the number of cells wide along a road length and depth measures how many cells deep away from the side of the road.*

- One cell is 8x8m.
- Minimum lot size is 1x2 (8x16m)
- Maximum lot size is 6x6 (48x48m)
- For lot sizes, remember that the zone algorithm always tries to spawn the largest possible lot. It first selects the deepest option, then the widest, from the available choices. For example, if a 4x4 space is available and you provide two 2x2 assets but only one 4x4 asset, the algorithm will still prioritize the 4x4. Keep this in mind when creating zone-type packs, especially if most of your assets use smaller lot sizes.

: *Note: As land value changes during gameplay, the zoning algorithm will adapt by subdividing larger plot areas into smaller lots to account for the higher rent associated with increased land value..*

### Service Buildings

---

Service Buildings are assets that can be placed by players and aim to have a realistic scale. Some Service buildings come with upgrades. There's three types of upgrades in Cities: Skylines II: Operational, Extensions and Sub-Buildings.

#### Size, Scale and Triangle Counts of Service Buildings

The maximum possible lot size in Cities: Skylines II is 1000x1000 cells. When selecting the appropriate lot size for your building, the larger it is, the more difficult it will become to be placed in a variety of circumstances in a city.

If the service building is being made to match a specific zone style, it is recommended to pick a lot size that can seamlessly blend-in with the rest of the zone you wish to support.

For service buildings featuring vehicle bays and garages consider the following:

- You can base your garage door / vehicle bay door dimensions after base game vehicles, but make sure they are still relatively close to the real life dimensions.
  - The minimum width for a vehicle is 3m wide.
  - The maximum height clearance for a vehicle is 4.6m before touching any tram wires.

Helicopter pads have larger “airspace” collision boxes around the pad marker. This is important to consider for service buildings with low building height, as it can block nearby zones from developing.

When it comes to the triangle count, consider how many times your service building can realistically be placed by players. A very small, minimalist fire station can be placed many times and as such, it might be important to optimise its triangle count. A large train station inspired by a historic European station would likely be placed only once, which justifies a higher triangle budget - but it would be appropriate to consider making the building unique.

#### Building Upgrades

Service buildings may feature a building upgrade system introduced with Cities: Skylines II. There are three types of upgrades: Operational, Extensions and Sub-Buildings.

**Operational Upgrades**

They add functional and statistical changes to the building without changing its looks. These can be bandwidth increases for the Radio Mast, exhaust filters installed in a Coal Power Plant, or a dispatch centre built inside the Taxi Depot. Operational upgrades do not require any mesh or texture.

**Extensions**

These are visible upgrades placed directly on the lot of the main asset - instead of outside of the original lot. They usually increase the building’s capacity for vehicles, output, range, or the number of citizens being serviced.

These include, among other things, extension wings for medical facilities and schools providing more patient and student capacity, respectively, garages for various services increasing the size of their service vehicle fleet and additional turbines for power plants increasing their electricity output and fuel consumption.

Extensions have a predetermined, fixed position. Extensions are unique and can only be placed once per asset, occupying that fixed position. Assets can have multiple extensions that can be placed on different positions on the main building. Extensions should be designed to work mutually exclusive of each other. Extensions can delete props from areas on which they are placed. This allows creators to fully prop a main building and players use them without the obligation of using the extensions.

It is currently not possible to have extensions that forbid the placement of another.

**Sub-buildings**

Sub-buildings are separate buildings attached to or placed in a radius around the service building’s existing lot. They can increase, for example, the fuel storage capacity of power plants or add new functionality to a building, such as the Children’s Clinic and playground upgrades for the Elementary School.

Sub-buildings naturally require additional space to be built so it is important to take into consideration the placement of the service building and make sure that there is enough free space around them for those potential sub-buildings added in the future. Sub-buildings can be placed more freely and thus can be created as their own buildings without the limitations of the parent building. (they are not comparable to Sub Buildings in Cities: Skylines). The road side of the Sub-Building is the side that will always face the center of the lot when snapping to the main lot is active.

It is possible to adjust the range inside which sub-buildings can be placed. It is also possible to force sub-buildings to be placed only on the perimeter of the main building (such as Harbor). You can create sub-buildings (and extensions) that might require another sub-building or extension as a requirement. It is possible to create unique sub-buildings, which can be placed only once.

### Signature Buildings

---

If there's a building with stunning details and striking style, don't worry. We've got you covered. All zone types have matching Signature buildings In Cities: Skylines II. Signature buildings are what we can consider 'unique' buildings, featuring a distinct architecture style or a striking design making them stand out from zonable or service buildings. They are intended as anchor points of the city's skyline, giving it a special look.

#### Size, Scale and Triangle Counts of Signature Buildings

Signature buildings can be anything from small diner to large hotel complex, but as long as they have matching zones in the game, they will work as intended. Signature buildings are placed by the player so they don't have the same lot size limitations than the spawning ones. As signature buildings can only be placed once, the triangle soft maximum for them is higher than zoned or service buildings.

#### In-game Features of Signature Buildings

Aside from their artistic significance, signature buildings are still functional assets and they are part of the simulation. Signature buildings in base game do not have any construction costs or upkeep on placement, however this can be adjusted for custom assets by asset creators. Signature buildings can also provide one or multiple effects that can boost a certain function in the city simulation. These effects can be positive or negative, local effects with range or city-wide.

## Asset Pipeline - Buildings

A building asset consists of a main mesh, any sub meshes and LOD meshes.

**Main Mesh**

It consists of the basic architectural elements of the building. It acts as the parent mesh for all of the sub meshes associated with it.<br> **Sub meshes** have to match the position, rotation and name of its parent mesh. Current collection of supported sub meshes and their required suffixes:

- *Windows*: Featuring parallax interior rooms with two versions.
- *Glass*: Clear transparent glass.
- *Grass*: Theme terrain based grass.
- *Water*: Moving water surface, semi transparent.

**LOD (Level of Detail) Meshes**<br> These are lower poly versions of the main mesh. Cities: Skylines II building pipeline requires 2 LODs, varying in complexity and texture size for an efficient rendering performance. These meshes are called:

- *LOD1*: Simplified version of the main mesh, sharing the same texture.
- *LOD2*: Very low poly, baked-in mesh that gets triggered on a far distance.

### Main Mesh

---

#### Overview

Before starting the modelling process, the content creator should:

- Properly research the building and decide which visual features are the most important to model, and/or represent them on the texture.
- Decide on the purpose of the building. A growable building will have lower triangle count maximum compared to a signature asset. If it is a service building, it might require adjustments to allow service vehicles to spawn.
- Decide on the lot size. If it is a growable building it must adhere to minimum and maximum lot sizes.

#### Modelling Conventions

In Cities: Skylines II the amount of modelled details can be higher than in its predecessor without going too far over the top. For example windows should be inset, window frames can be modelled if there are window frames and roof eaves should have interesting details.

Windows, window frames, doors, door handles, rain gutters, chimneys and other details that are related to architectural style of the building should always be modelled, whereas more generic additions like air conditioning units, fire-escapes, ventilation pipes, mailboxes etc. are best made as props.

It is recommended to keep the object pivot at the bottom-center as much as possible. This is for your own convenience, as it mitigates messy situations with sub meshes and extensions later. The asset can be modelled in the center of the scene in both horizontal axes and moved and rotated into its correct place in the Editor or it can be modelled in place. The building's "ground" level is always exactly on 0 on the vertical axis.

: *Note: Rotating your mesh can lead to unintended issues for animations, best practice is to have the rotation of your mesh correct on import.*

The game will add a foundation below ground based on the vertices and edges intersecting the terrain at y=0. If your asset features a visible underground section, it is recommended not to leave any edge at 0, but they should be moved above or under 0 to prevent foundation generation. Modelling downward facing polygons at y=0 cancel the generation of the automatic foundation.

#### Tips on Optimisation

Optimizing your model is still best practice. We recommend using normal mapping for details that are less than 5cm in depth (on average - some exceptions would be considered acceptable).

The "5cm" is not a hard rule. Depending on the size of the building and complexity, you might find yourself in a situation where optimisation will be necessary even for details larger than 5cm. This will be the part where as an asset creator you will have to prioritize the importance of the visual identity of the building vs. the costs of labour and topology for performance impact.

To keep less labour intensive during the production of the asset, below is the recommended list of areas you can optimize on the model:

[Image:  | file: Assetcreation_Modeling_Detailing.png] — Caption: Example of modelling architectural detail — Image description (added during capture): Wireframe-over-shaded close-up of a building gable: ornamental details (scroll carvings, window shutters, balcony railing) are modelled as separate geometry on top of the main facade mesh. — Image description (added during capture): Wireframe-over-shaded close-up of a building gable: ornamental details (scroll carvings, window shutters, balcony railing) are modelled as separate geometry on top of the main facade mesh.

[Image:  | file: Assetcreation_Example_Normals.png] — Caption: Example of normal mapping details onto modelled details. — Image description (added during capture): Side-by-side of a lion statue prop on a pedestal: left half shows the shaded mesh with wireframe, right half shows the same model with its tangent-space normal map (blue/purple) applied. — Image description (added during capture): Side-by-side of a lion statue prop on a pedestal: left half shows the shaded mesh with wireframe, right half shows the same model with its tangent-space normal map (blue/purple) applied.

- You can intersect meshes without creating additional topology. An example would be a steel beam being connected to a façade. You can just move the beam further inside the model instead of joining two topologies together.
- A door handle will be around 5cm extruded from a door surface and therefore should be modelled. Any other detail such as keyhole should be on the normal map if they are to be featured.
- The panels of a door may be 5cm deep, therefore they would be modelled, if however they are less than 5cm then a normal map may suffice.
- The average door frame could be 5cm (compared to the window glass surface) and would be modelled.
- The ridges in an architectural cornice may be less than 5cm and would therefore be normally mapped on a single face, rather than modelled.
- The silhouette should be taken into account when considering detail - most details under 5cm depth do not change the silhouette of the model. If you would notice a distinct change in the silhouette then the detail should be modelled.
- Exceptions may include thin fencing - where you may alpha map the majority of the fence and model only the support framework to create visual depth.
- Things like ornamented façade details (like carved motifs or statuettes) can use a combination of modelling and normal mapping techniques to convey the details.
- For buildings that have a lot of window frames, you can intersect frames into each other to conserve triangles.
- Angle based auto-smooth is a great tool to take advantage of in any modelling software, it can allow you to model curved objects at lower costs of triangle count. You should aim for at least 60 degrees of auto smoothing, helping you to optimize curved details such as rain gutters, circular door handles or columns.
- Any detail that can be a prop, should be considered as a prop. While you can make your own, the game provides a wide range of props which you can use as well.

#### UV Mapping of Main Mesh

[Image:  | file: Assetcreation_Example_Main_Mesh_UV_Mapping.png] — Caption: Example of UV Mapping. — Image description (added during capture): Left: UV layout of a house's main mesh (UV islands shown in red/grey, packed into the 0-1 square without overlaps, using most of the space). Right: the corresponding 3D house model with its edges highlighted in orange. — Image description (added during capture): Left: UV layout of a house's main mesh (UV islands shown in red/grey, packed into the 0-1 square without overlaps, using most of the space). Right: the corresponding 3D house model with its edges highlighted in orange.

- UV range has to be between 0 and 1 and spacing between UV islands should be large enough to avoid issues with mipmapping.
- The space needs to be even larger on the islands where mirrored UV's are used.
- Overlapping UV maps should be used whenever it is possible to save texture space. UV maps should be always laid out so that different materials are separated with empty space to avoid any bleed across UV islands. It is recommended to cluster similarly colored materials together to prevent bleeding between very dark and very light materials. If the contrast of color is too large, it is best to increase the space between two islands to prevent bleeding. Depending on your texture workflow, you can stack uv islands which should help keeping a higher texel density across the board, provided that textures do not feature any repetitive visual elements.

#### Naming Convention for Main Mesh

- It is important to name your main mesh clearly, as it will be the bases for naming materials, textures and sub meshes.
- Mesh object names in the 3D software must be identical with the filename.
- *Mesh names and suffixes are case sensitive.*

|  | **Filename** | **Mesh Object** |
| --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset |

### Sub Meshes

---

[Image:  | file: Assetcreation_Sub_Mesh_Window_Example.png] — Caption: Window sub mesh modelling — Image description (added during capture): Six facade examples with window sub-mesh polygons in yellow (legend: yellow = Window sub-mesh Polygon). Top row (red X = wrong): one continuous window polygon spanning several window openings including the wall between them. Middle row (green tick = correct): each window opening has its own polygon. Bottom-left (green tick = correct): polygon covers a single window including its frame bars. Bottom-right (red X = wrong): window split into several separate small polygons per pane. — Image description (added during capture): Six facade examples with window sub-mesh polygons in yellow (legend: yellow = Window sub-mesh Polygon). Top row (red X = wrong): one continuous window polygon spanning several window openings including the wall between them. Middle row (green tick = correct): each window opening has its own polygon. Bottom-left (green tick = correct): polygon covers a single window including its frame bars. Bottom-right (red X = wrong): window split into several separate small polygons per pane.

Windows, glass surfaces, terrain and water surfaces that use special shaders in the game need to be modelled, UV-mapped and exported separately with an identical pivot to the main mesh. UV-mapping in most of the sub meshes can be done via auto UV-map on the modelling software of choice, with minimum amount of distortion. In some cases -such as windows- the orientation of UV islands matter. Sub meshes rely on shaders so there is no need for asset creators to create additional sets of textures for sub meshes.

Sub meshes in Cities: Skylines are not comparable to "sub-meshes" in Cities: Skylines.

##### Windows Sub Meshes

There are currently two window sub mesh variants and shaders, offering parallax based interior/room generation:

- Windows with opaque windows with interior map) =_Win
- Windows with opaque milk windows with blurred interior map) =_Wim

: *Note: While technically recognized by the game, the _Wim sub mesh parallax interior is currently identical to _Win.*

Cities: Skylines II references the UV Map of windows sub meshes to generate parallax rooms as well as night lighting. The mapping and the distribution of windows directly influences the shader.

The game currently supports 25 variations of rooms per UV Map. These rooms can feature different curtain types and alignments as well as light on/off states that are randomized based on building occupancy (except 2 variations that are simply on/off all times). Parallax interiors are assigned based on checksum on mesh names. The editor will assign different interiors based on the following words if they are included in your mesh name:

- Industrial
- Office
- ResidentialHigh
- ResidentialLow
- CommercialHigh
- CommercialLow

If the mesh name is custom, it will be using an office variant.

**Modelling Windows Sub Meshes**<br> The process of modelling windows is relatively straightforward:

- Windows that use the interior mapping shader should be modelled separately from the main mesh.
- Don't use a single polygon behind several windows, Separate them as shown to the right. A single polygon behind a window that has several frames is okay.
- Make sure the window sub mesh is properly aligned with the window frames on the main mesh. You can use snapping options in the 3D software of your choice to align edges of the window faces to the frames. Alternatively, you can scale up windows a little to ensure windows sub mesh is well covering the empty space right behind the frames.

**UV Mapping of Windows Sub Meshes**<br>

[Image:  | file: Assetcreation_Window_Illumination_Room_Map_Reference.png] — Caption: Window's Illumination and Rooms Map Reference Image - Click to open the full image — Image description (added during capture): Reference texture: a 5x5 grid of 25 square cells, each filled with a flat grey value and a pattern of small arrows pointing up (showing UV 'up'). Value goes from white (top-left cell, labelled ALWAYS ON) through progressively darker greys to black (bottom-right cell). Each cell has a small red label in its top-left corner (ALWAYS ON, ROOM 01, ROOM 02, ... in reading order, left to right, top to bottom). In the companion UV example image the left edge is marked 1.0 at the top, then 0.8, 0.6, 0.4, 0.2 for successive rows. — Image description (added during capture): Reference texture: a 5x5 grid of 25 square cells, each filled with a flat grey value and a pattern of small arrows pointing up (showing UV 'up'). Value goes from white (top-left cell, labelled ALWAYS ON) through progressively darker greys to black (bottom-right cell). Each cell has a small red label in its top-left corner (ALWAYS ON, ROOM 01, ROOM 02, ... in reading order, left to right, top to bottom). In the companion UV example image the left edge is marked 1.0 at the top, then 0.8, 0.6, 0.4, 0.2 for successive rows.

In order to make UV mapping convenient for asset creators, we provide a reference texture which will help you with windows UV mapping. While the game does not directly use this reference texture, it calculates night time illumination and interior room generation based on the location of UV islands on the UV coordinates.

There are 25 different color values in the texture:

- Always on = When building is functional, these windows will always be lit at night
- Room 01-23 = When the building is functional, these windows will get randomized if they are lit or not at night.
- Always off = These windows will never be lit, even when the building is functional.

Asset creators can control the interior parallax "rooms" in the asset by UV-mapping different windows to different color value areas on the reference texture. Window UV's should always be placed logically to give the impression of rooms inside the asset.

**UV Mapping Guidelines for Windows Sub Meshes**<br>

[Image:  | file: Assetcreation_Example_Window_UV_Mapping.png] — Caption: Example showing all windows of the building mapped to different coordinates on the Window's Illumination and Rooms Map Reference Image, with no overlaps and correctly orientated. — Image description (added during capture): Left: the room-map reference texture (5x5 cells: ALWAYS ON, ROOM 01, ROOM 02, ...; values 1.0 at the top fading toward 0 at the bottom) with the building's window UV islands (tan rectangles) placed inside the cells, several windows per cell, none overlapping, all oriented upright; the bottom-right cell is densely packed with many small windows. Right: the resulting multi-storey building with windows lit at night, varied per room. — Image description (added during capture): Left: the room-map reference texture (5x5 cells: ALWAYS ON, ROOM 01, ROOM 02, ...; values 1.0 at the top fading toward 0 at the bottom) with the building's window UV islands (tan rectangles) placed inside the cells, several windows per cell, none overlapping, all oriented upright; the bottom-right cell is densely packed with many small windows. Right: the resulting multi-storey building with windows lit at night, varied per room.

- Asset UV's should always use as many rooms as logically possible to give more variation and control over the asset.
- UV islands can be placed over the red marker text in the reference texture.
- The UV island orientation of windows needs to always match the world orientation of the corresponding polygon where the top edge of the window polygon is up in UV space.
- Overlapping UV's for windows are forbidden.
- Size of the window UV islands doesn't matter (but using maximum space available is still recommended).
- UV island correct aspect ratio should be respected - do not squish or stretch your windows, but scale them down if necessary.

When the building is imported to the game, the final room layout will be created using this UV mapping as a starting point. If two windows that are in close logical proximity to each other in 3D space, and are mapped to the same room on the reference texture the game will calculate them as looking into the same single interior space.

**Naming Convention for Windows Sub Meshes**<br>

- Windows sub meshes need to be named after the main mesh and they need to have a suffix designating their shaders.
- *Mesh names and suffixes are case sensitive.*

|  | **Filename** | **Mesh Object** |
| --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset |
| **Windows sub mesh** <br>*standard windows with interior* | ExampleAsset_Win.fbx | ExampleAsset_Win |
| **Windows sub mesh**<br>*milky windows with interior* | ExampleAsset_Wim.fbx | ExampleAsset_Wim |

##### Glass Sub Mesh

---

Glass Shader is used to imitate glass surfaces. Similar to window parallax, it is handled by the game and the asset creator doesn't need to provide any texture.

**Modelling & UV Mapping Guidelines for Glass Sub Mesh**<br>

- Glass sub meshes should be modelled separately from the main mesh.
- Best practice for modelling glass would be to add some thickness - in other words, avoid using single planes for glass sub meshes. The glass shader is intended to be single sided and will not render on back faces.
- As for the UV mapping, glass sub mesh can be auto UV mapped. The current shader features some smears and dirt on the glass; if you have a large glass canopy made of out polygons, it is recommended to UV map manually instead.
- Overlapping UV islands is forbidden.

**Naming Convention for Glass Sub Mesh**<br>

- Glass sub mesh needs to be named after the main mesh and it needs to have a suffix designating its shader.
- *Mesh names and suffixes are case sensitive.*

|  | **Filename** | **Mesh Object** |
| --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset |
| **Glass Sub mesh** | ExampleAsset_Gls.fbx | ExampleAsset_Gls |

##### Grass Sub Mesh

---

[Image: AssetPipeline CastleGrass.jpg | file: AssetPipeline_CastleGrass.jpg] — Caption: 

Grass shader is available for buildings and props to use terrain texture on buildings and props. The sub mesh acts like a continuation of the terrain texture. The mesh will sample the terrain texture on the terrain below it and project it up onto the surface of the sub mesh.

**Modelling & UV Mapping Guidelines for Grass Sub Mesh**<br>

- UV unwrap with minimal distortion.
- Overlapping UV islands is forbidden.
- Auto UV unwrap can be used, as this shader is projecting the terrain texture.

**Naming Convention for Grass Sub Mesh**<br>

- Grass sub mesh needs to be named after the main mesh and it needs to have a suffix designating its shader.
- *Mesh names and suffixes are case sensitive.*

|  | **Filename** | **Mesh Object** |
| --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset |
| **Grass Sub mesh** | ExampleAsset_Gra.fbx | ExampleAsset_Gra |

##### Water Sub Mesh

---

[Image: AssetPipeline Pool.jpg | file: AssetPipeline_Pool.jpg] — Caption: 

The water shader is used to create pools or fountains. The shader is semi-transparent, and has a loop animation to mimic the water surface.

**Modelling & UV Mapping Guidelines for Water Sub Mesh**<br>

- UV unwrap with minimal distortion.
- Overlapping UV islands is forbidden.
- Consider maximizing the UV space as the scale of the water texture depends on the size of the UV islands.
- If you have a polygonal surface for water, consider manual UV unwrapping instead and do not split the uv topology.
- As this is a semi-transparent shader, you must model any surface on the main mesh which will be rendered under this sub mesh.

: *Note: If the water sub mesh is enclosed with another sub mesh using the glass shader, water will not be rendered.*

**Naming Convention for Water Sub Mesh**<br>

- Water sub mesh needs to be named after the main mesh and it needs to have a suffix designating its shader.
- *Mesh names and suffixes are case sensitive.*

|  | **Filename** | **Mesh Object** |
| --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset |
| **Water Sub mesh** | ExampleAsset_Wat.fbx | ExampleAsset_Wat |

### Textures

---

Buildings in Cities: Skylines II uses a variation of the standard PBR pipeline (with metallic/glossiness), with custom additions in order to cover the game’s special needs.

In order to create a building for Cities: Skylines II, you need to produce the following texture types and import into the game:

> BaseColor,<br> ControlMask,<br> MaskMap,<br> Normal,<br> Emissive.<br>

- The resolution of textures should be no more than 4096x4096 pixels, and no less than 512x512 pixels. Resolutions need to be powers of 2.
  - 512 x 512
  - 1024 x 1024
  - 2048 x 2048
  - 4096 x 4096
- All textures must be .png and having identical resolutions.
- The game uses virtual texturing and will automatically downsize texture resolution based on the user's settings.
- If you have multiple buildings which can share components and building elements, you can texture them together with a single set of textures. This is called texture sharing and how to import assets sharing textures is explained in the Importing section.
  - Texture sharing works at its most optimised when textures are shared across assets that will generally be in view of the camera together and therefore rendered at the same time. A good example of this is a service building and its upgrades sharing textures as they are usually placed within close proximity to each other.
- SnowRemove (alpha channel on ControlMask) will be used to control snow accumulation on the surface of the asset. Mapping UV islands to distinguish between snow and SnowRemove should be considered. SnowRemove should be applied to surfaces like terraces, stairs and balconies and any areas that have roofing over them. Applying SnowRemove to a UV island 'removes' or forbids snow accumulation. <br> *Note: SnowRemove is not yet implemented, so any use of the SnowRemove channel is for futureproofing your asset.*
- The art for the Base Game is specifically a "clean" visual style, with minimal grunge or aging effects.
- You can of course add weather and grunge/dirt to your custom assets. Make sure to consider the amount of grunge and aging, and that they will not cause repetitive patterns on the textures, especially on rooftops and walls.

Depending on what software you use, you can create your own textures with the following channel structure to support building creation:

**BaseColor**

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | BaseColor Diffuse Map | The basic diffuse map for your mesh. |
| Alpha | Opacity | Defines which parts of the texture are alpha clipped. White is fully visible and Black is transparent. The alpha clip threshold is at 50% Black. It either renders as opaque or fully transparent. |

Naming Convention:

: ExampleAsset_BaseColor.png

---

**ControlMask**

| Channel | Channel Name | Description |
| --- | --- | --- |
| R | Color mask 1 | Color masks come in sets of 3 and are used together. Each color mask should be mapped mutually exclusive to other color masks. Black through to White applies the selected colors to the diffuse map using multiply blending. Black is no color, and White is full color. Where each color mask is applied to your asset, the game will use it to assign one of the 3 color variations once imported.<br> *See also: [Assets: Setting Up Color Variations](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Color_Variations)* |
| G | Color mask 2 | 〃 |
| B | Color mask 3 | 〃 |
| Alpha | Snow Remove | Specifies on the mesh where automatically generated snow is removed. White is no snow, Black is full snow. *Note: SnowRemove is not yet implemented, so any use of the SnowRemove channel is for futureproofing your asset.* |

Naming Convention:

: ExampleAsset_ControlMask.png

---

**MaskMap**

| Channel | Channel Name | Description |
| --- | --- | --- |
| R | Metallic | Defines how metallic the diffuse renders in the game. White is full metallic, Black is not metallic at all. |
| G | Coat | Applies an extra shine, or glossy coat to the diffuse on top of the standard glossiness. White is a full coat, Black is no coat. |
| B | Default Black | This channel is not currently used and should remain Black. |
| Alpha | Glossiness | Defines the glossiness of the diffuse. White is very glossy, Black is not glossy at all. In the standard PBR workflow, glossiness is the inverse of roughness. |

Naming Convention:

: ExampleAsset_MaskMap.png

---

**Normal**

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | Normal Map | Your normal map uses OpenGL. Normal maps are used to visually add depth to the diffuse textures. |

Naming Convention:

: ExampleAsset_Normal.png

---

**Emissive**<br> The game supports two, mutually exclusive Emissive art pipelines, creators should choose the most appropriate for their asset:

- Single Emissive sources
- Multiple Emissive sources

*Single Emissive* This is where the game expects a single controllable emissive source, which can select a single purpose from a range of different uses. The most common use being ‘decorative light’.

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | Emissive Map | Applies an emissive effect to the building, color and brightness is set through the RGB values on this map. |

Naming Convention:

: ExampleAsset_Emissive.png

---

*Multiple Emissive* This is where the game allows advanced control over multiple emissive sources. This is made functional with the combined use of Emissive textures and Emissive ID textures.

: *Note: When UV mapping the Multiple Emissive textures, there can be a maximum of 4 lights per triangles, or triangle neighbours if the vertices are shared across multiple triangles that get light contribution so be cautious when authoring emissive or tessellate the model accordingly. As a rule of thumb, more than 4 lights on any one UV island will likely cause problems.*

An Emissive texture and Emissive ID texture work together as a pair, where the game can recognize up to 4 pairs of Emissive and Emissive ID textures. The textures are named and paired as follows:

| Emissive Texture | Emissive ID Texture |
| --- | --- |
| ExampleAsset_Emissive0.png | ExampleAsset_EmissiveID0.png |
| ExampleAsset_Emissive1.png | ExampleAsset_EmissiveID1.png |
| ExampleAsset_Emissive2.png | ExampleAsset_EmissiveID2.png |
| ExampleAsset_Emissive3.png | ExampleAsset_EmissiveID3.png |

Emissive Textures work the same way as the Single Emissive texture:

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | Emissive Map | Applies an emissive effect to the building, color and brightness is set through the RGB values on this map. |

Emissive ID Textures are used to encode a light ID from 1 to 255. For convenience, you can choose whatever value you wish, for example every tenth, so that you can tell them apart more easily. Using two values that are right next to each other is not recommended since they seem to become merged into one in some cases. 0 is always no light.

| Channel | Channel Name | Description |
| --- | --- | --- |
| Grayscale | Emissive ID Map | Pixel-perfect masking of different light sources, or light IDs. If a pixel is set to 10 it will be assigned a light ID different to a pixel set to 20. By assigning pixels that are the same coordinates to the Emissive texture the same gray value on the Texture ID will result in the game treating those pixels as the same light source, and therefore control the emissive of those pixels together. |

: *Note:* If multiple lights overlap the same pixel areas, then another emissive map is needed, up to 4 maps. Even when using a single map, the maximum of 4 lights per triangle applies. Emissive Textures may use infinite dilation, but Emissive ID textures must not, and must be pixel-perfect, no anti-aliasing or blending to 0.

### LOD Meshes

---

LOD meshes are lower poly representations of the original mesh topology. They are triggered when the camera moves away from the building location. The threshold to trigger LOD2 meshes depends on the user graphics settings, size of the mesh and the size of the lot.

**LOD1 Mesh and Textures**<br>

---

LOD1 is the intermediate LOD between main mesh and far LOD2. This is usually the mesh which most of the players will see from the usual distance city-builder games are being played. Because of this, it should be made out of main mesh, however it should feature less details and mesh complexity.

- The triangle count should be less than 50% of the main mesh’s triangle count.
- Small mesh features such as door handles, ornaments, rooftop details, pipes, rain gutters can be manually removed from LOD1 mesh.
- Window and door frames should be simplified while retaining the overall topology.
- For a quick result, you can use a decimate modifier of the 3D software of your choice and reduce the polycount via the software algorithm.

: *Note: If you are using any modifier to simplify your main mesh, make sure the UV mapping is not being severely altered in the process. Be sure to keep as much of the original silhouette as possible to avoid popping as the LOD level changes.*

- LOD1 Mesh shares textures with the main mesh.
- LOD1 main mesh requires LOD1 sub meshes as well. The process explained above applies to sub meshes except windows sub meshes.
- UV mapping of windows sub meshes defines parallax shader features, so you should avoid simplifying the topology.

: *Note: When simplifying the main mesh into LOD1, take care around the areas the _Win sub mesh should appear, you should avoid topology that could create gaps or otherwise cover up the sub mesh.*

: *See also: [Texturing Sharing](https://cs2.paradoxwikis.com/Assets:_Texture_Sharing)*

**LOD2 Mesh and Textures**<br>

---

LOD2, is the far LOD. It gets triggered when the distance between camera and building is very high, and just rendering its silhouette is enough. As a result, the triangle count for LOD2 meshes are very low, and they require a separate custom mesh and textures, which can be baked-in.

- The LOD2 version of the main mesh should just factor in the basic silhouette of the building as a whole.
- Triangle counts for LOD2 meshes are very low. For buildings, it should not exceed a maximum of 500 triangles.
- Minimum texture resolution for LOD2 is 512x512px. Any lower texture resolution is not supported.
- Maximum texture resolution for LOD2 is 1024x1024px.
- Alternatively, LOD2 mesh can share textures with main mesh, provided that your LOD2 UV layout is compatible with your main mesh texture, and you can reduce the triangle count below 500.
- If your asset features grass or water sub meshes, you can add a low-poly version of these sub meshes as it is supported.
- For the window sub meshes, it is acceptable to use a LOD2_Win sub mesh that is virtually the same as the main window sub mesh, as this allows you to have night time lighting on windows on the LOD2 zoom level.

: While the triangle count of window sub meshes is usually relatively high, this is allowed as long as you have optimized your baked LOD2 mesh as much as possible, and only include polygons/windows on LOD2_Win that would actually be visible at distance.

: The polygons for the window sub mesh should sit floating above the baked LOD2 mesh, so they are not hidden by the simplified geometry of LOD2.

: LOD2 window meshes should have the exact same UV mapping as the main window sub mesh.

- Creating the LOD2 version for these sub meshes depends on the visual identity of the building and use of the sub meshes. For some buildings it might be logical to ignore a small glass railing or strip of grass. The performance impact of sub meshes should be considered when deciding on their inclusion for LOD2, for example: removing the geometry representing the glass surface, and baking it down using a color similar to the tint of the glass would be appropriate.

<br>

### Mesh and Texture Export

---

- Main mesh must have one material assigned, having identical name as the mesh object/filename. Only one material per main mesh is supported.
- Sub meshes such as windows, grass and glass must **NOT** have any material assigned.
- If your software doesn't allow the same name instance, then apply "_Mtl" at the end of the material name.
- Export main and sub meshes as 2018 version .fbx format.
- *Mesh names and suffixes are case sensitive.*

#### Example Export

An asset named 'ExampleAsset' featuring 1 window type, a glass, grass and water sub mesh. LOD1 is sharing textures with the main mesh and LOD2 is low poly mesh with baked custom textures. The naming convention and final export configuration would be the following:

**Main Mesh**

|  | Filename | Mesh Object | Material Name |
| --- | --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset | ExampleAsset *or*<br>ExampleAsset_Mtl |
| **Windows Sub mesh** | ExampleAsset_Win.fbx | ExampleAsset_Win | no material on export |
| **Glass Sub mesh** | ExampleAsset_Gls.fbx | ExampleAsset_Gls | no material on export |
| **Grass Sub mesh** | ExampleAsset_Gra.fbx | ExampleAsset_Gra | no material on export |
| **Water Sub mesh** | ExampleAsset_Wat.fbx | ExampleAsset_Wat | no material on export |

**LOD Meshes**

|  | Filename | Mesh Object | Material Name |
| --- | --- | --- | --- |
| **LOD Meshes** | ExampleAsset_LOD1.fbx | ExampleAsset_LOD1 | ExampleAsset_LOD1 *or*<br>ExampleAsset_LOD1_Mtl |
| 〃 | ExampleAsset_LOD2.fbx | ExampleAsset_LOD2 | ExampleAsset_LOD2 *or*<br>ExampleAsset_LOD2_Mtl |
| **Windows Sub meshes** | ExampleAsset_LOD1_Win.fbx | ExampleAsset_LOD1_Win | no material on export |
| 〃 | ExampleAsset_LOD2_Win.fbx | ExampleAsset_LOD2_Win | no material on export |
| **Glass Sub meshes** | ExampleAsset_LOD1_Gls.fbx | ExampleAsset_LOD1_Gls | no material on export |
| 〃 | ExampleAsset_LOD2_Win.fbx | ExampleAsset_LOD2_Win | no material on export |
| **Grass Sub meshes** | ExampleAsset_LOD1_Gra.fbx | ExampleAsset_LOD1_Gra | no material on export |
| 〃 | ExampleAsset_LOD2_Gra.fbx | ExampleAsset_LOD2_Gra | no material on export |
| **Water Sub meshes** | ExampleAsset_LOD1_Wat.fbx | ExampleAsset_LOD1_Wat | no material on export |
| 〃 | ExampleAsset_LOD2_Wat.fbx | ExampleAsset_LOD2_Wat | no material on export |

**Textures**

| **Mesh** | **ExampleAsset.fbx** | **ExampleAsset_LOD1.fbx** | **ExampleAsset_LOD2.fbx** |
| --- | --- | --- | --- |
| **Texture Set** | ExampleAsset_BaseColor.png<br>ExampleAsset_ControlMask.png<br>ExampleAsset_MaskMap.png<br>ExampleAsset_Normal.png<br>ExampleAsset_Emissive.png<br>or<br>ExampleAsset_Emissive0.png & ExampleAsset_EmissiveID0.png | texture share with main mesh | ExampleAsset_LOD2_BaseColor.png<br>ExampleAsset_LOD2_ControlMask.png<br>ExampleAsset_LOD2_MaskMap.png<br>ExampleAsset_LOD2_Normal.png<br>ExampleAsset_LOD2_Emissive.png<br>or<br>ExampleAsset_LOD2_Emissive0.png & ExampleAsset_LOD2_EmissiveID0.png |

<br>

---

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

: *See also: [Assets: Importing](https://cs2.paradoxwikis.com/Assets:_Importing)*
