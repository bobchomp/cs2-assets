# Asset Pipeline: Aging Trees

- Source: https://cs2.paradoxwikis.com/Asset_Pipeline:_Aging_Trees
- This page was last modified on 30 July 2026, at 07:51.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.6 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating trees that age. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

# Asset Pipeline: Aging Trees

Cities: Skylines II allows you to create and import custom trees that can age over time. Trees are full living objects with multiple growth stages, wind animation, seasonal colour variation, and automatic impostor LOD generation. This page covers everything you need to prepare before opening the in-game editor.

## Overview

Trees in Cities: Skylines II are divided into four vegetation layers:

- **Trees** — The dominant layer. Divided into **City** trees (smaller species, suited to lots and roadsides) and **Wild** trees (larger species, suited to parks and forests). The grouping only affects which species are selected by placeholder props that randomise between types — both groups can be placed freely by the player. Creators can add to the existing placeholders or create their own placeholder tree.
- **Bushes** — Divided into City and Wild. City bushes have a clean, trimmed appearance. Wild bushes have five life stages. No bushes have stump versions.
- **Foliage High / Foliage Low** — Undergrowth layers. No life stages, no grouping.

This guide focuses on Aging Trees only.

## Asset Design

### Age Stages

Each tree species has **six** separate meshes, one for each stage of its life:

| Stage | Naming Convention | Notes |
| --- | --- | --- |
| Child | TreeNameChild01 | Smallest form. Young sapling. |
| Teen | TreeNameTeen01 | Growing, transitional stage. |
| Adult | TreeNameAdult01 | Primary reference stage. Full mature form. |
| Elderly | TreeNameElderly01 | Ageing appearance. Slightly reduced or changed silhouette. |
| Dead | TreeNameDead01 | No leaves. Bare branches only. |
| Stump | TreeNameStump01 | Created from the trunk of the Adult mesh. No leaves. No wind animation. |

Each stage is a separate FBX file and a separate import folder. All six are required for a complete aging tree.

: *Note: All names must have "Tree" in the name for the importer to correctly apply the tree shader.*

### Scale and Pivot

- Place the tree at the centre of your 3D scene with its pivot point at **0, 0, 0** in XYZ.
- Design each age stage to have an appropriate size that reflects natural growth progression. Having all six stages open simultaneously in your scene helps maintain consistent scale relationships.

### Topology

- Aim for clean quad-based topology. Use triangles only where they directly affect shading.
- Remove any edges or vertices that do not affect shading or UV layout.
- **No n-gons.**
- Add enough edge loops to cylindrical shapes so they read as smooth at the expected viewing distance.

### Materials

Trees require **exactly two materials** assigned within the 3D software before export. This is unique to tree assets — most other asset types use one material per mesh.

| Slot | Covers | Shader Applied |
| --- | --- | --- |
| 0 | Trunk and branches | VegRoot |
| 1 | Foliage (leaves, needles, etc.) | VegLeaves |

There is no required naming convention for the materials, but assign them in the correct slot order — slot 0 for trunk and slot 1 for foliage. The import pipeline uses the material slot index to determine which shader to apply to each part.

### UV Mapping

- All textures use power-of-two resolutions. UV islands must be placed within the **0.0 to 1.0** UV rectangle.
- Leave adequate spacing between UV islands to avoid mipmap bleed, especially on large surfaces.
- Overlapping UVs (mirroring) are acceptable where texture space efficiency requires it. Be aware that mirrored islands may cause issues with normal maps and may require additional bleed padding.
- Where possible, place mesh parts that use different colormask channels onto separate UV islands.

### Vertex Colors — Wind Animation

Trees use a vertex color system combined with a Wind Flutter Map texture to control how the geometry moves in the wind. The tree is decomposed into a hierarchy of three levels:

| Level | Green Channel Value | Description |
| --- | --- | --- |
| Trunk | 0 | Rests on the ground. Does not swing. |
| Branch Level A | Between 0 and 1 (5–250 range, e.g. 5, 10, 15...) | Connected to the trunk. Each branch must have its own unique value. |
| Branch Level B | 1 (value 255) | Connected to Level A branches. Highest frequency movement. |

**Important:** The green channel is the only channel used for hierarchy assignment. Every branch in Level A must have a unique green channel value so the shader can identify individual branch pivot points. Using 5-step increments (5, 10, 15, 20...) across all Level A branches is a practical approach.

