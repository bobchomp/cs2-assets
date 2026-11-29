# Asset Pipeline: Decals

- Source: https://cs2.paradoxwikis.com/Asset_Pipeline:_Decals
- This page was last modified on 30 July 2026, at 07:50.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B4%B4%E8%8A%B1%E8%B5%84%E4%BA%A7%E6%B5%81%E7%A8%8B)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating decals. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

<br>

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

# Decals

Cities: Skylines II allows you to create your own custom decals to add to the wide range already included in the game.

Decals could be looked at as a subset of a prop, ideal for using multiple times on the same asset or across several assets whenever a detail should be projected onto a surface, like the terrain or another mesh. Similar to props, a decal is a form of ‘sub object’ when placed on another asset in the editor.

They can be used in-game by players to detail your cities, or they can be used by asset creators to decorate buildings and parks.

## Asset Design

[Image: AssetPipeline Decals.png | file: AssetPipeline_Decals.png] — Caption:  — Image description (added during capture): In-game top-down examples of decals on grass: two basketball courts (one teal/yellow/orange, one blue camouflage-style), a yellow parking-bay grid, yellow/black hazard stripe bars, a fish mural graphic, small letters/text markings. — Image description (added during capture): In-game top-down examples of decals on grass: two basketball courts (one teal/yellow/orange, one blue camouflage-style), a yellow parking-bay grid, yellow/black hazard stripe bars, a fish mural graphic, small letters/text markings.

### Decorative Decals

Decorative Decals are usually non-functional, decorative decals that can be in various sizes, can be placed by the player in-game or used in the editor only.

### Functional Decals

These are decals that are used in conjunction with other mechanics. Decals such as parking lot decals are considered functional as they are used by vehicles. In practice however they are still decorative decals that have been then assigned to some functionality, so you only need to keep in mind any function you wish to give these decals when creating them, like the width and length of a vehicle for any parking decal.

### Size, Scale and Triangle Counts for Decals

- Decals can be virtually any size. Decals don’t have lot size parameters as they are considered ‘sub objects’. A decal uses its mesh boundary information to determine when it is rendered and its collision.
- The scale of decals should be 1:1, so if you wish to have a decal that is 2m in size, you need to model it to be 2m.
- Triangle count for decals should be very low. 12 triangles is a standard cube projection volume mesh.

## Asset Pipeline

A decal asset consists only of a main mesh, with no sub meshes, and generally no LOD meshes required.

**Main Mesh** The main mesh for a decal acts as the UV map of the projection of the decal, as well as the projection volume mesh. Projection volume refers to the 3D volume within which the decal is projected onto geometry.

**LOD (Level of Detail) Meshes** The main mesh of a decal should have very, very low triangle count. This means there is no need to make any LOD meshes.

### Main Mesh

---

#### Overview

Create a simple 2D shape that would suit the shape of your decal. Make sure the origin point of the mesh is located in the center of this mesh, and that the mesh is located at 0 on the vertical axis. Your UV mapping should be set to this shape, where from the top down view you can see your decal as it should be rendered in-game. Make sure the edges of the mesh are UV mapped to a transparent part of your decal, so they are rendered invisible.

Your 2D shape should now be extruded in both directions along the vertical axis. This creates a volumetric shape the game can use for the ‘projection volume’.

#### Modelling Conventions

Before starting the modelling process, the content creator should:

- Assess the size of the shape of the decal they wish to have projecting on other geometry. visual properties of the prop and decide which visual features are the most important to model, and/or represent them on the texture.
- Make sure the scale and dimensions of the props are 1:1.
- Object pivot is important to establish properly. The pivot location determines how the decal is placed, whether on the terrain or on buildings and other props in the editor.
- The simpler the shape of the decal the better, generally most decal meshes would be a cube or rectangular prism.

: *Note: Projection of a decal is always top down, regardless of any UV mapping on the sides of your main mesh. For decals to project sideways, will require rotating the mesh after it is imported.*

