# Assets: Common Asset Principles

- Source: https://cs2.paradoxwikis.com/Assets:_Common_Asset_Principles
- This page was last modified on 25 April 2026, at 15:04.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

**Available Languages:** English • [中文](https://cs2.paradoxwikis.com/%E8%B5%84%E4%BA%A7%EF%BC%9A%E9%80%9A%E7%94%A8%E8%B5%84%E4%BA%A7%E5%8E%9F%E5%88%99)

**⏫**

| [Image: Paradox logo black square.png \| file: Paradox_logo_black_square.png] |  | **Verified by Paradox Interactive**<br>This article has been verified by [Paradox Interactive](https://cs2.paradoxwikis.com/Paradox_Interactive) for version 1.5.2 f1 of the game. |
| --- | --- | --- |

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] |  | **Warning: Beta Documentation**<br>*This page is showing beta documentation for creating Code Mods, Maps, Assets and Prefabs. Some information may be subject to change. Remember to carefully back up any files you test with.* |
| --- | --- | --- |

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

# Introduction

When making assets in Cities: Skylines II there are many common principles to become acquainted with that can be applied to many different types of assets, whether a building, a prop, a tree, or even a network, lane, or vehicle!

Not all of the principles discussed on this page are applicable at all times. Some assets might not need or use some of the principles at all. A good rule of thumb is to check an example asset - find an asset that’s already part of the base game or expansion and take a look at how it functions.

Let’s begin by covering one of the absolute basics: <br> In order to decorate any asset, you need to enable the snapping option that is called **Binds overlapping items to a building**. <br> This will allow you to place whatever you’ve selected onto the asset you are decorating, in essence parenting the item to that host asset. <br> This snapping option is applied on a per-tool basis, so if you are switching the type of tool being used for decorating, double check the snapping option is selected.

# Understanding Pathfinding

[Image: Assets CommonPrinciplesGizmo.jpg | file: Assets_CommonPrinciplesGizmo.jpg] — Caption: 

It is critical to have a functional pathfinding for pedestrians and vehicles if you decorate with any asset that requires a connection for pedestrians, or any asset that requires a road lane connection for vehicle access. The goal should be:

1. Ensure pedestrians can:
  1. Navigate from the sidewalk or path (outside of the asset) onto the asset,
  2. route along any pedestrian networks or areas provided,
  3. reach any marker or asset that they should interact with. For example: Activity locations, chairs, spawn locations etc..
2. If building requires vehicle access ensure they can:
  1. Navigate from a car lane on a road, onto a road network placed onto your asset,
  2. drive along any connecting network that supports vehicles,
  3. find a destination on the asset, for example: a parking decal, a garage marker, spawn markers etc..

Pedestrians use a combination of areas, networks and the pedestrian lanes within them to navigate around assets.<br> Vehicles do not directly interact with areas, instead they use networks that contain car lanes to navigate around assets. <br> Seeing the connections and routes that can be taken by pedestrians or vehicles is important to understanding your asset, how it connects to the city, and making sure it functions without pathfinding errors. To do this we use gizmos.

#### Using Gizmos

**Pathfind Debug System** is an important gizmo you will need especially when you are using dynamic props such as benches, tables, or creating walking areas with markers where pedestrian flow is important. Pathfind Debug System can be used to verify if all dynamic props are accessible by pedestrians or vehicles and if all walking areas, lanes and networks are connected.

In order to use the gizmo, you need to activate the [Developer Mode](https://cs2.paradoxwikis.com/Developer_mode) via Steam settings as shown on the right. When you are in the editor workplace, press Tab to open the Developer Mode UI, then browse to the Gizmo tab, find Pathfind Debug System in the list and toggle “Enable”. Once you see the expanded list under Pathfind Debug System, see Visualize Queries and “Disable” that option.

: *Note: There is a very similarly named gizmo listed directly above Pathfind Debug System. It’s named Path Debug System. Be careful to enable the correct gizmo.*

# Understanding How Dependencies Work

What is a dependency? Well in this case a dependency is anything that is required for the host asset to function correctly. While this includes the obvious things like the meshes, the textures and any metadata for the asset’s texts and thumbnails, it also includes any asset or prefab used on the host asset - ‘propped’ to it, to use Cities: Skylines (2015) vernacular.

### Local vs Subscribed Dependencies

The difference between a local dependency and a subscribed dependency will eventually determine how your asset’s packaging is handled when you go to share it.

- **Local Dependency**
  - A dependency is considered local if it isn’t actively subscribed through Paradox Mods, and is instead saved somewhere locally in your `C:\Users\<Username>\AppData\LocalLow\Colossal Order\Cities Skylines II\` directory.
  - For example: let's say you have used a local prop on the host asset you wish to share.
  - When you package the host asset, the editor automatically detects all local dependencies, like a local prop, and packages them along with their *own* dependencies (meshes, textures, etc.) into the same `.cok` file.
  - This process uses a powerful recursive search for all local dependencies it can find, making it easier to upload multiple associated assets with just a few clicks. If you wish to *avoid* this behaviour, it is recommended to use built-in assets, or assets subscribed through Paradox Mods, instead of locally saved assets.
- **Subscribed Dependency**
  - A subscribed dependency is any asset or prefab that is part of a subscribed mod through Paradox Mods.
  - When using a subscribed dependency, the editor can detect which mod ID the asset is from, and assigns a reference that links to that mod ID onto the host asset.
  - The game will automatically add any referenced subscribed mod IDs as a required Mod Dependency in the packaging process.
  - *Mod Dependency* is a container located at the bottom of the Build Package panel.

: *See also: [Assets: Package, Share and Upload](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload)*

# Saving Assets & Prefabs

[Image: Assets Saving.jpg | file: Assets_Saving.jpg] — Caption: 

If you have [imported](https://cs2.paradoxwikis.com/Assets:_Importing) custom meshes and textures through any of the Prefab Presets, the editor automatically generates the required files in the ImportedData folder when the import successfully completes, creating the first save during that process.

Custom assets and prefabs are saved in: `C:\Users\<Username>\AppData\LocalLow\Colossal Order\Cities Skylines II\ImportedData\`

: *Note: Imported custom meshes and textures will be saved inside a sub folder in `ImportedData`. The sub folder will be named with an ID string related to your [Import Seed](https://cs2.paradoxwikis.com/Assets:_Importing#Import_Seed).*

Once you begin editing an asset or a prefab, it will appear listed in the workspace.<br> The save function is located in-line with the asset, which can be accessed via the context menu, by clicking the context menu (⋯) button next to the asset name. When you click the save button, it will save without requiring a confirmation dialogue. <br>If you want to have an ease of mind, you can check the files and time they were modified in Windows Explorer.

#### Warning for Locally Saved Files

| [Image: AdvisorNotifications.png \| file: AdvisorNotifications.png] | **Warning** <br> It is **very important** to not change the structure or location of any files and folders that are created in your ***ImportedData*** folder. Any moving of files must be *done with care* as you can cause the editor to be unable to trace all required files when it needs to package assets. |
| --- | --- |

<br>

# Props and Sub Objects

## Component

Props and other objects in Cities: Skylines II are separated into different categories based on their use and function. <br> Any object-like asset that is placed on another is considered a ‘sub object’ and can therefore be found in the **Object Sub Objects** component on the asset you’re decorating.<br> Objects such as light fixtures, trash bins, benches, markers and placeholders are all included under **Object Sub Object** component once they are bound onto an asset.

### Common Props Types

[Image:  | file: Assets_CommonPrinciplesBench.jpg] — Caption: A typical base game bench - notice the sitting markers designated for citizens.

- **Regular Props:** - Decorative only items such as flowers, plants, AC Units, vents and so on fall into this category. These types of props require no interaction from the pedestrian AI and as such they do not require access to walking areas, lanes or networks.
- **Dynamic Props:** - Benches, chairs, sundecks, tables are part of dynamic props that will be interacted with by citizens. These props, per function, will require an area or network that has a pedestrian lane so they can be connected to the rest of the pedestrian routing in the building.
- **Light Props:** - Light props are functional items that also include a physical light effect that can be turned on/off depending on the in-game day/night cycle. Light props are placed just like the normal props.

: *Note*: Light props should be used carefully and not excessively. Too many lights in a small space will cause rendering artifacts.

### Placeholder and Random Props

[Image: Assets CommonPrinciplesRandomProps.jpg | file: Assets_CommonPrinciplesRandomProps.jpg] — Caption: 

Placeholder and Random props work as an identifier. They are visually represented by a placeholder mesh and checker textures once they are placed inside a building lot.

- **Placeholder Props:** - These are identifier props that change the mesh of the prop based on specific conditions. Placeholder props are commonly used on networks or assets where player interaction influences the visual representation of the prop. For example: lane direction markers, road signage, and roadside tree placement have placeholder props that allow the game to swap these with different props depending on the situation.
- **Random Props:** - If you want some variety in the prop style and prefer it to be randomized, you can use randomised props. You can find these props in their respective sections in the asset browser, or simply by searching the term ‘Random’. <br>

When your asset is placed or spawned in-game the Random or Placeholder prop will choose from a pool of assets that have it listed in their **Spawnable Object** component, creating random variation for that sub object. The probability of the sub object being spawned is based on the probability setting in each respective asset’s **Spawnable Object** component. <br> If you would like to randomize an entire group of props and prefer them to switch styles together, they should be under a shared group index, preferably a unique group index for these props.

### Using Props

- Once you’ve selected an appropriate asset, make sure the “Binds overlapping items to a building” snapping option is toggled on.
- Placing a sub object onto a host asset is as simple as ‘point and click’.
- The mouse uses raycasting to determine the target location. Make sure you have a direct line of sight for where you would like to place your sub object.
- Raycasting below ground requires a clear line of sight. Terrain, meshes and other sub objects may obstruct the raycasting, so using Clip Surfaces and the underground view will allow you a clear line of sight.
- Investigate the different [Snapping options](https://cs2.paradoxwikis.com/Editor:_Snapping_and_Tool_Modes) you can use.
- Fine tune any placed prop by clicking on it and using the Sub Object Parameters as detailed below.

<br>

### Markers and Spawners

[Image: Assets CommonPrinciplesMarkers02.jpg | file: Assets_CommonPrinciplesMarkers02.jpg] — Caption: 

Markers and Spawners are functional props that are used to route pathfinding inside an asset, or spawn other assets (like animals).<br> With the exception of animal spawners, markers and spawners cannot work alone as they need access to physical spaces (such as roads, lanes, areas) to spawn pedestrians or vehicles.

There are multiple spawner and markers for pedestrians use:

- **Pedestrian Access Location:** - These are markers used to connect two adjacent areas or an area with a path/road, allowing pedestrian flow. These markers are also used to control the flow of pedestrian AI and point where they should enter the building lot.
- **Pedestrian Spawn Location:** - These are markers that represent ‘doors’ for pedestrians. They can be used by pedestrians to enter or exit a building, or to teleport between other markers that are considered a door, whether another Pedestrian Spawn Location or a Restricted Spawn Location.
- **Restricted Spawn Location:** - These are markers that represent private or restricted ‘doors’ for pedestrians. They can only be used by pedestrians that live on the asset, or are employed on the asset. As long as they respect those restrictions, pedestrians can use them to enter or exit a building, or to teleport between other markers that are considered a door, whether a Pedestrian Spawn Location or another Restricted Spawn Location.

There are also spawn markers for vehicles.

- **Car Spawn Location:** - Used to spawn wheeled vehicles from depots. Requires an invisible road or vehicle path connection.
- **Car Garage Location:** - Designated marker to spawn or despawn parked vehicles inside a garage.
- **Tram**-, **Train**-, or **Subway Spawn Location:** - Used on their respective depot building. They require a physical tram, train or subway track to spawn vehicles.
- **Helicopter Spawn Location:** - Used to designate the landing pad for helicopters. Helicopter spawn location does not require helipad decorations; you can create your own custom helipad decoration or integrate the helipad into the building mesh. However you need to designate the radius of the restricted airspace around the pad. **Helipad Airspace** markers come in three different sizes. Use whichever is more convenient and realistic.

: *Note: The game will not spawn any building colliding with the airspace.*

### Using Markers

- Once you’ve selected a marker, make sure the “Binds overlapping items to a building” snapping option is toggled on.
- All markers have an effective radius to attach to nearby networks, lanes, props and areas.
- Pedestrian Access Locations are used to connect two adjacent areas, or one area to one lane/road.
- Pedestrian-, and Restricted Spawn Locations should be placed further inside the mesh, usually behind a modelled door. This will prevent them from being spawned or despawned visibly to the camera.
- You should avoid placing spawners and door markers too close to the edge of the lot. The game may re-route pathfinding between markers of two different buildings if the path is shorter.
- If you have two large adjacent areas that are supposed to be connected, consider placing multiple markers along the border to provide multiple transition paths for pedestrians.
- Vehicle spawners should be placed further inside the building mesh, usually behind a modelled garage door, farther enough for the vehicle that is expected to be spawned to be hidden from view as it does. For longer vehicles such as fire trucks, buses, trains and trams, consider creating a network layout that reaches deep inside the building and then place the spawners in those locations. You can check the base game fire station and train depot as a reference.
- You can place markers underground. Switch to the underground view and place the markers. Any marker that is underground will not be interactable in above ground mode.
- Avoid placing any vehicle spawn markers too close to the edge of the lot, even if they are properly connected to the in-lot paths and networks. The game may override in-lot routing and directly spawn vehicles to a road adjacent to the building instead. You can test the accessibility by using the gizmo tool.

## Sub Objects Parameters

[Image: Assets CommonPrinciplesSubObjects.png | file: Assets_CommonPrinciplesSubObjects.png] — Caption: 

In order to edit any sub object properties you can either browse the list on the Object Sub Object component, or simply select the sub object placed on the asset. Either option will provide identical Sub Object Parameters to edit. For sub objects (including trees) you have the following parameters:

- **Object:** - Lists the selected sub object in a dropdown. You can click on this dropdown list and swap the prop with another object.
- **Position:** - Registers the current coordinates of the sub object with respect to the center of the lot. Y is the world vertical axis. X is the width axis and Z is the depth axis. Editing these values will update the sub object’s position.
- **Rotation:** - Registers the current rotation of the sub object with respect to the lot. Editing these values will update the sub object’s angles of rotation.
- **Parent Mesh:** - Registers which mesh the prop is being attached to.
  - Parent Mesh -1 is always the world terrain, any sub object assigned this will attempt to match the height of the terrain the host asset is placed or spawned on.
  - Parent Mesh 0 is the mesh listed as ‘element 0’ in the meshes list of the host asset.
  - Parent Mesh 1 and so on is the mesh listed as ‘element 1’ in the meshes list of the host asset.
  - Parent Mesh 1000 and above show when you have parented a sub object to another sub object, and so on within the same host asset.
- **Group Index:** - Group index is used to link any exact same assets to have a shared spawning behaviour.
  - Grouped sub objects usually share the same probability parameters. When the game spawns these assets with the same group index, it will apply the same probability result to all of them. For example: assign 10 trees of the same type of tree with group index 0, and they will all spawn together or not, based on their grouped probability.
  - In a group with different probabilities, the lowest spawn probability is applied to the entire group.
  - Applying a Group Index of -1 to sub objects will cause them to act independently in terms of spawn rate.
  - Sub objects that are different, but are part of the same style set (like duct pieces) can have the same Group Index applied and spawn together as a group.
- **Probability:** - Dictates the possibility of the sub object appearing on the host asset per placement or spawn. Some of the base game props have probability set less than 100% to provide visual randomisation by default.
- Markers, and other important props should be set at 100 % probability at all times.

# Areas and Surfaces

## Component

Areas and surfaces can be found in their respective categories located in the asset browser. While there are decorative surfaces such as tiles or grass surfaces, Cities: Skylines II also features areas that are used to route pedestrians inside the asset lot. There are also special surface types that are used to clip the terrain or clear areas. Any added area or surface is listed inside **Object Sub Areas** component.

### Areas

[Image: Assets CommonPrinciplesAreas.jpg | file: Assets_CommonPrinciplesAreas.jpg] — Caption: 

Areas are functional spaces used by pedestrians to navigate inside the host asset. Areas, compared to paths and lanes, are open spaces. In other words, pedestrian pathfinding aims to disperse the pedestrian flow across the area, while still respecting the optimal pedestrian route. The transition between different areas are achieved by placing Pedestrian Access Location markers on the boundary of 2 separate areas..

The supported pedestrian areas are::

- **Walking Area**: - This is the most common area type for pedestrians. Walking areas are used to create pedestrian navigation and flow inside the host asset, usually between the sidewalk or path the host asset is located near, and end points within the asset, like Pedestrian Spawn Locations, or Bench props and other sub objects with activity locations.
- **Hangaround Area**: - This is the area where pedestrians can idle or create idle groups. Hangaround areas are also used on public transport assets to create functional waiting platforms for transit vehicles. Hangaround areas can still be used for simple navigation.
- **Gympark Area**: - Gympark area is the location where pedestrians can perform physical activities. Gympark areas can still be used for simple navigation.
- **Park Area**: - Park area is the location where pedestrians idle by lying on the floor, effectively ‘sunbathing’, practicing yoga and other simple park activities. Park areas can still be used for simple navigation.

### Using Areas

[Image: Assets CommonPrinciplesPropCollision.jpg | file: Assets_CommonPrinciplesPropCollision.jpg] — Caption: 

- Once you’ve selected an area, make sure the “Binds overlapping items to a building” snapping option is toggled on.
- Areas are node based shapes, where you plot out multiple nodes to create a perimeter that connects back to the original node, creating an area for navigation.
- Since the game will aim to distribute pedestrians across the area, you should aim to keep the area clean of any props or objects. Pedestrians can walk anywhere inside the area, so if there are props overlapping the area, pedestrians may navigate through them.
- You can have disconnected and different areas across the host asset, for example a rooftop garden. The connection between these areas can be achieved with either Restricted or Pedestrian Spawn Locations acting as ‘doors’ between the areas.
- If you want to place dynamic props on places like balconies, you will need a walking area on the balcony for the dynamic prop to connect to and the area itself should be connected with a Restricted or Pedestrian Spawn Location that connects to another providing a path to the front of the asset. The dynamic prop should be positioned as close to the desired area as possible, as it will attempt to connect to the closest area - if there are multiple areas around the prop, make sure it connects to the correct area using the Pathfinding Debug System gizmo.
- For larger spaces such as backyards, gardens and so on, you can use either walking, hangaround, park or gympark areas.

### Surfaces

[Image: Assets CommonPrinciplesSurfaces.jpg | file: Assets_CommonPrinciplesSurfaces.jpg] — Caption: 

Surfaces are mostly decorative areas that can be used on the building lot. The base game provides a selection of surfaces and variations for you to use on your buildings.

### Using Surfaces

- Once you’ve selected a surface, make sure the “Binds overlapping items to a building” snapping option is toggled on.
- The creation of a surface is identical to areas. Surfaces are node based shapes, where you plot out multiple nodes to create a perimeter that connects back to the original node, creating an area to fill with the decorative surface material.
- Unlike areas, surfaces can only be used on the terrain and they cannot be elevated.
- Placeholder surfaces can be used to randomize surface visuals from a predetermined pool of surface assets, similar to placeholder props.
- Surfaces often have a predetermined render order that may affect your usage.
- Surfaces cannot be removed by Clear Area.

### Special Use Cases

#### Clear Area

[Image:  | file: Assets_CommonPrinciplesClearArea.jpg] — Caption: Fire Station extension features Clear Area, in order to remove solar panels on the main building when it is placed.

Clear Area is a unique area type that is used on building extensions in order to clean up the location in the host building lot on which the extension is being placed. It clears any prop, effect, decoration, network, lane or other areas, including within a limited height collision.

- Clear Area cannot delete surfaces.
- When you’re working with extension upgrades, you can add the host asset’s mesh as an additional, temporary mesh on the upgrade, then create the outline of the clear area where desired. You can then delete the main mesh from the extension.

#### Clip Surface

Clip Surface is used to create a precise void cut into the terrain. It can be used for assets featuring underground passages, or sunken elements such as parking lots, terraces or underground entrances. Clip Surface works like any other surface.

## Object Sub Area Parameters

[Image: Assets CommonPrinciplesSubAreaComponent.png | file: Assets_CommonPrinciplesSubAreaComponent.png] — Caption: 

When you add an area or surface to an asset, the game automatically generates an **Object Sub Areas** component for it. The component is made similarly to the object container, and can be toggled at any time.

- **Area Prefab:** - Each area is listed as an element. You can check individual elements and swap your existing surfaces via the Area Prefab dropdown list.
- **Node Positions:** - An area comprises multiple nodes. Each node is defined by its 3D world space coordinates, relative to the host asset’s pivot point. These nodes are exposed to the creator inside the container called Node Positions.
- **Parent Meshes:** - For nodes and thus areas parented to a mesh, each node receives an identical element ID located in this list. The hierarchical value of nodes relative to meshes are identical as parent mesh index of props;
  - Element value -1: is always the world terrain, any node assigned this will attempt to match the height of the terrain the host asset is placed or spawned on.
  - Element value 0: the node is parented to the mesh listed as ‘element 0’ in the meshes list of the host asset.
  - Element value 1: the node is parented to the mesh listed as ‘element 1’ in the meshes list of the host asset, and so on.

: *Note: For transit stations’ hangaround areas, make sure all area nodes on the platform locations are at identical heights and parented to the same mesh.*

# Networks and Paths

[Image: Assets CommonPrinciplesAreasvsNets.jpg | file: Assets_CommonPrinciplesAreasvsNets.jpg] — Caption: 

## Component

Networks and paths are functional lot elements that ensure proper pedestrian and vehicle routing around a host asset. Unlike areas, networks are about precision. They provide lane bound pathfinding, which makes them a good alternative for routing pedestrians through locations that require precise pathfinding, such as overpasses and corridors. Networks will usually attach to networks outside of the host asset, without the need of an access location marker.

Routing vehicles is only possible via networks and the lanes within them. There are also combined networks that allow integrated routing of both vehicles and pedestrians. These are useful for areas like garages where vehicle accessibility is needed and pedestrians are expected to leave the garage via road access. Any network or path that is added to the building is listed under **Object Sub Nets** component.

### Common Networks

[Image: Assets CommonPrinciplesInivisiblePaths.jpg | file: Assets_CommonPrinciplesInivisiblePaths.jpg] — Caption: 

These are common networks that are often used on assets:

- **Invisible Car Path - 1xOneway:** - Contains a single, one-way car lane, no pedestrian lanes. Good for narrow driving routes that loop around the asset. Invisible when the host asset appears in-game.
- **Invisible Car Path - 1xOneway 1xBay:** - Similar to Invisible Car Path - 1xOneway but with an extra parallel parking lane adjacent to the main car lane. No pedestrian lanes. Good for narrow driving routes that also require some form of parking, or temporary parking like taxi stands. Invisible when the host asset appears in-game.
- **Invisible Car Path - 1xTwoway:** - Contains a single, two-way car lane, no pedestrian lanes. Good for a driveway, as it allows a car to enter and exit a garage. Invisible when the host asset appears in-game.
- **Invisible Car Path - 2xTwoway:** - Contains two separate car lanes, one driving forward, one driving backward and no pedestrian lanes. Good for street-like vehicle access that may have more traffic than a single lane could handle. Invisible when the host asset appears in-game.
- **Invisible Road Path - 1xOneway:** - Contains a single, one-way car lane with two-way pedestrian lanes on either side of the car lane. Good for narrow driving routes that loop around the asset. Invisible when the host asset appears in-game.
- **Invisible Road Path - 1xTwoway:** - Contains a single, two-way car lane with two-way pedestrian lanes on either side of the car lane. Good for a driveway, as it allows a car to enter and exit a garage. Invisible when the host asset appears in-game.
- **Invisible Road Path - 2xTwoway:** - Contains two separate car lanes, one driving forward, one driving backward and with two-way pedestrian lanes on either side of the pair of car lanes. Good for street-like vehicle access that may have more traffic than a single lane could handle. Invisible when the host asset appears in-game.
- **Invisible Road Path - 2xTwoway 2xPerpendicular:** - Contains two separate car lanes, one driving forward, one driving backward and with two-way pedestrian lanes on either side of the pair of car lanes. Also has on either side, perpendicular, procedurally generated parking decals that allow vehicles to park. Good for custom street-like parking lot spaces. The car and pedestrian lanes are Invisible when the host asset appears in-game, the parking decals stay visible.

<br>

### Using Networks

[Image: Assets CommonPrinciplesParking.jpg | file: Assets_CommonPrinciplesParking.jpg] — Caption: 

- Once you’ve selected a network to use, make sure the “Binds overlapping items to a building” snapping option is toggled on.
- Networks do not require any other marker to be connected with the outside lot, they work based on proximity: it is sufficient to have one node close to the edge of the lot to allow the network to be accessible.
- Networks featuring both pedestrian and vehicle routing can intersect with networks which provide either pedestrian or vehicle only routing.
- Networks containing pedestrian lanes can be connected to pedestrian areas, provided there is an Pedestrian Access Location marker connecting the network and the area.
- Certain props will require proximity to networks, usually parking lot markers, or vehicle spawn markers. These markers need to be close to the network as much as possible to ensure vehicle routing to the marker is accurate.

: *Note: When using the Pathfinding Debug System gizmo, car lanes inside of networks are shown as white lines and arrows, pedestrian lanes are shown as green lines.*

## Sub Nets Parameters

[Image: Assets CommonPrinciplesSubNetsComponent.jpg | file: Assets_CommonPrinciplesSubNetsComponent.jpg] — Caption: 

**Object Sub Net** component contains all networks placed in the building lot. Each network segment is separated into elements and listed as shown in the image. The asset creator has the ability to edit dragged segments and adjust them manually.

- **Invert When:** - This is a dropdown above the listed elements of Sub Nets, and is applied to all networks on this component. Select from the options to determine when the direction of the lanes within a network should be inverted (flipped). Usually assets made in the editor follow the RHD lane direction, so if you wish to support LHD you would select “LeftHandTraffic” in the dropdown so when a player loads the asset in a LHD save, the lanes will correctly invert and match the LHD setting.
- **Net Prefab:** - Each network is listed as an element. You can check individual elements and swap your existing networks via the Net Prefab dropdown list. Swapping segments like this may break the whole composition of the network, so use with caution.
- **Bezier Curve:** - All networks, lanes and fences in Cities: Skylines II follow the [Bezier Curve](https://en.wikipedia.org/wiki/B%C3%A9zier_curve/) method.
  - **Point A and D** represent the end nodes of your segment.
  - **Point B and C** are mid-control points, these help to define any curve to a segment.
  - **Point B and C** cannot overlap with Point A and D or share identical coordinates.
- **Node Index** demonstrates the connection state between nodes and their segments. If nodes share the same index number between different segments, then it means those nodes are intersections between the segments in question. Node Index is generated based on the order segments are drawn. Indexes can be re-generated if segments are deleted in the asset, so the game will re-index remaining nodes.
- **Parent Mesh** indicates which mesh element it is attached to.
  - **-1:** - is always the world terrain, any node assigned this will attempt to match the height of the terrain the host asset is placed or spawned on.
  - **0:** - the node is parented to the mesh listed as ‘element 0’ in the meshes list of the host asset.
  - **1:** - the node is parented to the mesh listed as ‘element 1’ in the meshes list of the host asset, and so on.
- **Upgrades:** - are used to assign and trigger different states on the segment such as its elevation.

# Lanes & Fences

## Component

Lanes are decorative segments that behave similarly to networks. Lanes are considered more flexible and easier to use - for example: in place of manually repeating a prop along a length - as it solves the problem of aligning props individually to create a wall. Lanes also behave like networks, offering some degree of flexibility to expand or shrink the mesh, instead of clipping wall props into each other to make up a shorter distance.

When you add a lane to your host asset it will automatically create a **Object Sub Lanes** component.

### Common Types of Lanes

These are common types of lanes that can be used in assets:

- Fences
- Hedges
- Road Markings
- Cables

: *Note: There are other assets that are mechanically lanes, but should only be used as a part of a network asset, not standalone. If used standalone, they can cause extreme pathfinding issues for the host asset.*

### Using Lanes for Decoration

- Unlike props, lanes have a collision box and allow adjacent fences on bordering lots to delete each other if there’s an overlap. This removes the z-fighting issue on lot walls since only one fence will be kept, shared by two adjacent lots.
  - The collision box depends on the mesh, but it is usually around 2m width from the centerline.
- Some decorative lanes have placeholder variants. These behave similar to placeholder props, offering some visual variety by randomizing per spawn/placement of the host asset.
- Lanes can be dragged on elevated surfaces such as balconies or rooftops depending on your snapping options.

## Sub Lanes Parameters

**Object Sub Lanes** component contains all lanes placed in the building lot. Each lane segment is separated into elements just like the Object Sub Nets component. The asset creator has the ability to edit dragged segments and adjust them manually.

- **Lane Prefab:** - Each lane is listed as an element. You can check individual elements and swap your existing lanes via the Lane Prefab dropdown list.
- **Bezier Curve:** - All networks, lanes and fences in Cities: Skylines II follow the [Bezier Curve](https://en.wikipedia.org/wiki/B%C3%A9zier_curve/) method.
  - **Point A and D** represent the end nodes of your lane segment.
  - **Point B and C** are mid-control points, these help to define any curve to a lane segment.
  - **Point B and C** cannot overlap with Point A and D or share identical coordinates.
- **Node Index** demonstrates the connection state between nodes and their segments. If nodes share the same index number between different segments, then it means those nodes are intersections between the segments in question. Node Index is generated based on the order segments are drawn. Indexes can be re-generated if segments are deleted in the asset, so the game will re-index remaining nodes.
- **Parent Mesh** indicates which mesh element the lane is attached to.
  - **-1:** - is always the world terrain, any lane node assigned this will attempt to match the height of the terrain the host asset is placed or spawned on.
  - **0:** - the lane node is parented to the mesh listed as ‘element 0’ in the meshes list of the host asset.
  - **1:** - the lane node is parented to the mesh listed as ‘element 1’ in the meshes list of the host asset, and so on.

# Effects

[Image: Assets CommonPrinciplesEffects.jpg | file: Assets_CommonPrinciplesEffects.jpg] — Caption: 

## Component

Cities: Skylines II buildings can be decorated with various effects to give a visual or audio feedback to the player when the asset is operational or impacted by an incident. <br> Effects that can be assigned to a host asset can be found inside the Effects category. Any propped effect is listed under the **Effect Source** component on the host asset.

### Common Effects

- **Fire and Smoke Effects:** - These effects are animated sprites that are placed on the asset to visualise a fire outbreak.
- **Sounds:** - Sound effects are often used for service and signature buildings. Sound effects provide sound on 3 axes based on distance from the effect marker. As such, they should be placed relatively at the center of the asset mesh or where the sound makes the most sense.
- **Light Sources:** - Light sources can be placed independently on an asset to emit light.

### Using Different Effects

- Smoke and ember effects can be used to simulate fire.
- When adding fire effects to an asset, try to disperse them across the asset realistically. If there are multiple windows sharing the same parallax interior (as in, it’s the same room) then they should all have matching fire or smoke effects to reflect they are the same room.
- Generator props, AC units, doors are good locations to add fire or smoke effects.
- Very tall buildings can have their sound effects higher off the ground.
- Sound effects are not needed on individual spawnable buildings, as their zone prefab assigns their sound effects.
- Sound effects are usually named after the base game asset they are used on, so they can be searched via prefab names, with the effect category filtering (“PoliceStation”, “SignatureOffice” etc.).
- You should only place one sound per asset.
- Light Source effects should be used carefully and not excessively. Too many light sources in a small space will cause rendering artifacts.

## Effect Parameters

Fire, sound and light effects share the same set of options. They can be customized by individually selecting the effect on the host asset or using the list in the Effects Component.

- **Effect:** - container lists the name of the effect prefab and can be swapped with any other effect from the dropdown list.
- **Position Offset:** - indicates the location of the effect gizmo with respect to the host asset.
- **Rotation:** - is used to rotate the effect, it can be used to fine tune light effects.
- **Scale:** - is not used for effects at the moment.
- **Intensity:** - is used to adjust the emission of light effects. Intensity can be set per light effect and doesn't carry over other instances of the same prefab effect.
- **Parent Mesh:** - indicates which mesh element the effect is attached to.
- **Animation Index** - is used for effects working with animations. Usually this is left as default.

# Thumbnails

## Component

When an asset is designed to show in the in-game menu, a thumbnail needs to be assigned to the asset. In Cities: Skylines II, asset thumbnails are all 1:1 ratio, usually 128x128 pixels. Adding the **UI Object** component to an asset allows you to choose an appropriate thumbnail.

## UI Object

- **Group:** - this is a dropdown that allows you to select your desired UI category the asset should be assigned to in the in-game menu. It’s a good practice to compare UI Objects to built-in assets.
  - For upgrades, the group must always be set to ‘none’, which is the default group when adding a new UI Object.
- **Priority:** - this is a number that assigns the order the asset will appear in compared to other assets in the same menu. Usually priority is determined by the creator, arranging it amongst existing built-in assets based on relative size, cost, maintenance and how powerful it is within its own category of assets. If an asset has the same priority as another, the game will show them grouped together in the menu in a random order.
  - For upgrades, the priority can be set to determine the order in the upgrades menu on the host asset.
- **Icon:** - the creator doesn’t usually need to be concerned with the url, unless you wish to re-use an existing icon from a built-in asset. In which case you’d locate the url of that icon and paste it here. Otherwise you would use the icon selector by clicking the default icon:
- **Icon selector:**
  - Opens a list view of all .png images already located in the `..AppData\LocalLow\Colossal Order\Cities Skylines II` directory.
  - “select from disk” allows you to find and select any other supported file type - including .svg - located **outside** of the `..AppData\LocalLow\Colossal Order\Cities Skylines II` directory.
- **Is Debug Object:** - should remain unchecked.

<br>

---

: *Return to: [Modding](https://cs2.paradoxwikis.com/Modding)*

: *Next suggested guide: [Assets: Package, Share and Upload](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload)*
