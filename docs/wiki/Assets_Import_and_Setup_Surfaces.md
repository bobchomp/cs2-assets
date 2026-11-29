# Assets: Import and Setup Surfaces

- Source: https://cs2.paradoxwikis.com/Assets:_Import_and_Setup_Surfaces
- This page was last modified on 27 April 2026, at 21:40.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.6 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating Surfaces. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

---

: *If you're looking to prepare your Surface's textures for import, see: [Asset Pipeline: Surfaces](https://cs2.paradoxwikis.com/Asset_Pipeline:_Surfaces)*

## Prefab Setup

### Starting From an Existing Surface

The easiest way to create a surface is to duplicate an existing surface prefab. You can also create a new prefab from scratch and manually add the required components, but duplicating an existing surface is recommended as it ensures all components are present and correctly configured from the start.

Choose your starting prefab based on the intended visual character of your surface:

- **Hard or urban surfaces** (concrete, pavement, tiling) → duplicate **Concrete Surface 01**
- **Natural or organic surfaces** (grass, dirt, agriculture) → duplicate **Grass Surface 01**

Rename the duplicated prefab to your surface name before making any changes, and save the prefab.

### Configuring the Surface Prefab Component

The Surface Prefab component is the top-level component on your prefab and contains identity and overlay colour settings.

**Name and Localisation**

- **Name** — The internal identifier for your prefab. This must be unique.
- **Localisation** — Display name entries for each supported language. The localised name is shown to players in the UI if the surface is given a UI component.

**Overlay Colours** These four colours control the flat polygon overlay drawn over the surface area in-game when the surface tool is active or when the surface is selected. They are separate from the textured rendering configured in the Rendered Area component.

| Field | Description |
| --- | --- |
| Color | Fill colour of the surface polygon overlay in its normal, unselected state. Alpha controls the opacity of the overlay. |
| Edge Color | Outline colour of the polygon boundary in its normal, unselected state. |
| Selection Color | Fill colour of the polygon overlay when the surface is selected by the player. |
| Selected Edge Color | Outline colour of the polygon boundary when the surface is selected. |

: *Known Issue: Currently the color picker type for these values is missing the alpha slider, so semi transparency is not selectable for the overlay colors. This bug has been reported to the developers.*

### Importing Textures

Each texture slot uses a dedicated importer that automatically applies the correct shaders.

Select your duplicated prefab in the workspace and locate the **Rendered Area component** in the inspector panel. Import each texture into its corresponding slot:

| Slot | Import File |
| --- | --- |
| Base Color Map | ExampleSurface_BaseColor.png |
| Normal Map | ExampleSurface_Normal.png |
| Mask Map | ExampleSurface_MaskMap.png |

### Configuring the Rendered Area Component

The Rendered Area component controls the visual appearance and edge behaviour of the surface. **Basic Parameters**

- **Roundness** (0.0–1.0) — Controls how rounded the corners of the drawn polygon appear.
  - 0.5 → Geometric, urban character
  - 1.0 → Fully organic, natural character
- **Renderer Priority** — Determines render order when two surfaces overlap. Less negative values render on top of more negative values.
  - Default range used by game assets: -95 to -100
  - Set relative to what other surfaces your surface is expected to coexist or overlap with.
- **Decal Layer Mask** - set from a dropdown which types of surfaces your custom surface will render on, multiple layers can be enabled simultaneously.

| Slot | Import File |
| --- | --- |
| Terrain | The surface renders on the terrain mesh. This is the correct setting for virtually all ground surfaces and is the default. |
| Roads | The surface renders over road surfaces. Enable this if you want your surface to paint over roads rather than being clipped by them. |
| Buildings | The surface renders over building footprints. |
| Vehicles | The surface renders over vehicles. |
| Creatures | The surface renders over pedestrians and character models. |
| Other | The surface renders over geometry that has been flagged as Other. |

: For almost all custom surfaces, leaving this at the default Terrain is correct. Roads would only be relevant if you specifically want the surface to visually cover roads drawn inside its boundary — for example, an agricultural surface that should paint over a farm track.

**Texture Tiling**

- **UV Scale** — Controls how large the texture tiles across the drawn surface. Lower values produce larger, more expansive tiling. Higher values produce tighter, denser tiling.
  - Natural surfaces (grass, agriculture): 0.07–0.10
  - Hard surfaces (concrete, pavement): 0.15–0.25

**Material Properties**

- **Base Color** — An RGB colour multiplier applied on top of the Base Color Map. This field can be used without any textures assigned to create a flat colour surface.
- **Metallic** — is used as a multiplier to the values of metallic on the asset’s MaskMap (R), 0 is multiplying those imported values by 0 and 1 is multiplying by 1, that means if you set the slider to 1, you will see the metallic details imported from your maskmap. Values between 0 and 1 are supported.
- **Smoothness** — is used as a multiplier to the Glossiness values on the asset’s MaskMap (alpha channel), 0 is multiplying those imported values by 0 - cancelling them out, and 1 is multiplying by 1, that means if you set the slider to 1, you will see the Glossiness details imported from your maskmap. Values between 0 and 1 are supported.
- **Normal Opacity** — Controls the overall strength of the Normal Map. 1.0 is full strength. Reduce if the normal map appears too strong. 0 means the normal map will be invisible and the normals of the terrain below will show through the surface.
- **Metallic Opacity** - Controls the overall strength of the Metallic Map. 1.0 is full strength. Reduce if the metallic map appears too strong. 0 means the metallic map will be invisible and the normals of the terrain below will show through the surface.
- **Normal Alpha Source** - Controls the strength of the NormalMask data on the B Channel of MaskMap. 1.0 uses the masking information, 0 ignores the mask and overrides the mask to full white.
- **Metallic Alpha Source** - Controls the strength of the MetallicMask data on the G Channel of MaskMap. 1.0 uses the masking information, 0 ignores the mask and overrides the mask to full white.

**Edge Blending** These settings control how the surface fades into the surrounding terrain at its boundary.

- **Edge Fade Range** — Two values defining the start point and width of the fade zone at the surface boundary.
  - Hard surfaces: 0.55 / 0.45
  - Natural surfaces: 0.60 / 0.40
- **Edge Noise** — Adds irregularity to the fade boundary, preventing it from appearing as a clean stencil cut.
  - Hard surfaces (crisp edge): 0.1 / 0.2
  - Natural surfaces (ragged edge): 0.5 / 0.7
- **Edge Normal** — Softens how strongly the Normal Map reads near the boundary, preventing bump detail from cutting off abruptly at the edge.
  - Suggested range: 0.1–0.3

### Optional: UI Component

The following settings must be configured for your surface to appear in the player's UI:

- **Icon** — Path to an SVG icon or PNG representing your surface in the toolbar.
- **Group** — The menu your surface will appear in.
- **Priority** — The sort order of your surface within that panel. Lower numbers appear earlier.

### Optional: Spawnable Area

Set the placeholder surface you would like your custom surface to be used in the pool of that placeholders random spawning options, add a **Spawnable Area** component to your prefab.

- **Placeholders** — One or more placeholder surfaces.
- **Probability** (0–100) — The chance that your surface is used when the placeholder surface is propped. Lower values make spawning probabilistic.

: *Note: The Agriculture Surface 01 in the base game uses a Probability of 100 as a reference example.*

### Optional: Service Object

Associates the surface with a city service. The single dropdown is a reference to a ServicePrefab — one of the game's defined city services (Garbage, Parks, Industry, etc.). Adding this component signals to the game's simulation that placed instances of this surface contribute to or belong to that service.

This is used by the functional surfaces in the base game — Agriculture and Forestry surfaces are linked to the Industry service. A purely decorative surface would not need this component, or use only the Landscaping service if it is visible in the game's Landscaping menu.

### Optional: Unlockable

Controls when the surface becomes available to the player. The unlock check logic evaluates three things:

- Require All — A list of prefabs that must ALL be unlocked before this surface becomes available. Every entry in this list is a hard requirement. If any one of them is still locked, the surface stays locked.
- Require Any — A list of prefabs where at least ONE being unlocked is sufficient to satisfy this condition. If you populate this list, the surface stays locked until the player has unlocked at least one entry from it.
- Ignore Dependencies — By default this is unchecked, meaning the game automatically scans the prefab's own referenced assets (its dependencies) and adds any that are themselves unlockable as additional Require All conditions. For example, if your surface references a Service Object linked to an unlockable service, the surface would automatically inherit that service's unlock requirement. Checking Ignore Dependencies disables that automatic inheritance — only the entries you've explicitly put in Require All and Require Any are used.

: For a custom surface that should always be available to the player from the start, you can either leave the Unlockable component off entirely, or add it with both lists empty and Ignore Dependencies checked.

Remember to save your prefab frequently so you don't lost progress!

---

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

: *See also: [Asset Pipeline: Surfaces](https://cs2.paradoxwikis.com/Asset_Pipeline:_Surfaces)*
