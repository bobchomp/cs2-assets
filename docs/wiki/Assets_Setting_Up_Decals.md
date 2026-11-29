# Assets: Setting Up Decals

- Source: https://cs2.paradoxwikis.com/Assets:_Setting_Up_Decals
- This page was last modified on 27 April 2026, at 21:44.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%AE%BE%E7%BD%AE%E8%B4%B4%E8%8A%B1)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating decals. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

# Decal Render Properties

## Finding Your Mesh Render Prefab

Decal properties are controlled on the render prefab in the workspace once you have imported your decal. See [Asset Pipeline: Decals](https://cs2.paradoxwikis.com/Asset_Pipeline:_Decals) for specific details on how to set up the Decal meshes and textures.

To be able to set up our Decals and edit their properties, we need to find the imported mesh **Render Prefab**.

There are 2 ways to find your mesh’s Render Prefab:

1. Place your custom asset, which has the mesh assigned to it, in the editor worldspace.
  1. Find this asset in the “Object” section of the workspace panel.
  2. Expand the asset dropdown arrow to reveal the assigned mesh Render Prefabs.
  3. Select the Render Prefab you wish to set up emissives on to inspect it.
2. Open the Asset Browser.
  1. Select the category on the left panel “Render Prefabs”.
  2. Search for the name of your mesh, this is usually assigned to the Render Prefab if you have followed the import naming conventions correctly.
  3. Select your mesh Render Prefab, which will place it into the “Prefabs” section of the workspace panel, allowing you to inspect it.

## Decal Properties Component

[Image:  | file: AssetCreation_ExampleDecalProperties.png] — Caption: Decal Properties. — Image description (added during capture): Inspector for 'CSII-ParadoxModsLogoDecal - (CSII-ParadoxModsLogoDecal_d305f7c...) > ObjectMeshInfo'. OBJECT MESH INFO: Mesh = CSII-ParadoxModsLogoDecal Mesh; Position X 0.000 Y 0.000 Z 0.000; Rotation X 90.000 Y 0.000 Z 0.000; Require State = None. RENDER PREFAB: Name = CSII-ParadoxModsLogoDecal Mesh; Bounds Min (-2.500, -2.000, -2.301), Max (2.500, 2.000, 2.301); Surface Area 100.869; Index Count 132; Vertex Count 64; Mesh Count 1. DECAL PROPERTIES: Texture Area Min X 0.025 Y 0.063, Max X 0.975 Y 0.937; Renderer Priority 0; Layer Mask = Terrain, Roads, Buildings; Enable Infoview Color = unchecked. — Image description (added during capture): Inspector for 'CSII-ParadoxModsLogoDecal - (CSII-ParadoxModsLogoDecal_d305f7c...) > ObjectMeshInfo'. OBJECT MESH INFO: Mesh = CSII-ParadoxModsLogoDecal Mesh; Position X 0.000 Y 0.000 Z 0.000; Rotation X 90.000 Y 0.000 Z 0.000; Require State = None. RENDER PREFAB: Name = CSII-ParadoxModsLogoDecal Mesh; Bounds Min (-2.500, -2.000, -2.301), Max (2.500, 2.000, 2.301); Surface Area 100.869; Index Count 132; Vertex Count 64; Mesh Count 1. DECAL PROPERTIES: Texture Area Min X 0.025 Y 0.063, Max X 0.975 Y 0.937; Renderer Priority 0; Layer Mask = Terrain, Roads, Buildings; Enable Infoview Color = unchecked.

Now you have your mesh’s Render Prefab selected, we should be able to see the “Decal Properties” component which is usually automatically added whenever you follow the Import Settings from [Assets: Importing Decals](https://cs2.paradoxwikis.com/Assets:_Importing_Decals).

If you don’t see the component, we can use the “add component” button to set the required component.

- Click that button which opens a list of available components to add to a Render Prefab.
- search for “Decal Properties” and select it to apply it.

### Texture Area

The Min and Max’s ‘x’ and ‘y’ values are determining the position of the decal’s projection on the UV mapped surface. This is usually automatically assigned on import, but can be manually overridden if necessary.

### Render Priority

This value sets the stacking priority when rendering the decal. If other decal assets are stacked on top of one another, the priority sets which one is rendered on top, most visible to the camera.

### Layer Mask

This is a multi-select dropdown that sets which types of game surfaces will the decal project onto. By default Terrain, Roads and Buildings are selected.

### Enable Infoview Color

This checkbox allows the decal to be rendered with the color of the appropriate infoview if the asset has additional values set to it that correspond with a specific infoview. Usually this would remain unchecked.

# Decal Asset Properties

A decal is a static object prefab and does not require additional properties to function if it’s intended for decoration only.

You may add UI Object components and other components depending on your needs. Investigate existing decal prefabs to use them as examples for how to set up the decal how you desire.

For decals that would project onto a wall, or otherwise not downward you should rotate the mesh element’s ‘x’ rotation value in the meshes dropdown list on the asset.

---

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

: *See also: [Common Asset Editor Principles](https://cs2.paradoxwikis.com/Assets:_Common_Asset_Principles) for information on adding other asset components to your static object prefab.*
