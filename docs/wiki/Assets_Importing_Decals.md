# Assets: Importing Decals

- Source: https://cs2.paradoxwikis.com/Assets:_Importing_Decals
- This page was last modified on 27 April 2026, at 21:32.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E5%AF%BC%E5%85%A5%E8%B4%B4%E8%8A%B1)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating decals. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

# Importing Decals

Importing Decals requires additional information to be used alongside the instructions found in [Assets: Importing](https://cs2.paradoxwikis.com/Assets:_Importing). Before you complete your [final checks and import](https://cs2.paradoxwikis.com/Assets:_Importing#Final_Checks_and_Import) let’s look at how your [Import Settings](https://cs2.paradoxwikis.com/Assets:_Importing#Import_Settings) should look.

## Import Settings

### Required Settings

[Image: AssetCreation ExampleDecalImport.png | file: AssetCreation_ExampleDecalImport.png] — Caption:  — Image description (added during capture): Asset Importer window. Project root: ../ProjectFiles. Assets folder: ../CSII-ParadoxModsLogoDecal. Files listed: CSII-ParadoxModsLogoDecal.fbx, CSII-ParadoxModsLogoDecal_BaseColor.png, CSII-ParadoxModsLogoDecal_MaskMap.png, CSII-ParadoxModsLogoDecal_Normal.png, settings.json. Import seed: RandomSeed. Prefab preset: Static Object. Import Settings > SURFACEPOSTPROCESSOR: materialTemplate = DefaultDecal. Buttons: Save Settings, Import. — Image description (added during capture): Asset Importer window. Project root: ../ProjectFiles. Assets folder: ../CSII-ParadoxModsLogoDecal. Files listed: CSII-ParadoxModsLogoDecal.fbx, CSII-ParadoxModsLogoDecal_BaseColor.png, CSII-ParadoxModsLogoDecal_MaskMap.png, CSII-ParadoxModsLogoDecal_Normal.png, settings.json. Import seed: RandomSeed. Prefab preset: Static Object. Import Settings > SURFACEPOSTPROCESSOR: materialTemplate = DefaultDecal. Buttons: Save Settings, Import.

Import Settings determine certain functions that need to be assigned during the import process. These values are generally automatically populated from the asset’s settings.json file within its Asset Folder. While it is good to check that information was correctly taken from the settings file, remember that texture sharing details are not shown in this section.

Your `settings.json` should be included in the Asset Folder with the following configuration:

```
{
    "SurfacePostProcessor": {
        "materialTemplate": "DefaultDecal"
    }
}
```

This tells the importer to apply the decal shader to your asset.

<br> An alternative method can be done in the editor itself:

- In the Asset Importer panel expand the “Import Settings” container.
- In the “Add Settings” drop down select “SurfacePostProcessor”
- Under the new dropdown “Add Component” select “materialTemplate”
- In the text box next to “materialTemplate” type exactly “DefaultDecal”
- Save Settings, which writes the settings information to your asset’s `settings.json`.

### Optional Settings

The following settings are for advanced creators and can only be written into your `settings.json`:

```
{
    "SurfacePostProcessor": {
        "materialTemplate": "DefaultDecal",
        "floatProperties": {
            "_NormalOpacity": 0
        }
    }
}
```

Adding "floatProperties" and the "_NormalOpacity" value allows you to set the opacity of the imported normal map between a scale of 0-1.

- 1 uses the normal map from the imported asset.
- 0 reduces the opacity of the normal map to 0, effectively removing it.

<br>

---

: *Return to: [Assets: Importing](https://cs2.paradoxwikis.com/Assets:_Importing)*

: *See also: [Asset Pipeline: Decals](https://cs2.paradoxwikis.com/Asset_Pipeline:_Decals)*

: *Next suggested guide: [Setting Up Decals](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Decals)*
