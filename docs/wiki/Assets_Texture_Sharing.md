# Assets: Texture Sharing

- Source: https://cs2.paradoxwikis.com/Assets:_Texture_Sharing
- This page was last modified on 25 April 2026, at 06:16.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%EF%BC%9A%E7%BA%B9%E7%90%86%E5%85%B1%E4%BA%AB)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

## Texture Sharing

Texture sharing allows you to re-use the same texture set across multiple assets, without duplicating any file. While it is great to use to keep asset upload sizes lower, it is worth keeping the following limitations and best practices in mind:

- A whole set of textures, (BaseColor, ControlMask, etc…) should be shared, not individual textures.
- Sharing textures is most optimised for the game when the assets sharing textures are shown together in the camera’s render view at the same time. That way:
  - A sub building or extension can share textures with the main asset as they are usually placed together.
  - Props on a building it shares textures with are rendered in the same view.
- LOD1 should share textures with the main mesh, as the textures don’t need to change based on zoom levels. Instead virtual texturing can optimize between the main mesh and LOD1.

For texture sharing, you need to create a .json configuration file named `settings.json`. Most text editors should be able to do this, you can simply create a .txt file and change the file extension.

The .json file should be located inside the Asset Folder of the asset that requires the texture sharing. The overall layout of texture file path entries follows this convention, where `"SharedTo_Texture.png"` is the texture you wish to create by using the `"SharedFrom_Texture.png"` as a reference:

```
"SharedTo_Texture.png": "SharedFrom_Texture.png"
```

The path for `"SharedFrom_Texture.png"` should always been using Relative Pathing, not absolute pathing.

## settings.json Examples

### Example 1

**LOD1 Shares the Main Textures**

If you are using texture sharing for LOD1 meshes, both main mesh, its textures and LOD1 meshes are in the same Asset Folder. A `settings.json` should also be included in the Asset Folder with the following configuration:

```
{
  "sharedAssets": {
    "ExampleAsset_LOD1_BaseColor.png": "ExampleAsset_BaseColor.png",
    "ExampleAsset_LOD1_ControlMask.png": "ExampleAsset_ControlMask.png",
    "ExampleAsset_LOD1_Emissive.png": "ExampleAsset_Emissive.png",
    "ExampleAsset_LOD1_MaskMap.png": "ExampleAsset_MaskMap.png",
    "ExampleAsset_LOD1_Normal.png": "ExampleAsset_Normal.png"
 }
}
```

### Example 2

**Main Mesh, and LOD1 both Share Textures from Another Mesh**

When wishing to import “ExampleAsset01” and using the textures from “ExampleAsset02” use the following structure.

Make sure the textures in the `"SharedFrom_Texture.png"` position (in this case the textures from “ExampleAsset02”) are using Relative Pathing to find the correct path.

The `settings.json` should be placed inside the Asset Folder for “ExampleAsset01”.

```
 {
  "sharedAssets": {
    "ExampleAsset01_BaseColor.png": "../ExampleAsset02/ExampleAsset02_BaseColor.png",
    "ExampleAsset01_ControlMask.png": "../ExampleAsset02/ExampleAsset02_ControlMask.png",
    "ExampleAsset01_Emissive.png": "../ExampleAsset02/ExampleAsset02_Emissive.png",
    "ExampleAsset01_MaskMap.png": "../ExampleAsset02/ExampleAsset02_MaskMap.png",
    "ExampleAsset01_Normal.png": "../ExampleAsset02/ExampleAsset02_Normal.png",
    "ExampleAsset01_LOD1_BaseColor.png": "../ExampleAsset02/ExampleAsset02_BaseColor.png",
    "ExampleAsset01_LOD1_ControlMask.png": "../ExampleAsset02/ExampleAsset02_ControlMask.png",
    "ExampleAsset01_LOD1_Emissive.png": "../ExampleAsset02/ExampleAsset02_Emissive.png",
    "ExampleAsset01_LOD1_MaskMap.png": "../ExampleAsset02/ExampleAsset02_MaskMap.png",
    "ExampleAsset01_LOD1_Normal.png": "../ExampleAsset02/ExampleAsset02_Normal.png"
  }
 }
```

