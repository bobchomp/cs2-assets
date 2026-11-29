# Assets: Setting Up Color Variations

- Source: https://cs2.paradoxwikis.com/Assets:_Setting_Up_Color_Variations
- This page was last modified on 27 April 2026, at 21:42.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%EF%BC%9A%E8%AE%BE%E7%BD%AE%E9%A2%9C%E8%89%B2%E5%8F%98%E5%8C%96)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

# Finding Your Mesh Render Prefab

Color Variations are controlled by the imported R-G-B channels of the ControlMask texture. See the [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide) for specific details on how to set up the ControlMask.

To begin controlling our color variations after we have finished importing an asset that has color variations assigned to those channel, we need to find the imported mesh **Render Prefab**.

There are 2 ways to find your mesh’s Render Prefab:

1. Place your custom asset, which has the mesh assigned to it, in the editor worldspace.
  1. Find this asset in the “Object” section of the workspace panel.
  2. Expand the asset dropdown arrow to reveal the assigned mesh Render Prefabs.
  3. Select the Render Prefab you wish to control the Color Variations on to inspect it.
2. Open the Asset Browser.
  1. Select the category on the left panel “Render Prefabs”.
  2. Search for the name of your mesh, this is usually assigned to the Render Prefab if you have followed the import naming conventions correctly.
  3. Select your mesh Render Prefab, which will place it into the “Prefabs” section of the workspace panel, allowing you to inspect it.

# Color Properties Component

Now you have your mesh’s Render Prefab selected, we can use the “add component” button to set the required component.

- Click that button which opens a list of available components to add to a Render Prefab.
- search for “Color Properties” and select it to apply it.

: *Note: The Color Properties component only needs to be assigned to the asset’s main mesh, and not to any LOD meshes. LODs automatically use the data on the main mesh’s Render Prefab.*

On this component, there are 3 expandable sections, randomness values, alpha random values and Color Source selection.

### Color Variations

[Image: Assets SetColorVariations.jpg | file: Assets_SetColorVariations.jpg] — Caption:  — Image description (added during capture): Editor screenshot: a green/white passenger train engine (EU_TrainPassengerEngine01 Mesh) selected; the inspector's COLOR PROPERTIES > Color Variations shows Channel 0 (colour picker open, HSV/RGB sliders), Channel 1 and Channel 2 swatches, Add item / Clear buttons, then Channels Binding, Variation Groups, Hue/Saturation/Brightness Randomness, Alpha 0/1/2 Randomness (all 0) and External Color Source = Brand. — Image description (added during capture): Editor screenshot: a green/white passenger train engine (EU_TrainPassengerEngine01 Mesh) selected; the inspector's COLOR PROPERTIES > Color Variations shows Channel 0 (colour picker open, HSV/RGB sliders), Channel 1 and Channel 2 swatches, Add item / Clear buttons, then Channels Binding, Variation Groups, Hue/Saturation/Brightness Randomness, Alpha 0/1/2 Randomness (all 0) and External Color Source = Brand.

#### Color Sets

- Each Color Variation element in the list represents one Color Set the asset can be colored at any time.
  - Color Sets are per instance. The same asset can have different Color Sets when they are spawned or placed.
  - Probability of Color Sets are distributed evenly across all assigned Color Sets.
  - If you want one specific Color Set to be used more than others, you can duplicate that Color Set.<br> For Example: An asset having 4 Color Sets, 2 of which are the same, the probability of spawning Color Sets becomes 50%, 25% and 25%.
  - You can duplicate, delete, re-arrange the order of Color Sets. These buttons are located on the top of each Color Set element in the list.
  - Color Sets contain three color variation channels to edit, rendered empty by default.
  - Clicking each color space will expand the menu to set up the color variations per channel.

#### Color Variations per Channel

- Setting Color Variations per channel on a specific Color Set:
  - There are two options to edit a color variation - you can directly edit via color wheel and circle, or use sliders below. You should combine the use of both for fine tuning the shading of the color you want.
  - By default, the layout has HSV. You can change this to RGB anytime you want.
  - HSV Layout is more intuitive and similar to any texture creating software:
    - H indicates Hue of the color,
    - S indicates Saturation,
    - V indicates Brightness,
    - A is used as a multiplier to the values of metal, roughness and coat on the asset’s MaskMap, where full transparency on the A channel is multiplying those imported values by 0 and fully opaque A is multiplying by 1. Any of the values between full transparency and fully opaque will multiply by a value between 0 and 1. <br> Effectively, this means 0 is completely reducing metal, roughness and coat channels to 0, so it appears matte, and 1 is applying the full, original values on the MaskMap as the creator intended.
  - Each channel has a HEX input. This is useful if you want that channel featuring a specific color shade, use an existing color shade from a different color channel or preset. You can select and copy paste HEX values between HEX IDs in-game. You can also copy and paste any value stored outside the game and paste them into the HEX box.

### Channels Binding

**Channels Binding:** - by default these channels align the color variations to the imported channel data on the ControlMask, where:

- Element 0 is the R channel
- Element 1 is the G channel
- Element 2 is the B channel
- Each element has a check box “Can Be Modified By External” when set, allowing that specific color channel to have its color variations overridden by external parameters. For example: the color variations from a company that would occupy the asset, a transport line color etc..

**Variation Groups:** - these are left empty.

### Color Randomness

- **Hue**-, **Saturation**-, and **Brightness Randomness:** - creates a variation range - based on the percentage value - applied to all color sets in the “Color Variations” list. For Example: a 5% variation can be applied to the saturation, where the colors could be up to 5% more saturated, or up to 5% less saturated than the specified colors in the set.

### Alpha Randomness

**Alpha 0**-, **Alpha 1**-, and **Alpha 2 Randomness:** - creates a variation range - based on the percentage value - applied to the asset.

- Alpha 0 affects the imported data for the metal channel.
- Alpha 1 affects the imported data for the roughness channel.
- Alpha 2 affects the imported data for the coat channel.

# Tips for Color Variations

- It is recommended to use simulation overrides and check your colors under different weather and time conditions. Cities: Skylines II is a PBR game, and as such the way an asset is rendered to the player depends on the environment conditions, unlike its predecessor.
- Rendering of rooftops and any surface looking directly up, will be more accentuated since they’re facing the sun all the time. Consider your color mask and values accordingly for surfaces like these.
- You can use color masks to vary different components of the building such as facade, rooftop, window frames, doors and so on.
- If you are making a pack of assets, try to be consistent with color masked areas and components.That will make color variations more convenient.

<br>

---

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding) ― See also: [Common Asset Editor Principles](https://cs2.paradoxwikis.com/Assets:_Common_Asset_Principles)* *Next suggested guide: [Setting Up Emissive](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Emissive)*
