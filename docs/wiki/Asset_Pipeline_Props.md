# Asset Pipeline: Props

- Source: https://cs2.paradoxwikis.com/Asset_Pipeline:_Props
- This page was last modified on 30 July 2026, at 07:50.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%E6%B5%81%E7%A8%8B%EF%BC%9A%E9%81%93%E5%85%B7)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating props. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

# Props

Cities: Skylines II supports a wide range of uses for props, offering several improvements over its predecessor. The improved texture pipeline, prop randomization and probability options, and the ability to create prop sets and styles all make props more flexible - both for detailing buildings and for creating your own custom props.

Props are ideal for using multiple times on the same asset or across several assets, especially when the prop has a higher density of detail within a smaller 3D space. They can be used in-game by players to beautifully detail their cities, or they can be used by asset creators to decorate buildings and parks. In fact, you can even prop a prop! Aside from cosmetic utility, there are also functional props that can change state by the simulation, or can be interacted with by citizens.

Props can be generally divided into two major categories; dynamic and static props. A prop is technically considered a ‘sub object’, both terms are interchangeable.

## Asset Design

[Image: AssetPipeline Props.jpg | file: AssetPipeline_Props.jpg] — Caption: 

### Static Props

Static Props are usually non-functional, decorative props that can be in various sizes, can be placed by the player in-game or used in the editor only. Industrial props such as smokestacks, toolsheds, barrels, nature props such as boulders, residential props and TV Antennas are considered as static props.

### Dynamic Props

These are props that are interacting with the simulation. Props such as benches which are used by citizens, traffic lights and railway barriers, any prop that gets spawned due to weather changes, brand or advertisement props that can change based on company occupancy of a building, are all considered dynamic props.

### Size, Scale and Triangle Counts for Props

- Props can be virtually any size. Unlike buildings, props don’t have lot size parameters as they are considered ‘sub objects’. Instead a prop uses its mesh boundary information to determine when it is rendered and its collision.
- Scale of props should be 1:1. This especially applies for props that can be interacted with citizens, such as benches, tables, chairs or props and they can be used as part of an activity.
- Triangle count can vary based on the size and utility of the prop. The common sense approach applies here; you should model only what is logical to model.

## Asset Pipeline

A prop asset consists of a main mesh, any sub meshes and LOD meshes.

**Main Mesh** It consists of the basic visual elements of the prop. It acts as the parent mesh for all of the sub meshes associated with it.<br> **Sub meshes** have to match the position, rotation and name of its parent mesh. Current collection of supported sub meshes and their required suffixes:

- *Windows*: Featuring parallax interior rooms with two versions.
- *Glass*: Clear transparent glass.
- *Grass*: Theme terrain based grass.
- *Water*: Moving water surface, semi transparent.

**LOD (Level of Detail) Meshes** These are lower poly versions of the main mesh. Cities: Skylines II props pipeline can have up to 2 LODs, varying in complexity and texture size for an efficient rendering performance. These meshes are called:

- *LOD1*: Simplified version of the main mesh, sharing the same texture.
- *LOD2*: Very low poly, baked-in mesh that gets triggered on a far distance.

Props must have LOD1, but LOD2 is optional and should be included depending on the size of the prop, and the expectation on whether it remains visible as your camera moves further away. If no LOD2 is provided, the prop will disappear at distance.

### Main Mesh

---

#### Overview

Before starting the modelling process, the content creator should:

- Assess the visual properties of the prop and decide which visual features are the most important to model, and/or represent them on the texture.
- Decide on the purpose of the prop. A static prop can be considered relatively simple to make, whereas a dynamic prop such as a traffic light, railway barrier or a clock will require additional, dedicated walkthroughs on extra pipeline information. This additional information will be added to the wiki later.
- Make sure the scale and dimensions of the props are 1:1.

#### Modelling Conventions

Props are as important as building modelisation - they assist the visual representation and identity of a building, creating its story. In Cities: Skylines II the amount of modelled details can be higher than in its predecessor without going too far over the top. Building windows for instance should be inset, window frames can be modelled if there are window frames and roof eaves should have interesting details. The same approach to level of detail also applies for props.

