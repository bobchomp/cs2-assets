# Asset Pipeline: Surfaces

- Source: https://cs2.paradoxwikis.com/Asset_Pipeline:_Surfaces
- This page was last modified on 30 July 2026, at 07:53.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.6 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating Surfaces. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

# Surfaces

Cities: Skylines II allows you to create your own custom surfaces to add to those already included in the game.

A Surface is a paintable ground overlay. Players draw it as a freehand polygon directly onto the terrain, and it drapes and conforms to the terrain height beneath it. Unlike props or decals, a Surface is not a mesh-based asset — it is a prefab that defines a reusable ground material tool the player selects from the UI and draws with.

Surfaces can be purely decorative, changing the visual appearance of the ground, or they can be functional, such as surfaces tied to industry zone types like agriculture or forestry.

## Asset Design

### Decorative Surfaces

Decorative Surfaces change the visual appearance of the terrain within their drawn boundary. Examples include grass, concrete, gravel, or sand overlays. They have no gameplay function beyond their appearance.

### Functional Surfaces

Functional Surfaces are tied to specific game mechanics or zone types. Agriculture, Forestry, Aquaculture, and Landfill surfaces are examples — the surface defines both the visual ground material and signals to the game systems that a particular activity takes place in that area. When creating a functional surface, keep in mind any size, shape, or visual constraints imposed by the mechanic it supports.

### Size and Shape

- Surfaces have no fixed size — players draw them as freehand polygons of any shape.
- Surfaces support very fine node spacing, down to 0.75m between boundary points, allowing highly detailed and organic shapes.
- The surface geometry is triangulated automatically and updates dynamically when underlying road nodes move through the surface area.

## Asset Pipeline

A Surface asset consists entirely of a prefab and its three textures. There is no mesh to model or export.

**Textures**<br> Three textures are required to define the visual appearance of a textured surface. Surfaces that use only a flat colour overlay do not require textures.

**Prefab**<br> The prefab holds all configuration for the surface, including texture references, edge blending, render priority, and UI settings.

### Textures

---

Surfaces in Cities: Skylines II use a custom decal-based shader pipeline. The MaskMap channel layout for surfaces differs from the standard building shader — refer carefully to the channel definitions below.

In order to create a Cities: Skylines II compliant surface asset, it is recommended to produce the following texture types and import them into the game:

> BaseColor,<br> MaskMap,<br> Normal,<br>

: *Note: If you don't import one or all of the textures, it may work now, however in the future if surfaces are updated to use Virtual Textures, the custom surface may need updating to include the missing textures for proper texture atlassing.*

- All textures must be .png with identical resolutions to each other.
- Texture resolution must be a power of two: 512x512, 1024x1024, or 2048x2048 pixels.
- 1024x1024 is recommended for most surfaces. Only use 2048x2048 if fine close-up detail is required.
- Resolutions need to be powers of 2.
  - 512 x 512
  - 1024 x 1024
  - 2048 x 2048
- As the textures of a surface are repeating infinitely, Virtual Texturing is not applied to them, keep this is mind when choosing how large the textures are.
- All three textures must tile seamlessly, as they repeat across the drawn surface area controlled by the UV Scale setting.
- The art for the Base Game is a clean visual style with minimal grunge or aging effects. You may add weathering to custom assets, but avoid patterns that cause visible repetition when tiled.

**BaseColor**

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | BaseColor Diffuse Map | The diffuse colour of your ground surface. Do not bake in any lighting, shadows or ambient occlusion — the engine handles all lighting at runtime. |
| Alpha | Opacity | The alpha channel of the BaseColor texture is used to control surface transparency, on a per-pixel basis. |

Naming Convention:

: ExampleSurface_BaseColor.png

---

**MaskMap**

: *Note: The Surface shader uses a custom channel layout. This is different from the standard building shader MaskMap. Do not use building shader channel references for surfaces.*

| Channel | Channel Name | Description |
| --- | --- | --- |
| R | Metallic | Defines how metallic the surface renders. White is fully metallic, Black is not metallic at all. Most natural ground surfaces should leave this channel black. Only push toward white for metallic or very wet surfaces. |
| G | MetallicMask | A mask to control where the Metallic (R) and Smoothness (A) values are applied. White applies those properties at full strength. Black causes the surface to ignore its own metallic and smoothness values entirely, allowing the terrain beneath to show through. For most surfaces, keep this channel white. |
| B | NormalMask | A mask controlling where the Normal Map is applied. White applies the normal map at full strength. Black causes the normal map to be ignored, allowing the terrain's underlying normals to show through instead. For most surfaces, keep this channel white. |
| Alpha | Glossiness | Defines the glossiness of the surface. White is very glossy, Black is not glossy at all. Dry natural surfaces such as grass or dirt should use near-black values. Hard surfaces such as concrete or pavement use a mid-grey value. |

Naming Convention:

: ExampleSurface_MaskMap.png

---

**Normal**

| Channel | Channel Name | Description |
| --- | --- | --- |
| RGB | Normal Map | A tangent-space normal map using OpenGL conventions (blue-purple). Used to add perceived surface detail and depth to the ground material. Must be exported from your software in linear colour space, not as a standard colour image. A flat normal map can be represented with RGB values of 128, 128, 255. |

Naming Convention:

: ExampleSurface_Normal.png

---

### Texture Reference Values

The following values from the game's own surface assets are provided as a starting reference:

| Surface Type | R Metallic | G MetallicMask | B DetailMask | A Smoothness |
| --- | --- | --- | --- | --- |
| Concrete | Black (0) | White (1) | White (1) | Mid grey (~0.5) |
| Grass / Agriculture | Near black (~0.1) | White (1) | White (1) | Near black (~0.04) |

### Example Configuration

The following shows final naming and texture configuration for a surface named 'ExampleSurface':

**Prefab**

|  | **Prefab Name** |
| --- | --- |
| **Surface Prefab** | ExampleSurface 01 |

**Textures**

| **Texture Set** | ExampleSurface_BaseColor.png<br>ExampleSurface_MaskMap.png<br>ExampleSurface_Normal.png |
| --- | --- |

: *Once your textures are prepared, continue to: [Assets: Import and Setup Surfaces](https://cs2.paradoxwikis.com/Assets:_Import_and_Setup_Surfaces)*

---

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*
