# Train Station Measurements

- Source: https://cs2.paradoxwikis.com/Train_Station_Measurements
- This page was last modified on 20 June 2026, at 12:40.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

This is a [Community-Made Guide](https://cs2.paradoxwikis.com/Community-Made_Guides) to use as a reference when modelling a train station in a 3D modelling program.

The measurements are meant to be a guide for supporting the current maximum lengths of base game trains (as of game version 1.5), and the clearances of the power poles that hold the catenary wires.

The measurements may also be useful for making train vehicles, as it indicates the loading gauge supported by the current game's train network and base game stations.

You can of course model however you like, it may just mean some trains are not suited to stations that don't meet these measurements.

## Train Stations: Net Placement

This first document shows a plan view of the Train Station 01 base game asset, and measures the distance between nodes, and the minimum platform length that would serve standard length trains.

[Image:  | file: TrainStation_NetPlacement.png] — Caption: click to enlarge — Image description (added during capture): Plan drawing 'TRAIN STATION: NET PLACEMENT', all dimensions in metres. Station track shown as dashed cyan outline along a centreline, with a node centre at each end. 212 = MINIMUM BETWEEN NODES; 160 = MINIMUM PLATFORM LENGTH (centred on the station). Note: if node is located outside the lot, a minimum of 6M offset (6.0*) from the lot edge is required. Legend: dash-dot line = centreline; dashed = station track.

- Currently the base game asset has the node of the train track placed 6m beyond the lot boundary. This of course is not a requirement, just an indication of best practice for the simplest approach.
- If you would like to support the length of the base game trains on your station:
  - 212m between the nodes allows enough space for the trains to pull in, and reverse back along the way they came if that is required.
  - Making sure you have at least 160m long platforms will mean the trains can fully pull in and their doors all align to the platform.

## Train Stations: Profile Clearances

This document is made as a cross section of the train tracks, showing an indicative loading gauge based on the clearances possible with the current base game catenary power poles.

[Image:  | file: TrainStation_TrainClearance.png] — Caption: click to enlarge — Image description (added during capture): Section drawing 'TRAIN STATION: PROFILE CLEARANCES', all dimensions in metres. Ground at Y = 0. Two tracks; each track centreline is 3.75 from the network centreline (EQ spacing each side of each track centreline); 7.5 = MINIMUM WIDTH BETWEEN PLATFORMS; 1.25 extra each side out to the power poles; 10.0 = MINIMUM CLEARANCE OF POWER POLES. PLATFORM HEIGHT* 0.85 (*as indicated by Train Station 01). 6.0 = CATENARY WIRE CLEARANCE; 7.7 = OVERALL POWER POLE CLEARANCE. Loading gauge shown dashed cyan.

- Train tracks are set -0.2m into the ground, below y=0. This is an automatic displacement, so your network node y-values should still remain 0, unless you choose to adjust that.
- Platform heights of Train Station 01 in the base game are 0.85m off the ground. This can vary and is entirely up to the creator and how much they want to align to the current base game vehicles.
- While the lanes of train tracks are 4m wide, the actual width between the platforms is less. In order to avoid clipping through some platforms of base game stations, measuring tracks as 3.75m max widths and allowing 7.5m between platform edges 'should' be fine.
- If you wish to model to avoid clipping the catenary power poles, you should allow 10m width and at least 7.7m to avoid the poles and tops of each pole.

There is also [Subway Station Measurements](https://cs2.paradoxwikis.com/Subway_Station_Measurements), that covers measurements from some base game subway stations.

<br>

---

: *Return to: [Community-Made Guides](https://cs2.paradoxwikis.com/Community-Made_Guides)*
