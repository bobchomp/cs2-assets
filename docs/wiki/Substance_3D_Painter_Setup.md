# Substance 3D Painter Setup

- Source: https://cs2.paradoxwikis.com/Substance_3D_Painter_Setup
- This page was last modified on 6 June 2024, at 23:57.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

This is a [Community-Made Guide](https://cs2.paradoxwikis.com/Community-Made_Guides). Substance 3D Painter is a professional program that allows you to texture 3D meshes. It can be used for [Cities Skylines II](https://cs2.paradoxwikis.com/Cities_Skylines_II) assets that require textures to be applied to the mesh. You can find it from [Adobe](https://www.adobe.com/products/substance3d-painter.html) or from Steam.

You can find more details on assets and how they should be made in the [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide).

In this guide, we're going to focus on the information found under [Meshes and Textures](https://cs2.paradoxwikis.com/Asset_Creation_Guide#Meshes_and_Textures) which lists the channel structure for each of the supported texture sets. At the end, we should have a Substance template (.spt) and a Substance Export Preset (.spexp) that will allow us to use all the correct channels and export them to the correctly combined textures: **BaseColor, ControlMask, MaskMap, Normal, Emissive.**

We will be using Version 9.1.0 of Substance 3D Painter, though this guide should work well enough across multiple versions with small changes to factor in. Some level of knowledge of using Substance 3D Painter is assumed.

## Setting up the Substance Template

### Step 1: Choose a Base Template

[Image:  | file: SubstanceBaseTemplate.png] — Caption: New Project dialogue

- Open Substance 3D Painter
- Open a the New project dialogue by navigating to File > New
- Choose from the *Template* dropdown **Unity HD Render Pipeline (Metallic Standard)**
- For *File* we want to use the **Select** button, navigate to an .fbx file you can use to open the template with. This can be a test .fbx if necessary.
- Under *Project Settings* you can choose your *Document Resolution* and set your *Normal Map Format*.
  - Document resolution is non-destructive, so if you choose to change it later, substance will recompute all textures at whichever resolution you decide and back again. 4096 is recommended.
  - Normal Map Format for Cities Skylines II must always be **[OpenGL](https://en.wikipedia.org/wiki/OpenGL)**.
  - "Compute Tangent Space Per Fragment" should always be unchecked for any Cities Skylines II project.
- *UV Tile Settings* should be left unchecked.
- Under *Import Settings* both *Import Cameras* and *Auto-unwrap* should be left unchecked.
- *Import Baked Maps*, *Physical Size* and *Color Management* can remain as default.

---

### Step 2: Add Custom Channels

[Image:  | file: SubstanceOriginalTextureSetSettings.png] — Caption: Default channels in Texture Set Settings

- Make sure you can see your Texture Set Settings by navigating to Window > Views > Texture Set Settings. If it is already ticked, then it will be in the side panel, possible nested with other tabs.
- Scroll down until you can see **Channels**
- Currently you should be able to see:
  - Base color
  - Height
  - Roughness
  - Metallic
  - Normal
- Press the '+' to the right of *Channels* and select User Channels > User0
- Press the '+' to the right of *Channels* and select User Channels > User1
- Press the '+' to the right of *Channels* and select User Channels > User2
- Press the '+' to the right of *Channels* and select User Channels > User3
- Press the '+' to the right of *Channels* and select User Channels > User4
- Press the '+' to the right of *Channels* and select Unsupported by shader > Opacity
- Press the '+' to the right of *Channels* and select Emissive

[Image:  | file: SubstanceTextureSetSettings.png] — Caption: Setting up the new channels

You should now have added 7 new channels to your project.

- using the gear to the right of User0 through User4, select "L8" from the dropdown to correctly set each channel's data format.
- using the gear to the right of Emissive, select "sRGB8" from the dropdown.
- Rename each channel as follows by double-clicking on the channel name:

: User0 > Colormask 1

: User1 > Colormask 2

: User2 > Colormask 3

: User3 > Snow Remove

: User4 > Coat

- Keep *Normal mixing* as "Combine"
- Change *Height to normal method* to "Smooth (Sobel)"
- Keep *UV padding* as "3D Space Neighbor

These channels are all used to map materials and painted layers to the correct channels in the export settings.

---

### Step 3: Save your Template

To save your template:

- File > more save options > Save as template...
- Save it under your desired name, such as "Cities Skylines II - Asset Creation"

Templates are saved and found where you've installed Substance 3D Painter under:

```
...\Documents\Adobe\Adobe Substance 3D Painter\assets\templates
```

## Setting up Export Settings

- Open Export Textures dialogue
- Navigate to the **OUTPUT TEMPLATES** tab
- Create a new export setting by clicking the "+" next to "Presets" in the left side panel
- double-click on the highlighted "new_export_preset" and rename it as desired, for example: "Cities Skylines II Buildings"
- with your new export settings selected, look at the central panel and find "create".

[Image:  | file: SubstanceOutputMaps.png] — Caption: Here you will find 5 options to choose from: **Gray, RGB, R+B+G, RGB+A, R+G+B+A** — Image description (added during capture): Export Textures > Output maps panel, Current preset: Cities Skylines II Buildings, with Create buttons: Gray, RGB, R+G+B, RGB+A, R+G+B+A. — Image description (added during capture): Export Textures > Output maps panel, Current preset: Cities Skylines II Buildings, with Create buttons: Gray, RGB, R+G+B, RGB+A, R+G+B+A.

### Step 1: Output map for BaseColor Texture

- Click the **RGB+A** button to create a new output map to add to the export settings
- rename the output map from "RGB Alpha" to "$mesh_BaseColor"
  - Here, when exporting your texture "$mesh" will be replaced with the filename of your .fbx, followed immediately by "_BaseColor" resulting in the correct BaseColor naming conventions.
- Find "Base color" under the "Input Maps" panel on the right.
  - Click and drag it onto the **"RGB"** square on the output $mesh_BaseColor output map.
  - Select "RGB Channels" in the dropdown that appears.
- Find "Opacity" under the "Input Maps" panel on the right.
  - Click and drag it onto the **"A"** square on the output $mesh_BaseColor output map.
  - Select "Gray Channel" in the dropdown that appears.

[Image:  | file: SubstanceBaseColor.png] — Caption: completed BaseColor output map. Colors represent the input map used. — Image description (added during capture): Output map row named $mesh_BaseColor with two channel slots, RGB and A (each colour-coded by its input map); format png, 8 bits. — Image description (added during capture): Output map row named $mesh_BaseColor with two channel slots, RGB and A (each colour-coded by its input map); format png, 8 bits.

### Step 2: Output map for MaskMap Texture

- Click the **R+G+B+A** button to create a new output map to add to the export settings
- rename the output map from "RGB Alpha" to "$mesh_MaskMap"
- Find "Metallic" under the "Input Maps" panel on the right.
  - Click and drag it onto the **"R"** square on the output $mesh_MaskMap output map.
  - Select "Gray Channel" in the dropdown that appears.
- Find "User4" under the "Input Maps" panel on the right.
  - We use "User4" as that is the channel we named "Coat" in the Template.
  - Click and drag it onto the **"G"** square on the output $mesh_MaskMap output map.
  - Select "Gray Channel" in the dropdown that appears.
- Find "Blending mask" under the "Input Maps" panel on the right.
  - Click and drag it onto the **"B"** square on the output $mesh_MaskMap output map.
  - Select "Gray Channel" in the dropdown that appears.
- Find "Glossiness" under the "Converted Maps" panel on the right.
  - Click and drag it onto the **"A"** square on the output $mesh_MaskMap output map.
  - Select "Gray Channel" in the dropdown that appears.

[Image:  | file: SubstanceMaskMap.png] — Caption: completed MaskMap output map. Colors represent the input map used. — Image description (added during capture): Output map row named $mesh_MaskMap with four single-channel slots R, G, B, A (each colour-coded by its input map); format png, 8 bits. — Image description (added during capture): Output map row named $mesh_MaskMap with four single-channel slots R, G, B, A (each colour-coded by its input map); format png, 8 bits.

### Step 3: Output map for Normal Texture

- Click the **RGB** button to create a new output map to add to the export settings
- rename the output map from "RGB" to "$mesh_Normal"
- Find "Normal OpenGL" under the "Converted Maps" panel on the right.
  - Click and drag it onto the **"RGB"** square on the output $mesh_Normal output map.
  - Select "RGB Channels" in the dropdown that appears.

[Image:  | file: SubstanceNormal.png] — Caption: completed Normal output map. Colors represent the input map used.

### Step 4: Output map for ControlMask Texture

- Click the **R+G+B+A** button to create a new output map to add to the export settings
- rename the output map from "RGB Alpha" to "$mesh_ControlMask"
- Find "User0" under the "Input Maps" panel on the right.
  - We use "User0" as that is the channel we named "Colormask 1" in the Template.
  - Click and drag it onto the **"R"** square on the output $mesh_MaskMap output map.
  - Select "Gray Channel" in the dropdown that appears.
- Find "User1" under the "Input Maps" panel on the right.
  - We use "User1" as that is the channel we named "Colormask 2" in the Template.
  - Click and drag it onto the **"G"** square on the output $mesh_ControlMask output map.
  - Select "Gray Channel" in the dropdown that appears.
- Find "User2" under the "Input Maps" panel on the right.
  - We use "User2" as that is the channel we named "Colormask 3" in the Template.
  - Click and drag it onto the **"B"** square on the output $mesh_ControlMask output map.
  - Select "Gray Channel" in the dropdown that appears.
- Find "User3" under the "Input Maps" panel on the right.
  - We use "User3" as that is the channel we named "Snow Remove" in the Template.
  - Click and drag it onto the **"A"** square on the output $mesh_ControlMask output map.
  - Select "Gray Channel" in the dropdown that appears.

[Image:  | file: SubstanceControlMask.png] — Caption: completed ControlMask output map. Colors represent the input map used.

### Step 5: Output map for Emissive Texture

- Click the **RGB** button to create a new output map to add to the export settings
- rename the output map from "RGB" to "$mesh_Emissive"
- Find "Emissive" under the "Input Maps" panel on the right.
  - Click and drag it onto the **"RGB"** square on the output $mesh_Emissive output map.
  - Select "RGB Channels" in the dropdown that appears.

[Image:  | file: SubstanceEmissive.png] — Caption: completed Emissive output map. Colors represent the input map used.

Export Settings are saved and found where you've installed Substance 3D Painter under:

```
...\Documents\Adobe\Adobe Substance 3D Painter\assets\export-presets
```

---

## Using the Template and Export Settings

### Template

When opening substance 3D painter and starting a new project, your new template should appear in the dropdown menu. Switch to that template and press "OK". Once you load in, you can now use Substance as normal, with the ability to choose the specific channels we created earlier to paint on - so you can paint to colormask 1, or Snow Remove using the correct color values found in [Meshes and Textures](https://cs2.paradoxwikis.com/Asset_Creation_Guide#Meshes_and_Textures).

[Image:  | file: SubstanceExports.png] — Caption: General Export Parameters

### Export Settings

When your model is completely painted and you are ready to export textures, open the Export Textures dialogue again (File > Export Textures...) Navigate to the Settings tab.

With "Global settings" selected in the left panel, you can see the "General Export Parameters".

- 
  - Choose your output directory - where you want your exported textures to be saved
  - Select your new export setting under "Output Template"
  - file type should be png and 8 bits
  - Size is recommended to be 4096 (4096x4096 pixels)
  - Padding should be set to "Dilation Infinite"

Then you can click "Export"!

You're done!

[Image:  | file: SubstanceSelectiveExport.png] — Caption: General Export Parameters

**Selective Exports**

If you wish to be selective on which texture export, you can switch from "Global Settings" to the project which is listed by Material - as your mesh will likely only have 1 material assigned that is what you will see. Selecting that will show the specific output maps under "General Export Parameters". You can check and uncheck each texture depending on your needs. Just click "Export" when you're happy with your selection!

---
