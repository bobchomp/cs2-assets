# Asset Creation Guide

- Source: https://cs2.paradoxwikis.com/Asset_Creation_Guide
- This page was last modified on 30 July 2026, at 07:48.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%E5%88%B6%E4%BD%9C%E6%8C%87%E5%8D%97)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating assets. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

[Cities Skylines II](https://cs2.paradoxwikis.com/Cities_Skylines_II) enables the creation and import of a diverse range of assets. This section aims to provide details for each asset type and will be further developed.

# The Basics

## General Guidelines

#### Common Terminology in Cities: Skylines II

**Asset**<br> Asset can refer to numerous types of content created in the editor, usually referring to the complete, usable content. Assets are finalized game content which are ready to be published. However, it can be used interchangeably with ‘Prefab’ as an asset is often composed of different types of prefabs.

**Prefab**<br> Prefabs can refer to the building blocks of an asset, for example the imported meshes of a custom asset are all ‘mesh prefabs’ or ‘render prefabs’. The asset itself an ‘asset prefab’ and so on. While assets are usually tangible, placeable objects a prefab can be a file that only appears in the UI, or as a texture, or as some other form of non-tangible item in the wider capabilities of the editor.

**Component**<br> Components are specific containers found in the inspector panel on the right of the editor. They are added to and make up the data of assets and prefabs. There are many different types of components available, each for a different and specific use.

---

#### Naming Conventions Matter

The naming of your assets - whether the name of your FBX file, the mesh object, the object material, your textures or any other files used for importing - matter. The importer can only act on the information you provide to it in these naming conventions.

A typical asset name is formatted as follows: `<Theme>_<AssetName>_<Level>_<LotSize>_<Module>_<LOD>_<Material>`

- `<Theme>` - Current supported themes are “NA”, “EU” or no theme (leave it blank and don't have an _ before the assetname.)
- `<AssetName>` - is the actual asset name, CommercialHigh01 for example.<br>Beware of the numbering and the intentional abstinence of an underscore _ between name and number. Variations of a building often use a different ending number, this number is not considered by the pipeline and is part of the asset name itself.
- `<Level>` - is optional for spawnable buildings and can be L1 to L5 (usually only L1, L3 or L5). <br>It refers to the upgrade level of a building, C:SII supports 5 upgrades, usually 3 have their own assets, mid-levels are differently propped variations.
- `<LotSize>` - is optional and can be `#x#` where # is a number. <br>It refers to the grid dimension of the lot it fits in. For example 2x2, 2x4… etc
- `<Module>` - is optional and can be `Sub##` or `Ext##` where # is a number.<br>It refers to whether it is a base building or an Extension (extensions are additional buildings upgradable by the player in a preset location of the lot) or a Sub module (same as extension but placeable instead of preset to a specific location). For example Sub01, Ext03.
- `<LOD>` - is optional and is the intended LOD level for that asset. For example LOD1, LOD2
- `<Material>` - is optional and used with:
  - models (.fbx) to define the default desired material. For example: _Win for the window sub mesh. Check the sub mesh sections on a specific Asset Pipeline page.
  - textures (.png) to define the input texture slot. For example “_BaseColor”, “_ControlMask” etc...

For example: `NA_MyResidentialAsset01_L1_2x2.fbx` would be an appropriate naming convention for the main FBX of an asset.<br>If you need further examples, use the Asset Browser in the editor to find a built-in asset close to the intended use of yours to see how it is named.

---

#### Size, Scale, Triangle Count

- Common Sense approach is recommended when it comes to triangle count limits; while the editor does not have any hard-limit, it is important to optimize your assets as much as possible, depending on the size and use.
- As an asset creator, you should assess how the asset is intended to be used by players. Assets that are expected to be used often and more than once (zoned buildings, vehicles, vegetation/trees, props) should be optimised as much as possible, while balancing model accuracy. Assets such as service and signature buildings that will be used less often can afford a slightly higher triangle count.
- For example, zoned assets in the base game range from 3000 triangles to 95000 triangles, depending on their lot size and level, with a maximum of 6x6 cell lots and level 5. Some of the unique service buildings that are much bigger than the zoned building limit of 6x6 cells have over 100 000 triangles.
- Scale is 1:1 except when assets are enormous and need to be scaled down from their real-world counterparts to fit comfortably in game. The 1:1 scale is kept for the vertical axis to maintain the correct size compared to the characters. The average human height is considered 1.8m as a model reference.
- The System Units of the modelling software should be set to metric with 1 unit = 1 meter.
- Meshes can be modelled centered on the origin as the editor provides tools to move or rotate the mesh, enabling you to position it manually.
- Meshes must be FBX file format, 2018 version.

#### Texel Density

- Texel Density is not specified per asset category. Texel Density of an asset depends on the object that is being textured.
- When UV mapping you should aim to have a similar texel density for every UV island across the asset.
  - For complex shapes such as vehicles or larger buildings, it is contextual and depends on the art style of the asset.
  - Ideally, the priority on texel density should be given to the parts of the assets that are more important and visible most of the time from the player's perspective. You should avoid using very high texel density and too repetitive textures, or very low texel density that breaks the visual consistency of the asset compared to its surroundings. It is about finding the right balance.
  - If necessary, you can allocate a smaller texel density for elements that are less visible such as window frames, door handles or rain gutters.

---

#### Textures

- Texture sizes are outlined per asset category. To define the high quality texture standards for Cities Skylines II we recommend that these specifications are rarely exceeded, if at all.
- Textures should be 1:1 square ratio. Non-square textures are not supported.
- Textures should be a minimum of 512x512 pixels to be used by the virtual texturing process. Anything less than 512x512 is not supported. The maximum texture size is recommended not to exceed 4096x4096.
- Resolutions need to be powers of 2.
  - 512 x 512
  - 1024 x 1024
  - 2048 x 2048
  - 4096 x 4096
- Textures must be in .png file format.

---

# Asset Categories

The following pages contain detailed specifications and design best practices for each of the supported asset categories. This list will continue to expand.

#### Detailed Guidelines

- [Buildings](https://cs2.paradoxwikis.com/Asset_Pipeline:_Buildings) - instructions on the design principles and asset pipeline for buildings.
- [Decals](https://cs2.paradoxwikis.com/Asset_Pipeline:_Decals) - Asset pipeline and design guides for creating decals ready to import into the editor.
- [Props](https://cs2.paradoxwikis.com/Asset_Pipeline:_Props) - instructions on the design principles and asset pipeline for props.
- [Trees (Aging)](https://cs2.paradoxwikis.com/Asset_Pipeline:_Aging_Trees) - Asset pipeline and design guides for creating aging trees ready to import into the editor.
- [Surfaces](https://cs2.paradoxwikis.com/Asset_Pipeline:_Surfaces) - Asset pipeline and design guide for creating custom surfaces, preparing textures to import into the editor.

---

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*