### Example 3

**Main Mesh, LOD1 and LOD2 all Share Textures from Another Mesh**

When wishing to import “ExampleAsset01” and using the textures from “ExampleAsset02” for the main mesh, the LOD1 mesh and have LOD2 mesh use the textures from LOD2 of “ExampleAsset02”, use the following structure.

Make sure the textures in the `"SharedFrom_Texture.png"` position (in this case the textures from "ExampleAsset02") are using Relative Pathing to find the correct path.

The `settings.json` should be placed inside the Asset Folder for “ExampleAsset01”.

```
 {
  "sharedAssets": {
    "ExampleAsset01_BaseColor.png": "../ExampleAsset02/ExampleAsset02_BaseColor.png",
    "ExampleAsset01_ControlMask.png": "../ExampleAsset02/ExampleAsset02_ControlMask.png",
    "ExampleAsset01_Emissive.png": "../ExampleAsset02/ExampleAsset02_Emissive.png",
    "ExampleAsset01_MaskMap.png": "../ExampleAsset02/ExampleAsset02_MaskMap.png",
    "ExampleAsset01_Normal.png": "../ExampleAsset02/ExampleAsset02_Normal.png",
    "ExampleAsset01_LOD1_BaseColor.png": "../ExampleAsset02/ExampleAsset02_BaseColor.png",
    "ExampleAsset01_LOD1_ControlMask.png": "../ExampleAsset02/ExampleAsset02_ControlMask.png",
    "ExampleAsset01_LOD1_Emissive.png": "../ExampleAsset02/ExampleAsset02_Emissive.png",
    "ExampleAsset01_LOD1_MaskMap.png": "../ExampleAsset02/ExampleAsset02_MaskMap.png",
    "ExampleAsset01_LOD1_Normal.png": "../ExampleAsset02/ExampleAsset02_Normal.png",
    "ExampleAsset01_LOD2_BaseColor.png": "../ExampleAsset02/ExampleAsset02_LOD2_BaseColor.png",
    "ExampleAsset01_LOD2_ControlMask.png": "../ExampleAsset02/ExampleAsset02_LOD2_ControlMask.png",
    "ExampleAsset01_LOD2_Emissive.png": "../ExampleAsset02/ExampleAsset02_LOD2_Emissive.png",
    "ExampleAsset01_LOD2_MaskMap.png": "../ExampleAsset02/ExampleAsset02_LOD2_MaskMap.png",
    "ExampleAsset01_LOD2_Normal.png": "../ExampleAsset02/ExampleAsset02_LOD2_Normal.png"
  }
 }
```

: *Note: Above, LOD2 of "ExampleAsset01" is sharing textures from the LOD2 of "ExampleAsset02" which would be in the same relative location as the other textures.*

Based on these examples, you can create your own configuration files.

## Important Notes to Remember

- Texture sharing during the import process occurs per Asset Folder.
- Pathing should be relative.
- Batch import supports texture sharing.
- Batch import supports assets with shared textures located in different directories.
- Assets and meshes that share textures must be packaged in the same `.cok` file. You cannot share textures across different packages.
- You cannot share textures with any built-in assets.
- If you individually import assets that share textures, you may notice the interior window effect will go dark for the session. A restart fixes this issue.

When in the Asset Importer, on selecting your Asset Folder you will see a list of files that will be imported by the game. For a conventional asset, the list should contain all meshes, sub meshes, textures and setting files. If you are batch importing, you will have the same complete list but for all the assets that will be imported.

The list of `"SharedTo_Texture.png"` textures will be listed under settings.json file.

Verify that your textures are properly listed before proceeding to import.

<br>

---

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

: *See also: [Assets: Importing](https://cs2.paradoxwikis.com/Assets:_Importing)*