- Object pivot is important to establish properly. The pivot location determines how the prop is placed, whether on the terrain or on buildings and other props in the editor.
  - The purpose of the prop dictates the pivot. A prop that is supposed to be used on uneven terrain should not have its pivot right at the bottom of the mesh, otherwise it may float. A prop that is expected to snap walls, should have some offset to ensure the snapping side is not floating over the wall, and the pivot should be at the point where the wall connection is made.
    - The rotation of the prop is based on the pivot, just like buildings.
- Foundations are generated for props if they are used independently or placed freely on the lot terrain. Foundations will disable if the prop is parented to a building mesh.
- It is recommended to keep the topology as clean as possible and avoid any ghost vertices. This is important for props that can be snapped to each other just as ducts, vents and wall props.

: *Note: Rotating your mesh can lead to unintended issues for animations, best practice is to have the rotation of your mesh correct on import.*

#### Tips on Optimisation

While props can be great for a lot of detail in a small space, optimizing your model is still best practice. We recommend using normal mapping for details that are less than 5cm in depth (on average - some exceptions would be considered acceptable).

The "5cm" is not a hard rule. Depending on the size of the props and complexity, you might find yourself in a situation where optimisation will be necessary even for details larger than 5cm. This will be the part where as an asset creator you will have to prioritize the importance of the visual identity of the prop vs. the costs of labour and topology for performance impact. This is especially the case for props which the player is expected to investigate up close or first person level - you might want to create a table prop or an historical artefact with more details because they represent a higher visual value from the player’s perspective.

To keep less labour intensive during the production of the asset, below is the recommended list of areas you can optimize on the model:

[Image:  | file: Assetcreation_Modeling_Detailing.png] — Caption: Example of modelling architectural detail — Image description (added during capture): Wireframe-over-shaded close-up of a building gable: ornamental details (scroll carvings, window shutters, balcony railing) are modelled as separate geometry on top of the main facade mesh. — Image description (added during capture): Wireframe-over-shaded close-up of a building gable: ornamental details (scroll carvings, window shutters, balcony railing) are modelled as separate geometry on top of the main facade mesh.

[Image:  | file: Assetcreation_Example_Normals.png] — Caption: Example of normal mapping details onto modelled details. — Image description (added during capture): Side-by-side of a lion statue prop on a pedestal: left half shows the shaded mesh with wireframe, right half shows the same model with its tangent-space normal map (blue/purple) applied. — Image description (added during capture): Side-by-side of a lion statue prop on a pedestal: left half shows the shaded mesh with wireframe, right half shows the same model with its tangent-space normal map (blue/purple) applied.

- You can intersect meshes without creating additional topology. An example would be a steel beam being connected to a façade. You can just move the beam further inside the model instead of joining two topologies together.
- A door handle will be around 5cm extruded from a door surface and therefore should be modelled. Any other detail such as keyhole should be on the normal map if they are to be featured.
- The panels of a door may be 5cm deep, therefore they would be modelled, if however they are less than 5cm then a normal map may suffice.
- The average door frame could be 5cm (compared to the window glass surface) and would be modelled.
- The silhouette should be taken into account when considering detail - most details under 5cm depth do not change the silhouette of the model. If you would notice a distinct change in the silhouette then the detail should be modelled.
- Exceptions may include thin fencing - where you may alpha map the majority of the fence and model only the support framework to create visual depth.
- Things like ornamented façade details (like carved motifs or statuettes) can use a combination of modelling and normal mapping techniques to convey the details.
- Angle based auto-smooth is a great tool to take advantage of in any modelling software, it can allow you to model curved objects at lower costs of triangle count. You should aim for at least 60 degrees of auto smoothing, helping you to optimize curved details such as rain gutters, circular door handles or columns.
- Props with animations should be modeled with industry standard rigging standards in mind. Animated bodies such as clock handles, sails should not be welded with the static part of the mesh.

#### UV Mapping of Main Mesh