#### UV Mapping of Main Mesh

[Image:  | file: AssetCreation_ExampleDecalMeshUV.png] — Caption: Example of Decal’s Projection Volume mesh and UV Mapping. — Image description (added during capture): Left: decal texture (Paradox Mods logo; half white with a black creature silhouette, half green grid with a white outline) in UV space, with the top face of the decal mesh's UVs placed over the texture area. Right: the decal mesh in 3D: an octagonal prism (projection volume) whose top face shows the decal. — Image description (added during capture): Left: decal texture (Paradox Mods logo; half white with a black creature silhouette, half green grid with a white outline) in UV space, with the top face of the decal mesh's UVs placed over the texture area. Right: the decal mesh in 3D: an octagonal prism (projection volume) whose top face shows the decal.

- UV range has to be between 0 and 1 and spacing between UV islands should be large enough to avoid issues with mipmapping.
- The overall Decal UV coordinate extents are used to calculate and automatically assign the decal position on the imported projection volume. These values can be changed after import.

#### Naming Convention for Main Mesh

- It is important to name your main mesh clearly, as it will be the bases for naming materials, textures and sub meshes.
- Mesh object names in the 3D software must be identical with the filename.

|  | **Filename** | **Mesh Object** |
| --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset |

### Textures

---

Decals in Cities: Skylines II uses a variation of the standard PBR pipeline (with metallic/glossiness), with custom additions in order to cover the game’s special needs.

In order to create a Cities: Skylines II compliant decal asset, you need to produce as a minimum the following texture types and import into the game:

> BaseColor,<br> MaskMap,<br> Normal,<br>

- Due to the UV coordinate extents being used to calculate the decal position, it tested best with one decal per texture. The example decal “Paradox Mods Logo” uses the smallest size of 512x512.
- The resolution of textures should be no more than 4096x4096 pixels, and no less than 512x512 pixels. Best practice for decals is to use smaller resolution for smaller decals as it does not make sense to use 4096x4096 textures for a tiny decal. Best practice is to start at the smallest resolution and only increase if absolutely necessary.
- Resolutions need to be powers of 2.
  - 512 x 512
  - 1024 x 1024
  - 2048 x 2048
  - 4096 x 4096
- All textures must be .png and having identical resolutions.
- The game uses virtual texturing and will automatically downsize texture resolution based on the user's settings.
  - Texture sharing works at its most optimised when textures are shared across assets that will generally be in view of the camera together and therefore rendered at the same time.
- The art for the Base Game is specifically a "clean" visual style, with minimal grunge or aging effects.
- You can of course add weather and grunge/dirt to your custom assets. Make sure to consider the amount of grunge and aging, and that they will not cause repetitive patterns on the textures, especially on rooftops and walls.
- Due to the decal shader’s rendering properties, it is recommended to darken and desaturate your BaseColor as standard values used in other pipelines may look overexposed.

Depending on what software you use, you can create your own textures with the following channel structure to support decal creation:

**BaseColor**

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | BaseColor Diffuse Map | The basic diffuse map for your mesh. |
| Alpha | Opacity | Defines which parts of the texture are alpha clipped. White is fully visible and Black is transparent. The alpha clip threshold is at 50% Black. It either renders as opaque or fully transparent. |

Naming Convention:

: ExampleAsset_BaseColor.png

---

**MaskMap**

| Channel | Channel Name | Description |
| --- | --- | --- |
| R | Metallic | Defines how metallic the diffuse renders in the game. White is full metallic, Black is not metallic at all. Decals should generally leave this channel black. |
| G | Coat | Applies an extra shine, or glossy coat to the diffuse on top of the standard glossiness. White is a full coat, Black is no coat. Decals should generally leave this channel black. |
| B | Default Black | This channel is not currently used and should remain Black. |
| Alpha | Glossiness | Defines the glossiness of the diffuse. White is very glossy, Black is not glossy at all. In the standard PBR workflow, glossiness is the inverse of roughness. |

