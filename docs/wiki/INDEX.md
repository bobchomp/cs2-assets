# CS2 wiki asset pages (browser capture)

Pages from the official Cities: Skylines II wiki (https://cs2.paradoxwikis.com/), captured on 2026-11-29 in Chrome through Claude in Chrome. They are reference copies for checking `docs/CS2_ASSET_REFERENCE.md`.

## How these files were made

- Each page's rendered HTML (`.mw-parser-output`) was converted to Markdown in the browser. Headings, paragraphs, lists, tables, code blocks, links, values, file names and suffixes were kept as written. Nothing was summarised.
- The site chrome was left out: the table of contents, edit links, navigation and footer.
- File names drop the `:` from the wiki title, which Windows doesn't allow. For example, `Asset_Pipeline:_Buildings` is saved as `Asset_Pipeline_Buildings.md`.
- Each file starts with the source URL and the page's "last modified" date.
- Tables: a cell containing `〃` means "same as the cell above". The source cell spans several rows (rowspan).
- Images are shown as `[Image: alt | file: <filename>] — Caption: ...`. Images that carry information (UV/room-map references, channel and export setups, station measurement drawings, inspector values, animation curves) also have an "Image description (added during capture)" with the values read off the image. Other images (scene renders, plain UI screenshots that the text around them already covers) keep only their filename and caption.

## Saved pages

| Wiki page | File | Last modified (per wiki) |
| --- | --- | --- |
| [Modding](https://cs2.paradoxwikis.com/Modding) (index) | [Modding.md](Modding.md) | 25 June 2026 |
| [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide) | [Asset_Creation_Guide.md](Asset_Creation_Guide.md) | 30 July 2026 |
| [Asset Pipeline: Buildings](https://cs2.paradoxwikis.com/Asset_Pipeline:_Buildings) | [Asset_Pipeline_Buildings.md](Asset_Pipeline_Buildings.md) | 30 July 2026 |
| [Asset Pipeline: Props](https://cs2.paradoxwikis.com/Asset_Pipeline:_Props) | [Asset_Pipeline_Props.md](Asset_Pipeline_Props.md) | 30 July 2026 |
| [Asset Pipeline: Decals](https://cs2.paradoxwikis.com/Asset_Pipeline:_Decals) | [Asset_Pipeline_Decals.md](Asset_Pipeline_Decals.md) | 30 July 2026 |
| [Asset Pipeline: Aging Trees](https://cs2.paradoxwikis.com/Asset_Pipeline:_Aging_Trees) | [Asset_Pipeline_Aging_Trees.md](Asset_Pipeline_Aging_Trees.md) | 30 July 2026 |
| [Asset Pipeline: Surfaces](https://cs2.paradoxwikis.com/Asset_Pipeline:_Surfaces) | [Asset_Pipeline_Surfaces.md](Asset_Pipeline_Surfaces.md) | 30 July 2026 |
| [Assets: Texture Sharing](https://cs2.paradoxwikis.com/Assets:_Texture_Sharing) | [Assets_Texture_Sharing.md](Assets_Texture_Sharing.md) | 25 April 2026 |
| [Assets: Importing](https://cs2.paradoxwikis.com/Assets:_Importing) | [Assets_Importing.md](Assets_Importing.md) | 25 April 2026 |
| [Assets: Importing Decals](https://cs2.paradoxwikis.com/Assets:_Importing_Decals) | [Assets_Importing_Decals.md](Assets_Importing_Decals.md) | 27 April 2026 |
| [Assets: Import and Setup Aging Trees](https://cs2.paradoxwikis.com/Assets:_Import_and_Setup_Aging_Trees) | [Assets_Import_and_Setup_Aging_Trees.md](Assets_Import_and_Setup_Aging_Trees.md) | 27 April 2026 |
| [Assets: Import and Setup Surfaces](https://cs2.paradoxwikis.com/Assets:_Import_and_Setup_Surfaces) | [Assets_Import_and_Setup_Surfaces.md](Assets_Import_and_Setup_Surfaces.md) | 27 April 2026 |
| [Assets: Setting Up Color Variations](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Color_Variations) | [Assets_Setting_Up_Color_Variations.md](Assets_Setting_Up_Color_Variations.md) | 27 April 2026 |
| [Assets: Setting Up Emissive](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Emissive) | [Assets_Setting_Up_Emissive.md](Assets_Setting_Up_Emissive.md) | 9 July 2026 |
| [Assets: Setting Up Decals](https://cs2.paradoxwikis.com/Assets:_Setting_Up_Decals) | [Assets_Setting_Up_Decals.md](Assets_Setting_Up_Decals.md) | 27 April 2026 |
| [Assets: Common Asset Principles](https://cs2.paradoxwikis.com/Assets:_Common_Asset_Principles) | [Assets_Common_Asset_Principles.md](Assets_Common_Asset_Principles.md) | 25 April 2026 |
| [Assets: Package, Share and Upload](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload) | [Assets_Package,_Share_and_Upload.md](Assets_Package,_Share_and_Upload.md) | 25 April 2026 |
| [Substance 3D Painter Setup](https://cs2.paradoxwikis.com/Substance_3D_Painter_Setup) | [Substance_3D_Painter_Setup.md](Substance_3D_Painter_Setup.md) | 6 June 2024 |
| [Train Station Measurements](https://cs2.paradoxwikis.com/Train_Station_Measurements) (community guide) | [Train_Station_Measurements.md](Train_Station_Measurements.md) | 20 June 2026 |
| [Subway Station Measurements](https://cs2.paradoxwikis.com/Subway_Station_Measurements) (community guide) | [Subway_Station_Measurements.md](Subway_Station_Measurements.md) | 20 June 2026 |
| [Creating and sharing intersection assets](https://cs2.paradoxwikis.com/Creating_and_sharing_intersection_assets) (community guide) | [Creating_and_sharing_intersection_assets.md](Creating_and_sharing_intersection_assets.md) | 20 June 2026 |
| [Applying Animation Curves to Multiple Emissive Light Sources](https://cs2.paradoxwikis.com/Applying_Animation_Curves_to_Multiple_Emissive_Light_Sources) (community guide) | [Applying_Animation_Curves_to_Multiple_Emissive_Light_Sources.md](Applying_Animation_Curves_to_Multiple_Emissive_Light_Sources.md) | 7 July 2026 |

## Failed pages

None. Every requested page loaded and was saved.

## Not captured (out of scope)

These links on the Modding index are not about creating assets, so they were skipped:

- Code-modding pages: Modding Toolchain, UI Modding, Mod Key Binding, Options UI, and the "Developing Code Mods" section.
- Editor UI pages: Editor: Interface, Editor: Asset and Prefab Inspector, Editor: Snapping and Tool Modes.
- Map pages: Map Creation, Map Creation: Sharing on Paradox Mods.
- General pages: Paradox Mods, Community-made guides, Developer mode.

The Modding index doesn't link to any wiki pages on vehicles or characters as assets. The vehicle-related details that do exist are in Color Variations, Setting Up Emissive and the station measurement guides.