[Image:  | file: Assetcreation_Example_Main_Mesh_UV_Mapping.png] — Caption: Example of UV Mapping. — Image description (added during capture): Left: UV layout of a house's main mesh (UV islands shown in red/grey, packed into the 0-1 square without overlaps, using most of the space). Right: the corresponding 3D house model with its edges highlighted in orange. — Image description (added during capture): Left: UV layout of a house's main mesh (UV islands shown in red/grey, packed into the 0-1 square without overlaps, using most of the space). Right: the corresponding 3D house model with its edges highlighted in orange.

- UV range has to be between 0 and 1 and spacing between UV islands should be large enough to avoid issues with mipmapping.
- The space needs to be even larger on the islands where mirrored UV's are used.
- Overlapping UV maps should be used whenever it is possible to save texture space. UV maps should be always laid out so that different materials are separated with empty space to avoid any bleed across UV islands. It is recommended to cluster similarly colored materials together to prevent bleeding between very dark and very light materials. If the contrast of color is too large, it is best to increase the space between two islands to prevent bleeding. Depending on your texture workflow, you can stack uv islands which should help keeping a higher texel density across the board, provided that textures do not feature any repetitive visual elements.

#### Naming Convention for Main Mesh

- It is important to name your main mesh clearly, as it will be the bases for naming materials, textures and sub meshes.
- Mesh object names in the 3D software must be identical with the filename.

|  | **Filename** | **Mesh Object** |
| --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset |

### Sub Meshes

---

[Image:  | file: Assetcreation_Sub_Mesh_Window_Example.png] — Caption: Window sub mesh modelling — Image description (added during capture): Six facade examples with window sub-mesh polygons in yellow (legend: yellow = Window sub-mesh Polygon). Top row (red X = wrong): one continuous window polygon spanning several window openings including the wall between them. Middle row (green tick = correct): each window opening has its own polygon. Bottom-left (green tick = correct): polygon covers a single window including its frame bars. Bottom-right (red X = wrong): window split into several separate small polygons per pane. — Image description (added during capture): Six facade examples with window sub-mesh polygons in yellow (legend: yellow = Window sub-mesh Polygon). Top row (red X = wrong): one continuous window polygon spanning several window openings including the wall between them. Middle row (green tick = correct): each window opening has its own polygon. Bottom-left (green tick = correct): polygon covers a single window including its frame bars. Bottom-right (red X = wrong): window split into several separate small polygons per pane.

Windows, glass surfaces, terrain and water surfaces that use special shaders in the game need to be modelled, UV-mapped and exported separately with an identical pivot to the main mesh. UV-mapping in most of the sub meshes can be done via auto UV-map on the modelling software of choice, with minimum amount of distortion. In some cases -such as windows- the orientation of UV islands matter. Sub meshes rely on shaders so there is no need for asset creators to create additional sets of textures for sub meshes.

Props share the identical pipeline with buildings regarding submeshes:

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

When the prop is imported to the game, the final room layout will be created using this UV mapping as a starting point. If two windows that are in close logical proximity to each other in 3D space, and are mapped to the same room on the reference texture the game will calculate them as looking into the same single interior space.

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
- If the water sub mesh is enclosed with another sub mesh using the glass shader, water will not be rendered.

**Naming Convention for Water Sub Mesh**<br>

- Water sub mesh needs to be named after the main mesh and it needs to have a suffix designating its shader.
- *Mesh names and suffixes are case sensitive.*

|  | **Filename** | **Mesh Object** |
| --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset |
| **Water Sub mesh** | ExampleAsset_Wat.fbx | ExampleAsset_Wat |

### Textures

---

Props in Cities: Skylines II uses a variation of the standard PBR pipeline (with metallic/glossiness), with custom additions in order to cover the game’s special needs.

In order to create a Cities: Skylines II compliant prop asset, you need to produce the following texture types and import into the game:

> BaseColor,<br> ControlMask,<br> MaskMap,<br> Normal,<br> Emissive<br>

- The resolution of textures should be no more than 4096x4096 pixels, and no less than 512x512 pixels. Best practice for props is to use smaller resolution for smaller props as it does not make sense to use 4096x4096 textures for a tiny prop.
- Resolutions need to be powers of 2.
  - 512 x 512
  - 1024 x 1024
  - 2048 x 2048
  - 4096 x 4096