Paint the vertex colors directly on the geometry. Vertex colors must be included within the exported FBX file.

: *Note: Stump meshes do not use wind animation and do not require vertex color hierarchy setup. The wind baking post-processor skips stump assets automatically.*

### Imposter LODs

Aging trees use a unique import pipeline which automatically creates Imposter LOD models for your asset. No custom LOD is necessary to import for your different models. An Imposter is an extremely optimized sprite based LOD - a 2D billboard that uses pre-rendered images at multiple view angles. It replaces a 3D mesh at far distances. The billboard is oriented to always face the camera. Because it's just a texture sprite instead of detailed geometry, the GPU cost is near-zero compared to even a low-poly mesh. At close range you see the full 3D mesh; past a threshold the game swaps it for the impostor sprite.

## Textures

Trees use four textures per asset, plus a separate Wind Flutter Map. If you choose to share textures across age stages, they should be shared across all six stages — do not share selectively between only some.

- The resolution of textures should be no more than 4096x4096 pixels, and no less than 512x512 pixels. Resolutions need to be powers of 2.
  - 512 x 512
  - 1024 x 1024
  - 2048 x 2048
  - 4096 x 4096

In order to create a Cities: Skylines II compliant aging Tree asset, you need to produce the following texture types and import them into the game:

> BaseColor,<br> ControlMask,<br> MaskMap,<br> Normal,<br> WindFlutterMap,<br>

### BaseColor

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | BaseColor Diffuse Map | The basic diffuse map for your mesh. |
| Alpha | Opacity | Defines which parts of the texture are alpha clipped. White is fully visible and Black is transparent. The alpha clip threshold is at 50% Black. It either renders as opaque or fully transparent. |

**Colormask interaction:** The three colormask channels in the ControlMask multiply on top of the BaseColor in-game to add colour variation between individual trees. For this to work effectively, the BaseColor on foliage areas should be **greyscale and as light as possible** without losing surface detail. The lighter the BaseColor, the more control you have over the final in-game colour. Test this in your texture software by placing a colour layer in Multiply blend mode over your BaseColor.

Naming convention:

: TreeName_BaseColor.png

---

### MaskMap

: *Note: The tree MaskMap uses a different channel layout to the standard building MaskMap. Do not apply building shader MaskMap conventions to trees.*

| Channel | Channel Name | Description |
| --- | --- | --- |
| R | Surface Shine | Paint leaf and branch surfaces to give them a natural waxy or glossy quality. Black areas have no sheen and will not respond to rain. Mid-range values (as used in the example Oak) give a subtle natural shine in dry conditions and a visible wet, reflective appearance during rain. Avoid full white — it produces an unnaturally metallic look in dry conditions. Leave background and alpha-clipped areas black. |
| G | Snow Remove | Prevents snow accumulation on surfaces painted white. **Not currently functional** — Leave black or set as needed for future compatibility. |
| B | Default Black | This channel is not currently used and should remain black. |
| Alpha | Glossiness | Defines the glossiness of the diffuse. White is very glossy, Black is not glossy at all. In the standard PBR workflow, glossiness is the inverse of roughness. |

<br> Naming convention:

: TreeName_MaskMap.png

---

### ControlMask

The ControlMask is a texture unique to vegetation assets. It drives in-game colour variation.

| Channel | Channel Name | Description |
| --- | --- | --- |
| R | Colormask 1 | Black and white mask. Areas painted white will be tinted by Colour Variation set 1 (Channel 0) in-game. |
| G | Colormask 2 | Areas painted white will be tinted by Colour Variation set 2 (Channel 1) in-game. |
| B | Colormask 3 | Areas painted white will be tinted by Colour Variation set 3 (Channel 2) in-game. |

Colormask channels apply colour as a multiply on top of the BaseColor in the areas marked white. The three channels must not overlap — a pixel must only be white in one channel at a time. It is not required to use all three channels, but using all three gives more colour variation between individual trees in-game. Apply the masks primarily to foliage UV islands.

Naming convention:

: TreeName_ControlMask.png

---

### Normal

| Channel | Description |
| --- | --- |
| RGB | Tangent-space normal map. Use OpenGL convention (Y-up, blue-purple). Export from your software in linear colour space, not sRGB. |

Naming convention:

: TreeName_Normal.png

---

### Wind Flutter Map

