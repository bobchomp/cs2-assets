# Assets: Import and Setup Aging Trees

- Source: https://cs2.paradoxwikis.com/Assets:_Import_and_Setup_Aging_Trees
- This page was last modified on 27 April 2026, at 21:38.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.6 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating trees that age. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

---

: *If you're looking to prepare your Tree's meshes and textures for import, see: [Asset Pipeline: Aging Trees](https://cs2.paradoxwikis.com/Asset_Pipeline:_Aging_Trees)*

## Importing and Editor Setup

This page walks through importing your tree into the game and configuring every component in the in-game editor. Before continuing, ensure your FBX files, textures, WindFlutterMap, and settings.json files are correctly prepared as described in [Asset Pipeline: Aging Trees](https://cs2.paradoxwikis.com/Asset_Pipeline:_Aging_Trees).

### Importing

Open the in-game editor and click the **Asset Import** icon in the toolbar. Navigate to your asset folder. For the **Prefab Preset**, select **Aging Tree** and click import.

The importer will process each age stage subfolder it finds inside your asset folder. When the import is complete you will have the option to place your Tree asset, which automatically has Render Prefabs assigned to it for each age stage.

### Prefab Structure

Every imported aging tree consists of a Static Object Prefab and 6 Render Prefabs. Understanding this structure makes the editor setup easier to follow.

- **Static Object Prefab** (e.g. OakTree01) — The prefab players interact with. Handles all gameplay and placement logic, and contains a mesh list with one entry per age stage.
- **Render Prefab** (e.g. OakTreeAdult01 Mesh) — The visual definition for one age stage. Controls LOD distances, color variation, and seasonal color changes. One is automatically created per age stage on import.

You configure each type separately in the editor inspector.

### Finding Your Render Prefabs

There are two ways to find your tree's Render Prefabs in the editor:

Place your tree asset in the editor worldspace.

1. Find it in the **Object** section of the workspace panel.
2. Expand the asset's dropdown arrow to reveal its assigned Render Prefabs.
3. Select the Render Prefab you wish to configure to inspect it.

Or use the Asset Browser:

1. Open the **Asset Browser** and select **Render Prefabs** from the left panel.
2. Search for the name of your mesh — the Render Prefab will be named after it if you followed the import naming conventions.
3. Select it to load it into the workspace panel for inspection.

<br>

## Tree Mesh Render Prefab

Open an age stage Render Prefab (e.g., **OakTreeAdult01 Mesh**) in the inspector. This prefab has three components: LodProperties, ColorProperties, and SeasonColorFilter.

### LOD Properties

Controls how far away the tree can be seen and where it transitions to its lower-detail versions.

| Field | Description |
| --- | --- |
| **Bias** | A float multiplier that adjusts the LOD transition distance. Negative values make the full-detail mesh visible at greater distances (it stays detailed longer). Positive values cause it to switch to the lower LOD sooner. For most trees, leave this at 0. |
| **Shadow Bias** | The same bias adjustment, but applied only to the shadow rendering LOD. Leave at 0 unless you have a specific reason to change it. |
| **LOD Meshes** | A list of Render Prefab references pointing to the lower-detail versions of this mesh. The import pipeline fills this in automatically — it will contain one entry: the auto-generated impostor (LOD1). Do not remove this entry. |

: *Note: The Render Prefab at this level represents LOD0 (the highest-detail mesh). The LOD Meshes list contains one entry — the auto-generated impostor, which serves as LOD1.*

---

### Color Properties

Defines the color variations that can appear on this tree. In-game, the game randomly selects from these variations and applies them via the ControlMask channels, giving individual trees slightly different coloring even within the same species.

This component is set up per-age-stage. For a full aging tree, you will configure ColorProperties on each age stage's Render Prefab.

#### Color Variations

---

Each entry is a set of three colors, one for each colormask channel. These are the colors that will be multiplied over the BaseColor in the areas painted white in the ControlMask R, G, and B channels respectively.

| Field | Description |
| --- | --- |
| **Colors [0]** | Color applied to areas white in ControlMask Red channel (Colormask 1). |
| **Colors [1]** | Color applied to areas white in ControlMask Green channel (Colormask 2). |
| **Colors [2]** | Color applied to areas white in ControlMask Blue channel (Colormask 3). |
| **Variation Group** | The name of the group this color set belongs to. Assign color sets to groups named **Spring**, **Summer**, **Autumn**, and **Winter** using the dropdown list so the SeasonColorFilter can activate the right ones for each season. The list of groups in this dropdown is populated from the Variation Groups elements detailed below. |

For an oak tree, you would typically add four sets of color variations — one for each season — assigned to their respective groups. The values from the OakTree01 example:

- Spring / Summer: muted greens
- Autumn: warm oranges and yellows
- Winter: desaturated pale tones

: *Tip: You may be able to add multiple Color Sets to the same season group for more discrete color variety, on top of the HSV randomization ranges.*

#### Channels Binding

---

Maps the three logical color channels (0, 1, 2) to which color index they read from the variation set. For trees this is almost always a direct 0→R, 1→G, 2→B mapping to the ControlMask channels. The **Can Be Modified By External** checkbox controls whether an external system (such as a brand or parent prefab) is allowed to override that channel's color. For trees, leave this unchecked on all three channels.

#### Variation Groups

---

A Variation Group is a named container that groups one or more Color Sets together and controls how the game selects and synchronizes them. For an aging tree, you will typically have four Variation Group elements in this list — one for each season: Spring, Summer, Autumn, Winter. Each new group is added to the dropdown on the color set elements based on the string in the "Name" field mentioned below.

Each Variation Group element has the following settings:

| Field | Description |
| --- | --- |
| **Name** | A plain text string that identifies this group. The SeasonColorFilter and the Color Variation entries both reference groups by this name — the game matches them by string comparison at initialization time, not by prefab reference. This is why Name is a text field rather than an asset picker: groups are registered dynamically at runtime by the color system, allowing multiple Render Prefabs (such as the six age stages of a tree) to all reference the same group by name without needing direct asset links between them.<br>Use the names Spring, Summer, Autumn, and Winter so they match what the SeasonColorFilter expects. |
| **Probability** | How likely this group is to be randomly selected when no external override is active. For seasonal tree groups, set this to 0. A value of 0 means the group will never be chosen by random chance on its own — it can only be activated by the SeasonColorFilter, which overrides this probability to 100 when the matching season is active.<br>Setting it to 0 ensures seasonal colors never appear outside their correct season due to random selection. |
| **Mesh Sync Mode** | Controls how the color assigned to this group is synchronized across multiple mesh elements on the same object — for example, keeping the trunk and foliage of a tree in the same color variation. This is a flags field, meaning multiple values can be combined. The available flags are: • **SameGroup** — This mesh element will use the same named Variation Group (e.g. Spring) as a previously processed mesh element on the same object. Ensures all parts of the tree draw from the same active seasonal Variation Group.<br>• **SameIndex** — This mesh element will use the same color index (slot) within the group as a previously processed mesh element. Ensures all parts use the exact same Color Set, not just the same group.<br>• **DifferentGroup** — This mesh element will only apply if a different group was used on a previous mesh element. Used for parts that should not share a group with others.<br>• **DifferentIndex** — This mesh element will only apply if a different color index was used on a previous mesh element. Used to force color diversity across parts.<br>• **SyncRangeVariation** — Uses the same random seed for HSV variation as a previously processed mesh element, so hue/saturation/brightness shifts are identical across parts rather than independently randomized. For aging trees, the base game uses **SameGroup + SameIndex** combined. A tree has two material slots — trunk (VegRoot) and foliage (VegLeaves) — which the color system treats as separate surface elements. SameGroup ensures both slots draw from the same active seasonal group. SameIndex ensures they use the exact same Color Set within that group. Without both flags, the trunk and foliage could receive different color variations independently, producing inconsistent results. |
| **Override Randomness** | When enabled, this group uses its own Variation Ranges and Alpha Ranges values instead of the component-level global values. Leave unchecked for standard trees — use the component-level ranges instead. |

#### Variation Ranges (on Color Properties component-level)

---

These are the global randomization ranges applied to the Hue, Saturation, and Brightness of every color set, across all groups, unless a specific group has Override Randomness enabled. Each value is on a 0–100 scale and applied multiplicatively — a value of N means each tree instance's color is multiplied by a random factor between (1 − N/100) and (1 + N/100). The result is a different random multiplier per tree, applied at spawn.

- **Hue Randomness** — Hue is the dominant color tone on the color wheel (the difference between green, yellow-green, orange, and so on). A non-zero value randomly shifts the hue of each instance's colormask tint by up to ±x%, wrapping around the color wheel so no hue values are lost. For trees, a small value (1–3) creates subtle tonal differences between individual trees — some slightly warmer, some slightly cooler — without noticeably departing from the intended season color. The base game oak uses 0, keeping hue consistent.
- **Saturation Randomness** — Saturation controls how vivid or muted the color appears. A non-zero value randomly scales the saturation of each instance's tint. The base game oak uses 0, keeping saturation consistent.
- **Brightness Randomness** — Brightness (Value in HSV) controls how light or dark the color appears. A non-zero value randomly scales the brightness of each instance's tint. The base game oak uses 2, giving each tree a small brightness shift that makes forests look naturally uneven rather than uniformly lit. Start with small values (0–5) and check the result in-game.

: **Alpha Ranges**

: These control random variation in the opacity of the tint applied through each of the three ControlMask channels. Each input is on the same 0–100 scale as the Variation Ranges above.

- **Alpha 0 Randomness** — Varies the opacity of the tint applied through ControlMask R (Colormask 1).
- **Alpha 1 Randomness** — Varies the opacity of the tint applied through ControlMask G (Colormask 2).
- **Alpha 2 Randomness** — Varies the opacity of the tint applied through ControlMask B (Colormask 3).

: For standard trees, leave all three at 0. The colormask tints are designed to apply at full opacity — varying them would make some trees' foliage tinting appear stronger or weaker than intended, which is difficult to control predictably. Alpha randomization is more relevant for assets where partial or variable tint strength is a deliberate design goal.

**External Color Source**

Leave at the default (Brand) for trees. This field is only relevant for assets such as commercial buildings where an external prefab can inject brand colors.

---

### Season Color Filter

Connects the color variation groups defined in ColorProperties to the game's season system, so the tree changes color across Spring, Summer, Autumn, and Winter.

| Field | Description |
| --- | --- |
| **Season Blend Mode** | How the game transitions between season color states: • **None** (−1) — No seasonal blending. The color switches abruptly when the season changes.<br>• **Colors** — The color values themselves are interpolated (blended) between the outgoing and incoming season colors during transition.<br>• **Probability** — The probability of selecting each variation group is blended during transition, so trees gradually shift between the two seasonal appearances. |
| **Color Filters** | A list of filter entries, one per season. Each entry maps a season to one or more variation groups. |

Each entry in the Color Filters list:

| Field | Description |
| --- | --- |
| **Season Filter** | The SeasonPrefab this entry applies to. Pick from the available seasons (Spring, Summer, Autumn, Winter). |
| **Variation Groups** | One or more group names from ColorProperties that should be active during this season. For a standard setup, add one entry per season pointing to the matching group name (e.g., Season Filter = Spring → Variation Groups = ["Spring"]). |
| **Override Probability** | The probability value forced onto the variation group during this season. Set to 100 to guarantee this group is always selected when its season is active. Set to −1 to use the group's default probability instead. |

For a standard four-season tree, you will have four entries: Spring → ["Spring"] probability 100, Summer → ["Summer"] probability 100, Autumn → ["Autumn"] probability 100, Winter → ["Winter"] probability 100.

**Differences by age stage:** The Dead and Stump stages should not change color with seasons in the same way as living stages, since they have no leaves. For Dead and Stump, you can either:

- Configure a single neutral variation group (e.g., a desaturated gray-brown bark color) and assign it to all four seasons, or
- Configure separate Winter and non-Winter entries to account for any snow-related appearance change.

The Stump stage's Render Prefab may not need ColorProperties or SeasonColorFilter at all if the stump only shows trunk geometry without color masking — leaving them empty is acceptable.

---

## Static Object Prefab

Open the Static Object Prefab (e.g., **OakTree01**) in the inspector. This is the top-level prefab that players select and place from the UI. It contains all the game logic and all six age stage mesh references.

### Name and Localisation

---

- **Name** — The internal identifier for your prefab. This must be unique.
- **Localisation** — Display name and description entries for each supported language. The localised name and description is shown to players in the UI if the tree is given a UI component.

<br>

### Mesh List

---

The mesh list contains one entry per age stage, six total. Each entry references a Render Prefab and uses a Require State value to indicate which growth stage activates it.

| Render Prefab | Require State |
| --- | --- |
| OakTreeChild01 Mesh | Child |
| OakTreeTeen01 Mesh | Teen |
| OakTreeAdult01 Mesh | Adult |
| OakTreeElderly01 Mesh | Elderly |
| OakTreeDead01 Mesh | Dead |
| OakTreeStump01 Mesh | Stump |

These are set automatically by the importer. If you need to reassign or reorder them, match the RequireState value to the table above.

### Circular (checkbox)

---

Tells the placement system that the footprint of this object is circular rather than rectangular. When checked, the tree occupies a round footprint for collision and placement purposes, which is correct for trees since their canopy and root area are radially symmetric. Leave checked.

### Tree Object

---

Marks this prefab as a tree and defines its resource value.

| Field | Description |
| --- | --- |
| **Wood Amount** | The amount of wood resource this tree provides when harvested by a forestry industry. Default is 3000. Set higher for large old-growth species, lower for small or decorative trees. If your tree is purely decorative and should not contribute to forestry, you may lower this to 0 or leave it at the default. |

: *Note: Setting a wood amount is recommended as the game allows players to set a tree as decoration, removing the wood amount per instance placed as decoration.*

### Placeable Object

---

| Field | Description |
| --- | --- |
| **Construction Cost** | The in-game cost to place this tree from the UI. Used when the player manually places a tree. |
| **XP Reward** | XP awarded on placement. Trees are usually set to 0. |

### Service Object

---

Associates this tree with a city service. For trees, this should reference the Parks and Recreation service (or equivalent), which is what causes the tree to contribute to park service coverage in the city. Use the same ServicePrefab as existing base game trees.

### UI Object

---

Configures how this tree appears in the player's toolbar and asset browser.

| Field | Description |
| --- | --- |
| **Group** | The UI category panel this tree will appear in. (e.g., the Trees category in the landscaping menu). |
| **Priority** | Sort order within the group. Lower numbers appear earlier in the list. |
| **Icon** | Path to the icon representing this tree in the UI. Displayed in the toolbar when the tree is selected. |
| **Is Debug Object** | Leave unchecked. Debug objects are only shown in debug builds. |

### Standing Object

---

Defines the collision volume of the tree. The X and Z values set the collision radius, which should be larger than the trunk itself. The Y value defines the height of the collision volume — this corresponds roughly to where the tree's canopy begins, representing the point at which the tree starts colliding with other objects above ground. It is typically kept relatively small so that trees can be placed closer together without their collision volumes overlapping excessively.

### Unlockable

---

Controls whether this tree is available to the player from the start or locked behind a progression milestone.

| Field | Description |
| --- | --- |
| **Require All** | All listed prefabs must be unlocked. |
| **Require Any** | Any one of the listed prefabs must be unlocked. |
| **Ignore Dependencies** | Bypass auto-generated dependency checks. |

For a custom tree available from the start, leave both lists empty.

### Sub Object Default Probability

---

| Field | Description |
| --- | --- |
| **Default Probability** | 0–100. How frequently the game spawns this tree species when placed as a sub object. The base game oak uses 70. |
| **Rotation Symmetry** | Defines what rotations are valid when this tree is placed as a sub-object. Select from the dropdown: • **None** — The tree is always placed at its default orientation. No rotation is applied.<br>• **_180** — The tree can be placed at 0° or 180°. Two possible orientations.<br>• **_90** — The tree can be placed at 0°, 90°, 180°, or 270°. Four possible orientations.<br>• **_45** — The tree can be placed at 45° increments. Eight possible orientations.<br>• **Any** — The tree can be placed at any angle. Full continuous rotation. Use this for trees, since their canopy is radially symmetric. The base game oak uses Any. |

### Effect Source

Attaches effects to the tree. The base game oak has two effects attached: a VFX fire effect and an audio SFX for fire looping.

| Field | Description |
| --- | --- |
| **Effects** | A list of effect entries. Each entry defines one effect attached to this tree. |

Each entry in the Effects list:

| Field | Description |
| --- | --- |
| **Effect** | Reference to the EffectPrefab to play. |
| **Position Offset** | The 3D coordinates of the effect relative to the parent prefab's origin. |
| **Rotation** | Rotates the effect on the X, Y, and Z axes relative to the parent prefab's origin. |
| **Scale** | Scale of the effect. 1, 1, 1 = no change. |
| **Intensity** | Strength/multiplier of the effect. Must not be 0 (0 is automatically corrected to 1 at runtime with a warning). |
| **Parent Mesh** | The mesh index this effect is parented to. 0 = the first mesh in the parent's mesh list. |
| **Animation Index** | Animation Index is not used for Trees. |

<br>

---

: *Return to: [Asset Creation Guide](https://cs2.paradoxwikis.com/Asset_Creation_Guide)*

: *See also: [Asset Pipeline: Aging Trees](https://cs2.paradoxwikis.com/Asset_Pipeline:_Aging_Trees)*