- All textures must be .png and having identical resolutions.
- The game uses virtual texturing and will automatically downsize texture resolution based on the user's settings.
- If you have multiple props which can share components and elements, you can texture them together with a single set of textures. This is called texture sharing and how to import assets sharing textures is explained in the Importing section.
  - Texture sharing works at its most optimised when textures are shared across assets that will generally be in view of the camera together and therefore rendered at the same time.
- SnowRemove (alpha channel on ControlMask) will be used to control snow accumulation on the surface of the asset. Mapping UV islands to distinguish between snow and SnowRemove should be considered. SnowRemove should be applied to surfaces like terraces, stairs and balconies and any areas that have roofing over them. Applying SnowRemove to a UV island 'removes' or forbids snow accumulation.

: *Note: SnowRemove is not yet implemented, so any use of the SnowRemove channel is for futureproofing your asset.*

- The art for the Base Game is specifically a "clean" visual style, with minimal grunge or aging effects.
- You can of course add weather and grunge/dirt to your custom assets. Make sure to consider the amount of grunge and aging, and that they will not cause repetitive patterns on the textures, especially on rooftops and walls.

Depending on what software you use, you can create your own textures with the following channel structure to support prop creation:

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

LOD meshes are lower poly representations of the original mesh topology. They are triggered when the camera moves away from the prop location. The threshold to trigger LOD meshes depends on the user graphics settings, size of the mesh.

Props should always have LOD1. For props that should be visible when further zoomed out, they should also have LOD2.

**LOD1 Mesh and Textures**<br> LOD1 is the intermediate LOD between main mesh and far LOD2. This is usually the mesh which most of the players will see from the usual distance city-builder games are being played. Because of this, it should be made out of main mesh, however it should feature less details and mesh complexity.

- The triangle count should be less than 50% of the main mesh’s triangle count.
- Small mesh features such as door handles, ornaments, rooftop details, pipes, rain gutters can be manually removed from LOD1 mesh.
- Window and door frames should be simplified while retaining the overall topology.
- For a quick result, you can use a decimate modifier of the 3D software of your choice and reduce the polycount via the software algorithm.

: *Note: If you are using any modifier to simplify your main mesh, make sure the UV mapping is not being severely altered in the process. Be sure to keep as much of the original silhouette as possible to avoid popping as the LOD level changes.*

- LOD1 Mesh shares textures with the main mesh.
- LOD1 main mesh requires LOD1 sub meshes as well. The process explained above applies to sub meshes except windows..
- UV mapping of windows sub meshes defines parallax shader features, so you should avoid simplifying the topology.