Naming Convention:

: ExampleAsset_MaskMap.png

---

**Normal**

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | Normal Map | Your normal map uses OpenGL. Normal maps are used to visually add depth to the diffuse textures. A decal can have normal mapped details, or you can have your normal map be flat using the RGB values of 128,128,255. Including the normal map is required to not break virtual textures - however in your import settings, you can set the decal to not use its normal map information. This can be good for creators wishing to add decals to walls and have the wall normal mapping show through decal. *See more: [Importing Decals](https://cs2.paradoxwikis.com/Assets:_Importing_Decals)* |

Naming Convention:

: ExampleAsset_Normal.png

---

#### Optional Textures

Optionally, you may find uses for the other textures but they are not necessary and can be excluded based on your intended design. These textures are not guaranteed to work as expected, if you opt to try, follow the guidelines for these textures in the [Asset Pipeline: Prop’s](https://cs2.paradoxwikis.com/Asset_Pipeline:_Props) page.

> ControlMask,<br> Emissive<br>

<br> **ControlMask**

: *Note: ControlMask and Color variations have not been tested for the purposes of this guide and may or may not work.*

| Channel | Channel Name | Description |
| --- | --- | --- |
| R | Color mask 1 | Color masks come in sets of 3 and are used together. Each color mask should be mapped mutually exclusive to other color masks. Black through to White applies the selected colors to the diffuse map using multiply blending. Black is no color, and White is full color. Where each color mask is applied to your asset, the game will use it to assign one of the 3 color variations once imported.<br> *See also: [Assets: Setting Up Color Variations](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Color_Variations)* |
| G | Color mask 2 | 〃 |
| B | Color mask 3 | 〃 |
| Alpha | Snow Remove | Specifies on the mesh where automatically generated snow is removed. White is no snow, Black is full snow. *Note: SnowRemove is not yet implemented, so any use of the SnowRemove channel is for futureproofing your asset. Snow remove was not tested on the example decal.* |

Naming Convention:

: ExampleAsset_ControlMask.png

---

**Emissive**<br>

: *Note: Emissive has not been tested for the purposes of this guide and may or may not work.*

The game supports two, mutually exclusive Emissive art pipelines, however decal creators should use the single emissive pipeline for their asset: *Single Emissive* This is where the game expects a single controllable emissive source, which can select a single purpose from a range of different uses. The most common use being ‘decorative light’.

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | Emissive Map | Applies an emissive effect to the building, color and brightness is set through the RGB values on this map. |

Naming Convention:

: ExampleAsset_Emissive.png

---

### Mesh and Texture Export

---

- Main mesh must have one material assigned, having identical name as the mesh object/filename. Only one material per main mesh is supported.
- If your software doesn't allow the same name instance, then apply "_Mtl" at the end of the material name.
- Export main and sub meshes as 2018 version .fbx format.
- Mesh names and suffixes are case sensitive.

#### Example Export

'ExampleAsset' is a shed having multiple emissive textures to light different parts of the shed with different colors. It has 1 window type, no glass, no grass and no water sub mesh. LOD1 is sharing textures with the main mesh and LOD2 is low poly mesh with baked custom textures. The naming convention and final export configuration would be the following:

**Main Mesh**

|  | Filename | Mesh Object | Material Name |
| --- | --- | --- | --- |
| **Main Mesh** | ExampleAsset.fbx | ExampleAsset | ExampleAsset *or*<br>ExampleAsset_Mtl |

**Textures**

| **Mesh** | **ExampleAsset.fbx** |
| --- | --- |
| **Texture Set** | ExampleAsset_BaseColor.png<br>ExampleAsset_MaskMap.png<br>ExampleAsset_Normal.png |

<br>

---

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

: *See also: [Assets: Importing Decals](https://cs2.paradoxwikis.com/Assets:_Importing_Decals)*