[Image:  | file: Assetcreation_WindFlutterMap.png] — Caption: Example of how the WindFlutterMap works overlayed on the BaseColor (Click to enlarge) — Image description (added during capture): Example wind/flutter mask texture: a black square with a few thick red strokes (one horizontal stroke near the top-left edge, one diagonal stroke at the bottom-left corner) marking the areas affected; black = no effect. — Image description (added during capture): Example wind/flutter mask texture: a black square with a few thick red strokes (one horizontal stroke near the top-left edge, one diagonal stroke at the bottom-left corner) marking the areas affected; black = no effect.

The Wind Flutter Map is a separate texture used by the import pipeline during wind baking. It helps define where the pivot point of each branch is within the texture space, particularly for foliage cards (alpha-cutout leaf polygons).

- Simple black and red texture. Black = no pivot effect, red = pivot location.
- Added to the same folder as the other textures.

Naming convention:

: TreeName_WindFlutterMap.png

: *Tip: You can find example files in your installation folder:*

: `\Cities Skylines II\Cities2_Data\Content\Game\.ModdingToolchain\ExampleAssets\ExampleAgingTree`

<br>

## Sharing Textures Across Age Stages

Sharing textures between age stages saves disk space and reduces the number of unique texture assets. The settings.json sharedAssets system handles this entirely at import time.

**Recommended sharing strategy:**

- **Child, Teen, Elderly** — Share the Adult stage's textures. The foliage appearance and bark texture are typically the same across these stages; only the mesh shape and scale differ with age.
- **Dead** — Share the Adult stage's textures. The Dead stage has no leaves, but the bark texture is the same — the absence of foliage geometry is what distinguishes it visually, not a different texture set.
- **Stump** — Share the Adult stage's textures. The stump is modelled from the Adult trunk, so the textures match directly.

**How to set it up** in settings.json — the key is the filename the importer expects to find in the current folder (formatted as ThisStage_TextureType.png), and the value is the relative path to the actual file:

```
"sharedAssets": {
    "MyOakTreeChild01_BaseColor.png": "../MyOakTreeAdult01/MyOakTreeAdult01_BaseColor.png",
    "MyOakTreeChild01_ControlMask.png": "../MyOakTreeAdult01/MyOakTreeAdult01_ControlMask.png",
    "MyOakTreeChild01_MaskMap.png": "../MyOakTreeAdult01/MyOakTreeAdult01_MaskMap.png",
    "MyOakTreeChild01_Normal.png": "../MyOakTreeAdult01/MyOakTreeAdult01_Normal.png",
    "MyOakTreeChild01_WindFlutterMap.png": "../MyOakTreeAdult01/MyOakTreeAdult01_WindFlutterMap.png"
}
```

The path prefix ../ goes up one directory level from the current age subfolder into the parent folder, then into the target age subfolder. No physical copies of the texture files are needed in the Child folder.

## Import Folder Structure

Each age stage must be in its own subfolder. All six stages for a single species sit inside one parent folder, located inside your ProjectFiles directory. The following assumes you are sharing textures across all included meshes.

```
ProjectFiles/
└── MyOakTree/
    ├── MyOakTreeAdult01/
    │   ├── MyOakTreeAdult01.fbx
    │   ├── MyOakTreeAdult01_BaseColor.png
    │   ├── MyOakTreeAdult01_ControlMask.png
    │   ├── MyOakTreeAdult01_MaskMap.png
    │   ├── MyOakTreeAdult01_Normal.png
    │   └── MyOakTreeAdult01_WindFlutterMap.png
    ├── MyOakTreeChild01/
    │   ├── MyOakTreeChild01.fbx
    │   └── settings.json
    ├── MyOakTreeTeen01/
    │   ├── MyOakTreeTeen01.fbx
    │   └── settings.json
    ├── MyOakTreeElderly01/
    │   ├── MyOakTreeElderly01.fbx
    │   └── settings.json
    ├── MyOakTreeDead01/
    │   ├── MyOakTreeDead01.fbx
    │   └── settings.json
    └── MyOakTreeStump01/
        ├── MyOakTreeStump01.fbx
        └── settings.json
```

: *Once your source files are ready to import, continue to: [Assets: Import and Setup Aging Trees](https://cs2.paradoxwikis.com/Assets:_Import_and_Setup_Aging_Trees)*

---

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*
