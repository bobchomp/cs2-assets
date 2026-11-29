# Assets: Package, Share and Upload

- Source: https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload
- This page was last modified on 25 April 2026, at 07:51.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%EF%BC%9A%E6%89%93%E5%8C%85%E3%80%81%E5%88%86%E4%BA%AB%E4%B8%8E%E4%B8%8A%E4%BC%A0)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating packaged .cok files. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

This page takes you through the basics of saving an asset, packaging and sharing to Paradox Mods.

# Finalising Assets For Upload

Once you have [imported](https://cs2.paradoxwikis.com/Assets:_Importing) your assets, set up your meshes as desired, and ensured your assets are [decorated and game-ready](https://cs2.paradoxwikis.com/Assets:_Common_Asset_Principles), you are ready to do a final save and prepare to upload them to Paradox Mods!

#### Important Considerations before Uploading

- Texture sharing assets *must* be packaged together.
- Understand the difference between propping with local assets and subscribed assets.
- Think of a single asset as a collection of dependencies that make up the final asset.

*See also: [Important Texture Sharing Information](https://cs2.paradoxwikis.com/Assets:_Texture_Sharing#Important_Notes_to_Remember), [Understanding How Dependencies Work](https://cs2.paradoxwikis.com/Assets:_Common_Asset_Principles#Understanding_How_Dependencies_Work)*

#### Methods for Uploading to Paradox Mods

There are **two** pipelines to choose from when finalising your assets:

| **[Method 1:**Share Direct to Paradox Mods**](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload#Method_1:_Share_Direct_to_Paradox_Mods)** | *or* | **[Method 2:**Package, Test Locally, *then* Share**](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload#Method_2:_Package,_Test_Locally,_then_Share)** |
| --- | --- | --- |

| • Best for casual, or beginner creators<br>• Publishes your asset immediately<br>• Quickest, direct upload method | • For advanced creators.<br>• Allows full local testing before upload<br>• Good for testing large and complex asset packs |
| --- | --- |

: *See also: [Updating a Previously Shared Asset](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload#Updating_a_Previously_Shared_Asset)*

# **Method 1:** Share Direct to Paradox Mods

[Image: Assets ShareFromWorkspace.jpg | file: Assets_ShareFromWorkspace.jpg] — Caption: 

For most users, this method will be the easiest and most straightforward way to share your assets and prefabs to Paradox Mods.

- Either place your asset in the editor world space or select your prefab from the asset browser so it appears in the workspace.
- Next, locate the asset you want to upload. If you are uploading multiple assets to the same mod listing, selecting any one of them is fine.
- Click the context menu (⋯) beside the asset name and choose **Share**. <br>This will open the Build Package Panel on the right.

: *Note: assets have to be saved before they can be shared. If you haven’t saved your asset you will be prompted to before the Build Package Panel is shown.*

## Build Package Panel

The Build Package Panel displays all of the selected asset’s dependencies and any dependent assets (assets that use the one you’ve selected). Assuming you have followed best practices for naming conventions, it will be clear which dependencies are assigned to each asset.<br> Each listed item is a different prefab or dependency used by your selected asset, from the respective locations in `ImportedData`. The Build Package Panel displays filenames instead of the internal prefab name, and as discussed in [Assets: Importing - Imported Files](https://cs2.paradoxwikis.com/Assets:_Importing#Imported_Files), most local filenames will show some form of ID string added as a suffix to the original name. <br> Appended, in brackets, to the filenames after the ID string is the asset type. Some common asset types are:

- `(PrefabAsset)` - usually the asset itself, render prefabs or another basic prefab.
- `(GeometryAsset)` - data for geometry of the imported mesh.
- `(TextureAsset)` - data for the imported textures.
- `(SurfaceAsset)` - data referencing the imported geometry and textures.
- `(LocaleAsset)` - localisation files for in-game texts.
- `(ImageAsset)` - usually thumbnail asset, unlock pop up images or other imported/available image files.

The initial list is automatically populated by the editor, and should have picked all related files for your asset. <br> Widen the Build Package Panel if it helps to see the full length of the filenames listed.

### Picking Files to Package

- **Packaging a Single Asset** [Image: Assets BuildPackageAssets dependency.jpg | file: Assets_BuildPackageAssets_dependency.jpg] 
  - For a single asset, check that all listed items are directly related to your chosen asset, including any local dependencies and their own dependencies. Be careful to check for any other local assets you don’t wish to include.
    - If you see other, unwanted assets, investigate how they are being used by your asset, and remove them.
  - To double check that all related files and prefabs have been correctly picked for packaging, open the **Add Asset** dropdown and search for the common part of the filename shared by your asset’s imported files (from your naming convention).
    - If the search returns items, review them and select any that are directly related to the asset. Continue selecting related files until no more appear in the search or you are satisfied that all necessary items have been included.
    - If the search lists no results, then you can be sure all related files have been picked for packaging.

- **Packaging Multiple Assets** [Image: Assets BuildPackageAssets nodependency.jpg | file: Assets_BuildPackageAssets_nodependency.jpg] 
  - Use the previous steps under **Packaging a Single Asset** to check your initial asset has correctly picked all related files for packaging.
  - When you wish to add another asset to the Build Package list, open the **Add Asset** dropdown and search for the filename of the new asset.
  - The best practice is to find the `(PrefabAsset)` for the new asset - making sure you aren’t selecting the `(PrefabAsset)` for the asset’s meshes. By selecting the correct file, all of the new asset’s dependencies, including the mesh `(PrefabAsset)`s should be automatically picked.
  - Check the picked items list again, following the same methodology for choosing single assets.
  - Repeat this process until you have selected all the assets you wish to upload to the same mod listing.

### Mod and DLC Dependencies

[Image: Assets BuildPackageContent.jpg | file: Assets_BuildPackageContent.jpg] — Caption: 

- If your asset is using subscribed assets, the game will automatically add the mod listing that contains the subscribed asset under **Mod Dependencies**.
- If your asset is using items from a game pack, whether a Creator Pack or Expansion, the packs will be listed under **DLC Dependencies**.

If you’ve confirmed all your desired assets, the correct related dependencies and the Mod and DLC Dependencies are set, you can click the **Build Package**. Building the package may take some time depending on the number and type of assets to be included.The game may appear to be unresponsive during this process. Please wait until the build finishes. Once your package is built, the Build Package Panel will automatically close and open the Upload Asset Panel.

## Upload Asset Panel

[Image: Assets Sharing.jpg | file: Assets_Sharing.jpg] — Caption: 

Upload Asset panel provides options that help you with publishing and creating the information for your Paradox Mods mod details page.

#### Asset Thumbnail

The large image at the top of the panel can be clicked on to open the image select tool. This allows you to browse any supported images that are located in your `C:\Users\<Username>\AppData\LocalLow\Colossal Order\Cities Skylines II\` directory.

- The image you select will be used as the thumbnail on Paradox Mods.
- Recommended to be minimum: 512x512 pixels
- Recommended to be maximum: 1024x1024 pixels
- Recommended format to be `.jpg`.
- The maximum size of the thumbnail is 2MB.
- Thumbnails are encouraged to be 1:1 ratio.
  - Any non-square image used will be cropped to size to fit a 1:1 preview.

*Note: if any of the packaged files had DLC prerequisites the DLCs are listed below the thumbnail image.*

#### Asset Upload Texts

- **Asset Name**
  - This will be the name of your mod page on Paradox Mods.
  - Asset name has a maximum of **60** characters.
  - While you can be creative with your asset names, it is encouraged to keep the name of your mod upload concise and compact.
- **Update previously shared asset** checkbox allows extra steps if you are uploading a new version on an asset previously shared to Paradox Mods.<br> *See: [Updating a Previously Shared Asset](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload#Updating_a_Previously_Shared_Asset) for a more detailed approach.*
- **Short Description**
  - Descriptive text that is shown when users browse Paradox Mods via in-game browser.
  - Appears as the preview text on the rich embed.
  - Short Description can be no more than 200 characters long.
- **Long Description**
  - The main descriptive text of your asset.
  - The Long Description can be up to 20,000 characters long. We encourage you to be conservative with your text.

#### Optional Links

- **Forum Link**
  - Create a post in the [User Mods](https://forum.paradoxplaza.com/forum/forums/cities-skylines-2-user-mods.1170/) sub-forum on the Paradox Forums to allow players to interact with you, and leave feedback in the comments. They appear under your mod’s description in Paradox Mods.
  - If you use the same forum link for all your assets, the comments will also be shared across any asset that is referring to the forum link.
- **External Links**
  - Paradox Mods pages support a variety of external links, including social media, donation and GitHub. You can add multiple external links as you like.

#### Additional Parameters

- **Screenshots**
  - You can add up to 10 screenshots.
  - Recommended format to be `.jpg`.
  - The maximum size of an individual screenshot is 2MB.
- **Additional Tags**
  - The editor will attempt to assign the tags it considers apply to your asset, or collection of assets up to a total of 10.
  - The beta implementation of the **add tag** dropdown is a simple, unordered and unstructured list.
  - We recommend visiting [My uploaded mods](https://mods.paradoxplaza.com/uploaded) on Paradox Mods web, editing your mod page once it’s uploaded, and using the *choose tags* dropdown under the **Name** tab. This list will be structured to reflect the layout in the side panel of Paradox Mods.
  - You can add up to 10 tags to your mod page. Tags appear on the right side panel of the platform and allows users to filter content based on their search preferences. Use relevant tags to keep browsing clear and accurate for other players.
- **Additional Assets:** - Lists the items that are packaged ready to be shared. This list can no longer be edited at this point.
- **Mod Dependencies:** - Automatically filled based on packaged assets’ dependencies of subscribed mods.
- **Visibility Settings:** - Set the visibility of your asset mod. Any user can have:
  - 3 *Private* mods, each with up to 5 users assigned access. Access is set using the pen icon on a mod through Paradox Mods web.
  - 5 *Unlisted* mods. Anyone can access them with a link, they don’t show in search results.
  - *Public* is the default setting.
- **Keep intermediate files** - allows you to keep a backup of the packaged `.cok` and source, unpackaged files used in this upload.
  - The backup will be kept in `C:\Users\yourname\AppData\LocalLow\Colossal Order\Cities Skylines II\.packages`
    - Unpackaged backup files located here will not be loaded by the game.
    - Packaged backup `.cok` files located here will be loaded by the game as ‘read-only’ - they will only appear in the *Packages* container in the Workspace

### Submit and beyond

Once everything is set, you can click **submit** and your package will be uploaded to Paradox Mods. Submitting the asset completes your operations in the editor, you can safely close the game.

It is recommended to remove all of the local files used in your upload that are located in `C:\Users\yourname\AppData\LocalLow\Colossal Order\Cities Skylines II\ImportedData` and the sub folders it contains. This is to prevent any collisions with your upload if you choose to subscribe to it. <br> In general it is best to move them **outside** of the `C:\Users\yourname\AppData\LocalLow\Colossal Order\Cities Skylines II\` directory.

# **Method 2:** Package, Test Locally, then Share

This method is more complex, for advanced creators. It allows a creator to separate the process of packaging and sharing. This would mean you can package an asset, test out the resulting `.cok` file locally before uploading it. A lot of the processes will be very similar to [Method 1](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload#Method_1:_Share_Direct_to_Paradox_Mods) and will be referred to when necessary. Let’s begin.

[Image: Assets PackageFromWorkspace.jpg | file: Assets_PackageFromWorkspace.jpg] — Caption: 

- Either place your asset in the editor world space or select your prefab from the asset browser so it appears in the workspace.
- Next, locate the asset you want to package. If you are packaging multiple assets to the same `.cok` file, selecting any one of them is fine.
- Click the context menu (⋯) beside the asset name and choose **Package**. <br>This will open the Build Package Panel on the right.

: *Note: assets have to be saved before they can be packaged. If you haven’t saved your asset you will be prompted to before the Build Package Panel is shown.*

## Package…

This step is the same as in [Method 1](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload#Method_1:_Share_Direct_to_Paradox_Mods). Refer to the instructions and information found in the [Build Package Panel](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload#Build_Package_Panel) section.

### Build Package Panel

#### Picking Files to Package

#### Mod and DLC Dependencies

The key difference in the last step of that section, when you click **Build Package**, once the build finishes the panel will not change to the Upload Asset panel.

Instead, you will see at the top of the workspace a new container named **Packages**. This will list any `.cok` files that are located in the `C:\Users\yourname\AppData\LocalLow\Colossal Order\Cities Skylines II\.packages`, where built packages are automatically saved to. These packages are only ‘read-only’ so you can’t test them locally just yet as they won’t properly load into the game.

Packages in this container are ready to be shared, simply by clicking the context menu (⋯) beside the package’s name and choose **Share**. <br>This will open the Upload Asset Panel on the right, and allow you to submit to Paradox Mods.

But we’re not there yet. If you want to *test* the package locally continue reading.

## ...Test Locally…

This is where things can get complex fast. We need to move around some local files, and to do that the game needs to be closed.<br> Before we continue, make sure you’ve read and understood how [Imported Files](https://cs2.paradoxwikis.com/Assets:_Importing#Imported_Files) are structured. You must be very careful to remember and be able to recreate the structure of the files created during the import process.

### File Preparations for Testing

- **Moving the Imported Files**
  - First, navigate to `C:\Users\yourname\AppData\LocalLow\Colossal Order\Cities Skylines II\ImportedData` and locate where the majority of your imported files are.
  - Carefully identify the files that were used during the packaging of your `.cok`.
  - Move all these files, whether they are located loosely in the import folder or a folder containing the `.prefab` files, remember where they were located as we will eventually put them back, if any updates or fixes are required.

- **Relocating the Packaged File**
  - Navigate to `C:\Users\yourname\AppData\LocalLow\Colossal Order\Cities Skylines II\.packages` and identify the file you recently packaged. Similar to imported files, the package will also have an ID string appended to the filename.
  - Temporarily relocate the correct `.cok` file and its matching `.cid` file to `C:\Users\yourname\AppData\LocalLow\Colossal Order\Cities Skylines II\` folder.

Here’s what we’ve done:

- We moved the local individual and unpackaged files out of the game’s `AppData` directory so that it won’t be loaded, and can’t create a collision with its packaged counterpart.
- We temporarily moved the packaged file out of the `.packages` folder where it only loads as ‘read-only’ and into the main `Cities: Skylines II` folder so the game can load it fully.

Now the game can be launched and your packaged asset will be loaded so you can test it.

## ...*then* Share

Now that you have tested your packaged asset, and you’re ready to share it to Paradox Mods, we need to reverse the last step we took when moving files around.

- **Relocating the Packaged File Back**
  - Close your game.
  - Find your packaged `.cok` file and its matching `.cid` in the `Cities: Skylines II` folder where we temporarily placed it.
  - Move both files back to the `C:\Users\yourname\AppData\LocalLow\Colossal Order\Cities Skylines II\.packages` folder.
  - Relaunch the game.
- **Sharing the Tested Package**
  - Packages are found in the container at the top of the Workspace.
  - In this container packages are ready to be shared, simply by click the context menu (⋯) beside the package’s name and choose **Share**. <br>This will open the Upload Asset Panel on the right.

#### Upload Asset Panel

Follow the steps in Method 1 on using the Upload Asset Panel, and share your asset to Paradox Mods. Once submitted, you can optionally remove or delete the package from the `.packages` folder depending on your needs.

<br>

---

# Updating a Previously Shared Asset

You can update an already uploaded Paradox Mods asset. It is recommended to be subscribed to the asset mod you’re looking to update but *not* have it assigned to an active playset.

Having the asset subscribed and downloaded in your Paradox Mods is enough to capture any screenshots you may on the mod page. This will be important in the following steps.

It’s recommended to not have more than one copy of the asset, packaged or unpackaged, loaded into the game when attempting to update the previously shared asset. Only have one instance of the asset. That could either be a set of local Imported Data *or* a newly packaged `.cok` file ready to share.

Follow either Method 1 or Method 2 until you reach the Upload Asset Panel. Then before making any changes to the panel:

- Check the **Update Previously Shared Asset** box, located under asset name. Enabling this will add three extra parameters.
- **Existing Asset** lists all the assets you published to PDX Mods. You can click the asset you wish to update from the list. Once it's uploaded, the new package will override the existing one on the website.
  - When you select an existing asset from Paradox Mods, the game will pull all data from the latest version, autofilling out the rest of the Upload Asset Panel.<br>

: **Note:** Screenshots will be pulled only if your previously shared mod is subscribed and downloaded into the Paradox Mods directory.

- Version number is a positive whole number(1,2,3,..). - check which version number your most recent iteration of the asset mod is on Paradox Mods, you will need to change the version number to be the next whole number.
  - For example: if your asset mod’s latest version was 4, then you need to change the version number to 5.
- Changelog is a descriptive text used to list what previous changes were made with the updated version of the asset. It is good to be consistent with changelogs and mention if there’s any important change, since players can switch to older versions of mods..

<br>

---

# Obsolete Identifiers

[Image: Assets PackageObsoleteIdentifiers.jpg | file: Assets_PackageObsoleteIdentifiers.jpg] — Caption: 

Obsolete Identifiers is a component that is occasionally assigned to assets when their name changes, or when a reference needs to be maintained so that older saves can match a new asset name to its previous version.

During the packaging process, the game automatically adds this component and fills in the correct identifying information. This typically includes the existing internal name, the asset’s Prefab Component type, and a serialisation hash.

If you update your asset but all naming conventions remain the same, the Obsolete Identifier information will remain unchanged and will not cause any issues.

If you do change the name of any of your files, once they are imported into the editor you will need to manually add the Obsolete Identifier component and assign it the same identifying information used by the older versions. This ensures that when you update the asset mod listing, any save that used the previous version can recognise the new one because it carries the correct identifying data.

<br>

---

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*
