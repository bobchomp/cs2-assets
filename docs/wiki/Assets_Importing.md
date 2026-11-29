# Assets: Importing

- Source: https://cs2.paradoxwikis.com/Assets:_Importing
- This page was last modified on 25 April 2026, at 07:50.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%EF%BC%9A%E5%AF%BC%E5%85%A5)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating and importing assets. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

# Importing

Importing allows you to bring your custom creations into the game. For assets featuring custom mesh and textures, the pipeline is largely universal, with certain variations or extra steps for some types of assets. This wiki will be updated with more information for specific variations on the import process later.

Importing is handled via the Asset Importer tool.

## Preparation

In order to use the Asset Importer, first you need to set your import directories - Project Root and Asset Folder(s).

#### Project Root Directory

---

Project Root Directory is a central location where all of your ready-to-import custom asset files are located.

- We recommend using the name ‘ProjectFiles’ for the Root Directory.
- You can create this folder in any location on your PC, it is recommended to create it on a hard drive where you have sufficient space to store large files.

#### Asset Folder Directory

---

Meshes and textures that need to be imported should be placed inside an Asset Folder, which in turn is located in the Project Root.

- It is required to keep your Project Root directory clean and use ‘Asset Folder’ sub folders for each custom asset.
- The folder structure per asset or multiple assets depends on how you are importing custom assets - as some types of assets will require additional files, or less files due to [Texture Sharing](https://cs2.paradoxwikis.com/Assets:_Texture_Sharing), or different import settings.
- Folder names should match the name and naming conventions of the main mesh within it. The name is used as the imported asset’s prefab name.

[Image:  | file: Assets_Importer1.jpg] — Caption: Example import of an asset and its Windows file directory. <br> **Folder structure for a single asset import**<br> If you are importing one asset, you should put all relevant files (setting files, textures, main and LOD meshes and all sub meshes) into the Asset Folder, located in ProjectFiles. .

[Image:  | file: Assets_Importer2.jpg] — Caption: Example import of three batch imported assets and their Windows file directories. Notice the lack of textures in two folders, as we use texture share. <br> **Folder structure for multiple asset (batch) import**<br> You can import multiple assets at once. Create a sub folder inside ProjectFiles to be used as a ‘parent’ folder for the batch. Inside this parent folder create individual Asset Folders for each of the assets you wish to include in the batch import. Each Asset Folder should have all relevant files (setting files, textures, main and LOD meshes and all sub meshes) inside it for that single asset.

## Using Asset Importer

In the editor, click on the Asset Importer button in the bottom-center of your screen.

- Locate your desired folder in Project root directory in the Asset Importer menu and click Select Directory - this example uses the folder **ProjectFiles** as the Project Root.
- Locate your custom asset folder in Assets folder container in the Asset Importer menu and click Select Directory - this example uses the folder **ExampleAsset**.

This will give you a list of all assets to be imported, including setting files.

For batch importing, select the parent folder of the batch to use as the Asset Folder.

### Import Seed

---

The Import Seed is an alphanumeric string generated from several factors tied to the location of your Project Root directory. Every creator will have a different Import Seed, and if you change machines, or change the location of your Project Root, you will generate a new seed.

The seed helps produce the unique serialization (also known as GUID) that distinguishes one asset from another. This serialization is determined by the import seed, your asset and file naming conventions, and several other factors.

To keep your assets unique from those made by others, you should not share your default import seed. However, if you're collaborating on the same asset with a group of creators, the group can agree on a new random seed and share it across all editors. This ensures that updated meshes or textures created by one collaborator generate the same serialization for everyone else, allowing updates between collaborators without creating an entirely new serialization.

For futureproofing yourself, best practice would be to record the import seed for each of your assets, just in case in the future you need to come back and update an asset which was created on an older computer or different Project Root directory.

### Prefab Presets

---

This option allows you to conveniently add components to the new asset prefab you are creating.

- **No Preset** is used to only import a mesh without applying it to an asset prefab. This is useful for creating an asset from scratch, or when re-importing a previously imported mesh that you wish to update.
- **Building** preset only adds bare minimum components allowing you to add or customize the prefab parameters yourself.
- **Signature, City Service, Spawnable** (Growable), **Building Extension** and **City Service Extension** presets allow you to import an asset with only components associated with the selected preset. This saves time from selecting an existing asset, then deleting components such as effects, props, lanes and surfaces.
- **Static Object** is used for props or most sub objects
- **Aging Tree** is used for trees requiring the different growth states and the correct vegetation shader for branches and leaves.
- **Simple Plant** is used for small vegetation and plants.
- **Existing Prefab in Project** allows you to choose a template from an existing asset in the list, which will apply all components that asset had, except for propping related components.

You can use any of the above presets with batch imports. Imported assets will all share the same components.

### Import Settings

---

Import Settings determine certain functions that need to be assigned during the import process. These values are generally automatically populated from the asset’s settings.json file within its Asset Folder. While it is good to check that information was correctly taken from the settings file, remember that texture sharing details are not shown in this section.

### Importing while using Texture Sharing

---

If you intend on using Texture Sharing please see [Assets: Texture Sharing](https://cs2.paradoxwikis.com/Assets:_Texture_Sharing) for information on setting this up. When importing with Texture Sharing you should verify that your main mesh’s textures are properly listed in the import panel before proceeding to the next step.

If set up correctly, you will see a list of files that will be imported by the game.

- For a conventional asset, the list should contain all meshes, sub meshes, textures and setting files.
- If you are batch importing, you will have the same complete list but for all the assets that will be imported.

Any textures you have set to be shared will be listed under settings.json file.

: *Note: If you individually import assets that share textures, you may notice the interior window effect will go dark for the session. A restart fixes this issue.*

### Final Checks and Import

---

Before hitting the Import button, it is recommended to give one last look to the Asset directory files and make sure no texture or mesh is skipped.

If everything is set, click the Import button and the game will start importing your custom content. The average time of importing process depends on the triangle count of the asset being imported, the number of assets and their meshes, and your hardware. Usually, it takes a couple of seconds. While the editor is importing, the import button will be greyed out.

Once the import is complete, if it is a single asset and you picked a prefab preset other than No Preset, you should be able to immediately place the asset in the editor world space. For batch imports the last imported asset becomes active and placable immediately. You can browse the other imported assets from that batch in the asset browser and place them too.

### Re-importing

---

It might be necessary to adjust a fix or the texture on your mesh, requiring a replacement. The process of updating a mesh is pretty much identical to importing a new one from scratch. Re-importing requires the contents of the import Asset Folder to be virtually identical to the original import. If there are missing or new files, or files with name changes, the editor can’t replace an imported file it doesn’t recognise.

- Export your mesh from your 3D program to the asset folder and overwrite the old one.
- Launch the game and open the editor.
- Do not place or interact with assets or prefabs.
- Go directly to Asset Importer and select the asset folder.
- Only use the **No Preset** Prefab Preset, then click Import. This will re-import a new mesh, overriding the old one, as long as the import seed and naming conventions of all files are exactly the same as the previous version.
- The mesh’s RenderPrefab components and values are expected to be carried over.
- Place the updated asset then save.
- It is recommended to restart the game once meshes are replaced.

# Imported Files

#### Warning for Locally Saved Files

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] | **Warning** <br> It is **very important** to not change the structure or location of any files and folders that are created in your ***ImportedData*** folder. Any moving of files must be *done with care* as you can cause the editor to be unable to trace all required files when it needs to package assets. |
| --- | --- |

Custom assets and prefabs are saved in: `C:\Users\<Username>\AppData\LocalLow\Colossal Order\Cities Skylines II\ImportedData\`

: *Note: Imported custom meshes and textures will be saved inside a sub folder in `ImportedData`. The sub folder will be named with an ID string related to your Import Seed.*

When files are created during the import process, the editor adds an ID string as a suffix to the imported naming conventions. This ID string is important to keep in the filenames and internal names because it prevents serialisation collisions. Do not rename any imported files.

In this beta version of the editor, when you duplicate prefabs or assets that reference another mesh’s render prefabs, or when an asset does not have any render prefabs of its own, the [internal name](https://cs2.paradoxwikis.com/Editor:_Asset_and_Prefab_Inspector#Name), the filenames, and the folder name inside `ImportedData` are all created without an ID string. Some other assets are also saved in this way.

Because these files do not include the appended ID string, it is recommended that you make their naming conventions as unique as possible. You may also want to create your own random ID string and add it to the end of these names.

Doing this will help prevent serialisation collisions.

#### Common File Extensions

Some of the file extensions you may see created within `ImportedData` are:

- `.cid`
- `.Prefab`
- `.loc`
- `.Surface`
- `.Texture`
- `.Geometry`

Assets should not be shared as individual or unpackaged files of the types listed above, as they have not been processed for Virtual Texturing. Assets should only be shared when packaged into a `.cok` file.

: *See also: [Assets: Package, Share and Upload](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload)*

<br>

---

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

: *Next suggested guide: [Setting Up Color Variations](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Color_Variations)*
