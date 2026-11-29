# Subway Station Measurements

- Source: https://cs2.paradoxwikis.com/Subway_Station_Measurements
- This page was last modified on 20 June 2026, at 12:40.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

This is a [Community-Made Guide](https://cs2.paradoxwikis.com/Community-Made_Guides) to use as a reference when modelling a subway station in a 3D modelling program.

The measurements are meant to be a guide for supporting the current maximum lengths of base game subway vehicles (as of game version 1.5), and the clearances of the modelled roof in the overground subway station and the height clearances of the tunnel in the subway underground entrance asset.

The measurements may also be useful for making subway vehicles, as it indicates the loading gauge supported by the current game's subway network and base game stations.

You can of course model however you like, it may just mean some subway vehicles are not suited to stations that don't meet these measurements.

## Subway Stations: Net Placement

This first document shows a plan view of both the Subway Station 01 and Subway Station 02 base game assets, and measures the distance between nodes, and the minimum platform length that would serve standard length subway vehicles.

[Image:  | file: SubwayStation_NetPlacement.png] — Caption: click to enlarge — Image description (added during capture): Plan drawing 'SUBWAY STATION: NET PLACEMENT', all dimensions in metres. Top: station with a small footprint (entrance only): 200 between node centres. Bottom: station with full platform building: 148 = MINIMUM PLATFORM LENGTH, 184 = MINIMUM BETWEEN NODES; node offset 6.0* (if node is located outside the lot, a minimum of 6M offset from the lot edge is required). Legend: centreline (dash-dot), station track (dashed).

- Currently the base game asset has the node of the subway track placed 6m beyond the lot boundary. This of course is not a requirement, just an indication of best practice for the simplest approach.
- If you would like to support the length of the base game subway vehicles on your station:
  - Using the overground as a minimum, 184m between the nodes allows enough space for the subway vehicles to pull in, and reverse back along the way they came if that is required.
  - Making sure you have at least 148m long platforms will mean the subways can fully pull in and their doors all align to the platform.

## Subway Stations: Profile Clearances

These document is made as a cross section of the train tracks, showing an indicative loading gauge based on the clearances possible with the current base game station models and tunnels.

#### Overground Subway Station

[Image:  | file: OvergroundSubwayStation_SubwayClearance.png] — Caption: click to enlarge — Image description (added during capture): Section drawing 'OVERGROUND SUBWAY STATION: PROFILE CLEARANCES', all dimensions in metres. Ground at Y = 0. Two tracks, each with a 3.3 wide loading gauge (EQ either side of track centreline); 3.65 from network centreline to outer loading-gauge edge each side; 7.3 = OVERALL MINIMUM CLEARANCE (width); 8.0 = WIDTH BETWEEN PLATFORM EDGES*; PLATFORM HEIGHT* 0.85; 4.3 = OVERALL MINIMUM CLEARANCE (height). *As indicated by base game assets.

#### Underground Subway Station

[Image:  | file: UndergroundSubwayStation_SubwayClearance.png] — Caption: click to enlarge — Image description (added during capture): Section drawing 'UNDERGROUND SUBWAY STATION: PROFILE CLEARANCES', all dimensions in metres. Ground at Y = 0; NET HEIGHT Y = -20*. Centre island platform: 4.0 + 4.0 HALF PLATFORM WIDTH, PLATFORM HEIGHT 1.0. Tracks either side, each loading gauge 3.3 wide (EQ/EQ); 7.65 from network centreline to outer gauge edge each side; 15.3 = OVERALL MINIMUM CLEARANCE (width); 4.3 = OVERALL MINIMUM CLEARANCE (height). Tunnel ceiling and tunnel entrance beam marked. Entrance building above ground with INVISIBLE PEDESTRIAN PATH NETWORK WIDTH* 2.0. *As indicated by base game assets.

- Subway tracks are set -0.2m into the ground, below y=0. This is an automatic displacement, so your network node y-values should still remain 0, unless you choose to adjust that.
- Platform heights of Subway Station 02 in the base game are 0.85m off the ground. This can vary and is entirely up to the creator and how much they want to align to the current base game vehicles.
- Platform heights of underground subway stations are mandated by the modelled island platform that is part of the subway station track. This is 1m in height measured from the network node's y value.
- While the lanes of subway tracks are 4m wide, the actual width between the platforms, and other station elements is less. In order to avoid clipping through some platforms of base game stations, measuring tracks as 3.3m max widths 'should' be fine.
- The height clearance is particularly important as it is derived from the tunnel meshes. A subway tunnel has a height clearance of 4.3m.
- Underground Subway Station 01 has its networks placed at -20m below ground level, however this can be slightly shallower, but you should take care to not have issues on sloped terrain.

There is also [Train Station Measurements](https://cs2.paradoxwikis.com/Train_Station_Measurements), that covers measurements from some base game train stations.

<br>

---

: *Return to: [Community-Made Guides](https://cs2.paradoxwikis.com/Community-Made_Guides)*
