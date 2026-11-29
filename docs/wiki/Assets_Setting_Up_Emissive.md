# Assets: Setting Up Emissive

- Source: https://cs2.paradoxwikis.com/Assets:_Setting_Up_Emissive
- This page was last modified on 9 July 2026, at 16:56.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%EF%BC%9A%E8%AE%BE%E7%BD%AE%E8%87%AA%E5%8F%91%E5%85%89)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

# Finding Your Mesh Render Prefab

Emissive lighting is controlled by the imported Emissive texture or textures depending on whether you have elected to have single emissive sources or multiple emissive sources. See the [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide) for specific details on how to set up the Emissive pipeline depending on your needs, or follow the following links to a specific asset's workflow:

- [Building's Textures workflow.](https://cs2.paradoxwikis.com/Asset_Pipeline:_Buildings#Textures)
- [Prop's Textures workflow.](https://cs2.paradoxwikis.com/Asset_Pipeline:_Props#Textures)

To be able to set up our emissives after we have finished importing an asset, we need to find the imported mesh **Render Prefab**.

There are 2 ways to find your mesh’s Render Prefab:

1. Place your custom asset, which has the mesh assigned to it, in the editor worldspace.
  1. Find this asset in the “Object” section of the workspace panel.
  2. Expand the asset dropdown arrow to reveal the assigned mesh Render Prefabs.
  3. Select the Render Prefab you wish to set up emissives on to inspect it.
2. Open the Asset Browser.
  1. Select the category on the left panel “Render Prefabs”.
  2. Search for the name of your mesh, this is usually assigned to the Render Prefab if you have followed the import naming conventions correctly.
  3. Select your mesh Render Prefab, which will place it into the “Prefabs” section of the workspace panel, allowing you to inspect it.

# Emissive Properties Component

Now you have your mesh’s Render Prefab selected, we should be able to see the “Emissive Properties” component which is usually automatically added whenever an emissive pipeline is used on import.

If you don’t see the component, we can use the “add component” button to set the required component.

- Click that button which opens a list of available components to add to a Render Prefab.
- search for “Emissive Properties” and select it to apply it.

: *Note: The Emissive Properties component only needs to be assigned to the asset’s main mesh, and not to any LOD meshes. LODs automatically use the data on the main mesh’s Render Prefab.*

### Single Emissive Source Pipeline

[Image: Assets SingleEmissiveSetup.jpg | file: Assets_SingleEmissiveSetup.jpg] — Caption: 

If you have imported with the Single Emissive source pipeline, this means all part of your imported asset that is emissive will be controlled with the 1 “single lights” element on the Emissive Properties component.

This element should already be set to a default state under ‘Element 0’. Expand Element 0 to see your parameters:

- **Preview State:** - not active.
- **Purpose:** - a dropdown list with all possible uses for an emissive texture. Usually you will choose from the simpler, static purposes. For Example: Decorative, NeonSign, EffectSource etc.. <br> Take a look at built-in example assets that are similar to your purpose to get an idea of an appropriate setting to use here.
- **Color:** - Emissive textures are ‘screen space’ emissive. This means they create a glow on screen that is a post-processing effect and not a physical light being rendered in the game world. The color you set here is the color of the glow of your emissive. Usually the game will try to apply the color that is on the majority of the imported emissive texture.
- **Intensity:** - Change the intensity of the bloom and glow of your emissive texture.
- **Luminance:** - not active.
- **Response Time:** - not usually active on single lights, affects the speed the light changes states. 0.00 set by default means there is no impact to speed.
- **Animation Index:** - only used by specific asset types. Check out built-in assets as examples.
- **Material ID:** - not active.

### Multiple Emissive Source Pipeline

[Image: Assets MultipleEmissiveSetup.jpg | file: Assets_MultipleEmissiveSetup.jpg] — Caption:  — Image description (added during capture): Editor screenshot of a train engine's EMISSIVE PROPERTIES: Single Lights Count 0, Multi Lights Count 7. Element 0: Purpose = Headlight_HighBeam, Color = light grey/white, Color Off = black, Intensity 1.244, Luminance 0.804, Response Time 0.000, Animation Index -1, Layer Id 5. Element 2: Purpose = RearLight, Color = red, Color Off = black, Intensity 6.516, Luminance 0.153, Response Time 0.000, Animation Index -1, Layer Id 15. Elements 1 and 3-6 collapsed. — Image description (added during capture): Editor screenshot of a train engine's EMISSIVE PROPERTIES: Single Lights Count 0, Multi Lights Count 7. Element 0: Purpose = Headlight_HighBeam, Color = light grey/white, Color Off = black, Intensity 1.244, Luminance 0.804, Response Time 0.000, Animation Index -1, Layer Id 5. Element 2: Purpose = RearLight, Color = red, Color Off = black, Intensity 6.516, Luminance 0.153, Response Time 0.000, Animation Index -1, Layer Id 15. Elements 1 and 3-6 collapsed.

If you have imported with the Multiple Emissive source pipeline, this means you’ve used EmissiveID texture to assign different parts of your imported asset to be recognized as different lights, and therefore listed as separate elements under “Multi Lights” on the Emissive Properties component.

Each separate light or listed element can be expanded to show:

- **Preview State:** - not active.
- **Purpose:** - a dropdown list with all possible uses for an emissive texture. Take a look at built-in example assets that are similar to your purpose to get an idea of an appropriate setting to use here. This can be quite complex to set up depending on the type of asset you are making. Do your best to emulate a built-in asset.
- **Color:** - Emissive textures are ‘screen space’ emissive. This means they create a glow on screen that is a post-processing effect and not a physical light being rendered in the game world. The color you set here is the color of the glow of your emissive. Usually the game will try to apply the color that is on the majority of the imported emissive texture.
- **Color Off:** - The sets a tint to the ‘off’ light when it’s not emissive due to its purpose. For Example: if you have a bright red light, when the asset is off and disconnected from electricity, the light would be a full red.
- **Intensity:** - Change the intensity of the bloom and glow of your emissive texture.
- **Luminance:** - not active.
- **Response Time:** - affects the speed the light changes states. 0.00 set by default means there is no impact to speed. Other values will slow down the time it takes to transition this light source’s state.
- **Animation Index:** - only used by specific asset types. Check out built-in assets as examples. Usually controls when the state of this light changes, based on its purpose and an accompanying animation curve.
- **Layer ID:** - automatically a set value based on the imported EmissiveID values that made each light source a unique ID value.

<br>

### Animation Curves

- Usually accompanying the Multiple Emissive Source set up.
- At least one element is usually assigned to dictate the cadence of at least one of the light sources changes state.

: For Example: traffic lights, passenger airplanes, private vehicles etc

<br>

---

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding) ― See also: [Setting Up Color Variations](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Color_Variations)* *Next suggested guide: [Common Asset Editor Principles](https://cs2.paradoxwikis.com/Assets:_Common_Asset_Principles)*

|  | *End of Official Guide* |
| --- | --- |

<br>

## Community-Made Guides

Additional community-made pages may expand on this topic. To contribute, create a page and add the category

`[[Category:Community-made emissive guides]]`.

*Community-made guides are contributed by players and creators and may vary in accuracy or completeness.*

[Applying Animation Curves to Multiple Emissive Light Sources](https://cs2.paradoxwikis.com/Applying_Animation_Curves_to_Multiple_Emissive_Light_Sources)

<br>