: *Note: When simplifying the main mesh into LOD1, take care around the areas the _Win sub mesh should appear, you should avoid topology that could create gaps or otherwise cover up the sub mesh.* *See also: [Texturing Sharing](https://cs2.paradoxwikis.com/Assets:_Texture_Sharing)*

**LOD2 Mesh and Textures**<br> LOD2, is the far LOD. It gets triggered when the distance between camera and prop is very high, and just rendering its silhouette is enough. As a result, the triangle count for LOD2 meshes are very low, and they require a separate custom mesh and textures, which can be baked-in.

- The LOD2 version of the main mesh should just factor in the basic silhouette of the prop as a whole.
- Triangle counts for LOD2 meshes are very low. For most of the props, the overall LOD2 topology should be very basic, not requiring any high triangle count. For very large props, LOD2 triangle count should not exceed a maximum of 500 triangles.
  - This means if the largest prop should only have up to 500 triangles, the smallest prop could be as little as 10 to really be optimised.
- Minimum texture resolution for LOD2 is 512x512px. Any lower texture resolution is not supported.
- Maximum texture resolution for LOD2 is 1024x1024px.
- Alternatively, LOD2 mesh can share textures with main mesh, provided that your LOD2 UV layout is compatible with your main mesh texture.
- If your asset features grass or water sub meshes, you can add a low-poly version of these sub meshes as it is supported.
- While it is possible to use LOD2 for windows sub mesh, they should ideally be baked-in or included in the LOD2 mesh.
- If your prop must use window sub meshes because it has windows large enough, or visible enough to be seen at that distance, it is acceptable to use a LOD2_Win sub mesh that is virtually the same as the main window sub mesh, as this allows you to have night time lighting on windows on the LOD2 zoom level.

: While the triangle count of window sub meshes is usually relatively high, this is allowed as long as you have optimized your baked LOD2 mesh as much as possible, and only include polygons/windows on LOD2_Win that would actually be visible at distance.

: The polygons for the window sub mesh should sit floating above the baked LOD2 mesh, so they are not hidden by the simplified geometry of LOD2.

: LOD2 window meshes should have the exact same UV mapping as the main window sub mesh.

- Creating the LOD2 version for these sub meshes depends on the visual identity of the prop and use of the sub meshes. For some props it might be logical to ignore a small glass railing or strip of grass. The performance impact of sub meshes should be considered when deciding on their inclusion for LOD2, for example: removing the geometry representing the glass surface, and baking it down using a color similar to the tint of the glass would be appropriate.

### Mesh and Texture Export

---

- Main mesh must have one material assigned, having identical name as the mesh object/filename. Only one material per main mesh is supported.
- Sub meshes such as windows, grass and glass must **NOT** have any material assigned.
- If your software doesn't allow the same name instance, then apply "_Mtl" at the end of the material name.
- Export main and sub meshes as 2018 version .fbx format.
- Mesh names and suffixes are case sensitive.

#### Example Export

'ExampleAsset' is a shed having multiple emissive textures to light different parts of the shed with different colors. It has 1 window type, no glass, no grass and no water sub mesh. LOD1 is sharing textures with the main mesh and LOD2 is low poly mesh with baked custom textures. The naming convention and final export configuration would be the following:

**Main Mesh**

|  | Filename | Mesh Object | Material Name |
| --- | --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset | ExampleAsset *or*<br>ExampleAsset_Mtl |
| **Windows Sub mesh** | ExampleAsset_Win.fbx | ExampleAsset_Win | no material on export |

**LOD Meshes**

|  | Filename | Mesh Object | Material Name |
| --- | --- | --- | --- |
| **LOD Meshes** | ExampleAsset_LOD1.fbx | ExampleAsset_LOD1 | ExampleAsset_LOD1 *or*<br>ExampleAsset_LOD1_Mtl |
| 〃 | ExampleAsset_LOD2.fbx | ExampleAsset_LOD2 | ExampleAsset_LOD2 *or*<br>ExampleAsset_LOD2_Mtl |
| **Windows Sub meshes** | ExampleAsset_LOD1_Win.fbx | ExampleAsset_LOD1_Win | no material on export |
| 〃 | ExampleAsset_LOD2_Win.fbx | ExampleAsset_LOD2_Win | no material on export |

**Textures**

| **Mesh** | **ExampleAsset.fbx** | **ExampleAsset_LOD1.fbx** | **ExampleAsset_LOD2.fbx** |
| --- | --- | --- | --- |
| **Texture Set** | ExampleAsset_BaseColor.png<br>ExampleAsset_ControlMask.png<br>ExampleAsset_MaskMap.png<br>ExampleAsset_Normal.png | texture share<br>with main mesh | ExampleAsset_LOD2_BaseColor.png<br>ExampleAsset_LOD2_ControlMask.png<br>ExampleAsset_LOD2_MaskMap.png<br>ExampleAsset_LOD2_Normal.png |
| **Emissive Pairs** | ExampleAsset_Emissive0.png<br>ExampleAsset_EmissiveID0.png<br>ExampleAsset_Emissive1.png<br>ExampleAsset_EmissiveID1.png | texture share<br>with main mesh | ExampleAsset_Emissive0_LOD2.png<br>ExampleAsset_EmissiveID0_LOD2.png<br>ExampleAsset_Emissive1_LOD2.png<br>ExampleAsset_EmissiveID1_LOD2.png |

<br>

---

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

: *See also: [Assets: Importing](https://cs2.paradoxwikis.com/Assets:_Importing)*
