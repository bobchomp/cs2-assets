# Applying Animation Curves to Multiple Emissive Light Sources

- Source: https://cs2.paradoxwikis.com/Applying_Animation_Curves_to_Multiple_Emissive_Light_Sources
- This page was last modified on 7 July 2026, at 15:21.
- Captured: 2026-11-29 via Claude in Chrome (faithful copy of main content; images described in text)

---

| [Image: Ambox warning blue construction.png \| file: Ambox_warning_blue_construction.png] | **This article is undergoing a major [reconstruction](https://cs2.paradoxwikis.com/Template:Under_construction).**<br> You are welcome to assist in its overhaul. |
| --- | --- |

This is a [community-made guide](https://cs2.paradoxwikis.com/Community-made_guides) that covers how to use animation curves with the [Cities: Skylines II](https://cs2.paradoxwikis.com/Cities_Skylines_II) multi-emissive pipeline.

## Getting started

This guide assumes that you are already familiar with the [pipeline for Prop creation](https://cs2.paradoxwikis.com/Asset_Pipeline:_Props) in Cities: Skylines II, and the process of setting up [multi-emissive maps and ID pairs](https://cs2.paradoxwikis.com/Asset_Pipeline:_Props#Textures).

Animation curves can be applied to any light detected by the game, but the power comes through the use of this pipeline on multiple sources which requires the use of multi-emissive maps and ID pairs. Remember that triangles can support up to four separate lights, which enables deeper customisation detailed in some of the later examples. The contents of this article have been structured with the multi-emissive pipeline in mind.

If you are intending to use these tools to implement animated architectural lighting on a building, it is recommended that these elements be separated from your building's main mesh and imported separately as a prop. This prop can be bundled with your building during the [packaging stage](https://cs2.paradoxwikis.com/Assets:_Package,_Share_and_Upload), and shipped as part of the same item on PDX Mods. Maintaining a consistent origin within 3D space across both objects can ensure proper, and easy alignment within the editor.

## Post-import checks

### Setting yourself up for success

If your asset fails to import, or the game crashes during import, it is most likely that the format of the Emissive ID maps do not meet the standards set out in the pipeline for Prop creation. Return to the [pipeline for Prop creation](https://cs2.paradoxwikis.com/Asset_Pipeline:_Props) page to review the requirements, and ensure your files meet these.

[Image:  | file: MEAC_pairings.gif] — Caption: An animated GIF demonstrating the relationship between an RGB-A Emissive map and a greyscale Emissive ID map

Common issues include:

- Using an RGB-A formatted image with grey colours instead of an actual greyscale formatted image
- Painting onto your Emissive ID map using a brush with anti-aliased edges
- Using an area selection tool with feathering applied
- Converting from an RGB-A image to a greyscale image, adding noise to the Emissive ID map due to dithering

Emissive ID maps should be set up as greyscale images from the outset, not converted after the fact, and you should only use completely solid brushes or full, non-feathered selections when adding your ID areas. This is what is meant when Emissive ID maps are said to require "pixel-perfect" data - it ensures that they only contain areas made up of exact, whole pixels of the same individual grey value.

Although the data your Emissive ID maps must be pixel-perfect, their layout does not need to be. There is no need to exactly match the layout of the data on your Emissive ID maps with your UV islands, or the layout of your RGB-A Emissive Maps. Despite this flexibility, each ID **must still** **be** a consistent colour across a contiguous, pixel-perfect area.

The image to the right shows how two lights on an RGB-A Emissive map relate to the the data on a greyscale Emissive ID map. Although the lights on the Emissive map are of a specific shape, their corresponding greyscale IDs are simple squares overlaid across an area on the Emissive ID map sufficient to cover these lights.

Following a successful import, it's also recommended to save the asset and restart the game before making too many adjustments to its attributes. This ensures that the import is retained even if the editor crashes while setting up your animations. Save your asset by clicking the (⋯) button next to your asset name and selecting the save option. Then, quit and relaunch the game.

You should also avoid using any mods in the editor, only using those which have been specifically intended for use in this part of the game (e.g., Asset Icon Creator). Even if you don't receive any explicit errors, you may be unwittingly baking-in problems or dependencies on those mods without your realising. A dedicated "Editor-only" playset is a helpful way to swap between ordinary gameplay and asset creation.

### Verifying your import

[Image:  | file: MEAC_Workspace-Example.png] — Caption: For the asset named `BelcherResidence-NeonSign`, the mesh object is below it named `BelcherResidence-NeonSign Mesh`

To check if your multi-emissive light sources have been properly detected, open the mesh object (sometimes referred to as "render prefab") for your asset by clicking the disclosure arrow on the left-hand side your asset's name in the Workspace menu, and clicking the item in the directly below it. This will open the Render Prefab window on the right hand side of the editor, listing the object's Name, Bounds, and other geometry-based information.

If your multi-emissive maps have been successfully detected, under the **Emissive Properties** component, the **Multi Lights** section should have a number listed next to the "Count:" indicator on the right hand side. If your Emissive Properties component instead lists a "Count:" number next to **Single Lights**, this indicates a problem with your Emissive ID map, as your Emissive map has been imported as a single element, ignoring the paired Emissive ID map.

[Image:  | file: MEAC_EmissiveProperties.png] — Caption: A prop whose Emissive map and Emissive ID map pair has been successfully imported, with nine multi-emissive light sources detected

### Verifying your lights

Your lights should have been imported in ascending order based on the greyscale level you assigned in your Emissive ID map(s), starting at Element 0. You can open each element by pressing on the disclosure arrow on the left hand side and reviewing its details. The sier to plot o should align to the greyscale level assigned in your Emissive ID map(s) which should help identify which light sources are which.

Depending on how your imaging software handles PNG exports, you may have one additional element in the final position, keyed to either all black (0) or all white (255). To ensure these lights do not negatively interact with your others, set the intensity and luminosity of these elements to 0.

Keeping a separate log (e.g., in Notepad or Excel) of your prop's functional parts, their **Layer IDs**, and their **Multi Light** **Element IDs** is helpful because this will make it easier to plot out your animation curves later or make any necessary adjustments to your Emissive map(s) if a mistake is spotted.

The colour of your light and its intensity are determined based on the colour assigned in your Emissive map. To preview the light source on your asset, tick the "Preview Effect" button in the top-right corner of each Element. **The simulation must be running to preview your lights.** Ensure you've un-paused the editor, and for ease of visibility it's recommended to adjust the time of day to the evening or night.

Following the import, many of these values will result in light sources which are far too bright. For the purposes of the next few sections, it's recommended to assign an Intensity value of **0.5** and a Luminosity value of **1** to all light sources you intend to work with. These values can be tweaked later, but for the sake of setting up and testing your Animation Curves, it is easier if everything is set to a consistent level.

For the purposes of this guide, it is assumed that you are making a decorative or architectural lighting element. Both **DecorativeLight** and **NeonLight** purposes have been verified to work with this approach. Other Purposes have not been tested, and using them may override your custom animation curves or lead to unintended effects at best, or crashes at worst. Ensure you have assigned a suitable Purpose to all of your Elements.

At this stage, leave all other values in each element at their defaults.

### Checklist

If you can complete the following checklist, you're ready to begin setting up your animation curves.

1. My prop successfully imported and no crashes were observed during the process
2. The game has detected my multi-emissive maps and displayed the correct count in the Multi Lights section of the mesh object
3. I've compared my prop's functional parts with the greyscale IDs I assigned in the greyscale Emissive ID map(s) and they match
4. I've compared my prop's functional parts with the intended colours I assigned in the RGB-A Emissive map(s) and they match
5. The Intensity and Luminosity values have been adjusted to 0.5 and 1 respectively, and I have assigned a suitable Purpose to each Element
6. The lights work and are visible when I tick "Preview Effect" for each Element (and I have un-paused the game before testing this)
7. (Optional) I've noted the Element IDs the game has assigned to each of my lights for ease of reference during the animation process

At this stage, it is once again recommended to save the asset and restart the game before beginning to work with animation curves. Save your asset by clicking the (⋯) button next to your asset name and selecting the save option. Then, quit and relaunch the game.

## Principles regarding animation curves and light effects

[Image:  | file: Waveforms.svg.webp.png] — Caption: A visual representation of how four different waveforms can be represented by Bézier curves. Each waveform shape will have a different effect on the animation of each light

Cities: Skylines II uses a standard Bézier curve with keyframe approach for animations. This allows you to set a series of "steps" along a path, adjust the timing of when those steps occur, the value (or intensity) at each step, and how smoothly the game interpolates the motion between those steps. By adjusting the shape and intensity of the curve, you can achieve a variety of light effects - such as pulsing, flashing, ramping, flickering, and more.

### Common waveform shapes

- A **sine wave** will result in a light that pulses back and forth between "on" (value: 1) and "off" (value: 0), with an easing effect as it approaches each maximum or minimum value. You might recognise this effect from red aircraft warning lights attached to the top of tall buildings and cranes
- A **square wave** will result in a light that flashes immediately between "on" and "off", with the length of time the curve stays at either 1 or 0 representing the time for each phase. You might recognise this effect from a [Belisha beacon](https://en.wikipedia.org/wiki/Belisha_beacon) used to mark pedestrian crossings in the UK, or the [flashing upraised hand](https://en.wikipedia.org/wiki/Traffic_light#Pedestrian_signals) used to indicate the end of a pedestrian crossing phase in the USA
- A **triangle wave** will result in a light that pulses back and forth at between "on" and "off" at a consistent pace. This is similar to a sine wave, but does not feature the easing-in and -out at the peaks.
- A **sawtooth wave** will result in a light that ramps from "off" to "on" at a consistent pace and the immediately reverts to "off" before commencing the pattern again. You may recognise this from emergency evacuation signals in building fire alert systems.

Animation curves are not limited to these curves, but a knowledge of these basic waveform shapes can help you develop your approach to your own animations and achieve the effects you're looking for. They can also be used in sequence within a single light, or in an overlapping manner between different lights to provide complex patterns of illumination.

## Adding animation curves to your asset

To add animation curves, first click the mesh object in the Workspace window to open the Render Prefab window. Then, scroll down to the Animation Curves Attribute and click the disclosure arrow to open this section. Click "Add Element" to create your first animation curve. Your curve will initially appear in a collapsed state with Duration and Curve as the two selectable items.

- The **duration** is an editable value that dictates the length of time the animation curve will run for before looping.
- The **curve** is a graph-style workspace where you can directly adjust your animation curve and its keyframes, enabling fine control over the intended shape

#### Duration

The duration value is a single figure that is interpreted in two different, but related, ways depending on whether your animation is playing in the editor or in the regular game.

In the editor, at 1x speed, the value is roughly equivalent to real-world seconds. This means that an animation curve with a duration of 60 will take around 60 seconds, or one minute of real-world time, to complete.

When the asset is saved and then taken into the game, the animation is normalised against the in-game simulation time. This is when the game converts the duration value into the equivalent number of simulation frames. This means the animation curve plays in sync with your city's simulation speed rather than real-world time, creating a self-contained, optimised animation loop.

Simulation frames are aligned to the in-game simulation speed rather than real-world time. As cities grow larger and more agents and systems need to be simulated, the overall simulation speed can slow down. Because the animation is tied to the simulation, this also causes the animation to play more slowly.

You should always test your asset in-game at 1x, 2x, and 3x simulation speeds to ensure you do not observe any unintended effects or degradation of the animation.

#### Curve

The graph-style workspace charts data across two axes:

- **X-axis** (left-to-right): this axis is used for **time** - the more space between keyframes on this axis, the longer it will take for transitions between them to complete
- **Y-axis** (top-to-bottom): this axis is used for **intensity** - a value of 0 means your light will be completely off, a value of 1 means your light will be at its brightest

The graph-style workspace to edit curves can scale to an almost infinite size, however the game only recognises curves that fall within **0 and 1** on the **X (left-to-right) axis** (representing time). Any data that falls outside of X1 will be completely ignored. Additionally, any values above or below **0 and 1** on the **Y (top-to-bottom) axis** are treated as if they are at their respective maximum or minimum value. This means that should design your curve, and all of its keyframes, to fall within the area between 0,0 and 1,1 on this graph - effectively ignoring the additional space that the curve editor provides.

By default, your curve will be populated with two keyframes: one at X0,Y1 and another at X1,Y1. You can click on any keyframe to adjust its parameters. You can double-click anywhere on the curve to add another keyframe. Selected keyframes can be clicked and dragged to move them within the workspace. When selected, keyframes will also display their inbound and outbound Bézier "handles", allowing you to adjust their weight (distance from the main point) and tangent (angle). All keyframe parameters: time, value, weights, and tangents can be edited directly using the fields below workspace.

#### Horizontal-Vertical Snapping

By manipulating the In- and/or Out-Tangent values to "Infinity", or "-Infinity", you can enact a firm cut-off or cut-on effect without having to add additional keyframes between each. This manipulation must be done using the Bézier handles and cannot be entered into the tangent field as text.

## Creating simple animations using Duration and Curve

By manipulating the values for Duration and Curve, you can easily create a range of simple animations. This section will provide attributes for some basic use cases to illustrate how these two systems work together to execute animations.

Remembering that curves are keyframed according to fractions of the X1 value, rather than real-world seconds, plotting the timing for your animation in a tool like Excel might help you better define when and where your keyframes should land on the workspace.

It's strongly recommended to save your asset after editing keyframes so the effort is not lost, however you should not need to relaunch the editor between changes.

### Flashing lights

***Download the sample asset from PDX Mods:** [Animated Belisha Beacon Pack](https://mods.paradoxplaza.com/mods/150153/Any) ("Classic" Variant)*

[Image:  | file: Belisha_Flash_Animation_Curves.png] — Caption: Animation curve details for a simple on-off flashing effect — Image description (added during capture): EMISSIVE PROPERTIES > Animation Curves (Count 1), Element 0: Duration 1.500; curve is a square wave: value 0 from time 0 to 0.5, then a step up to 1 from 0.5 to 1.0. Selected Keyframe 1: Time 0.500, Value 1.000, In Tangent Infinity, In Weight 1.000, Out Tangent 0.000, Out Weight 1.000. — Image description (added during capture): EMISSIVE PROPERTIES > Animation Curves (Count 1), Element 0: Duration 1.500; curve is a square wave: value 0 from time 0 to 0.5, then a step up to 1 from 0.5 to 1.0. Selected Keyframe 1: Time 0.500, Value 1.000, In Tangent Infinity, In Weight 1.000, Out Tangent 0.000, Out Weight 1.000.

This example documents the attributes required to create a simple flashing light, as used in a Belisha beacon which indicates a pedestrian crossing in the UK. The lights in a Belisha beacon flash on and off at equal timings, roughly once every second. To create this in the editor, we would keyframe an equal duration of Y0 and Y1 time.

This animation requires three keyframes, to add the additional keyframe, open the curve editor, and double-click between the default keyframes twice. You can then adjust the keyframes within the graph space by clicking and dragging, or entering the following data directly into the attributes for each keyframe. Note the previous point regarding Horizontal-Vertical Snapping and how to input "Infinity" as a value by manipulating the handles.

**Duration: 1.5**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 |
| --- | --- | --- | --- |
| Time | 0 | 0.5 | 1 |
| Value | 0 | 1 | 1 |
| In-Tangent | N/A | Infinity | 0 |
| In-Weight | N/A | 1 | 1 |
| Out-Tangent | 0 | 0 | N/A |
| Out-Weight | 1 | 1 | N/A |

The configuration of these keyframes results in a square waveform that is at 0 for 50% of the duration and 1 for 50% of the duration. Once this curve is normalised and looped in-game, it results in a pattern where the light alternates between on and off states for an equal amount of time. Remember that the animation will loop more slowly in-game, so even though this loop would operate on a one second cycle in the real world, we will need to inflate the Duration value to apply more realistically within the in-game simulation.

Remember to save your asset once you have finished keying your animation.

### Pulsing lights

***Download the sample asset from PDX Mods:** [Aviation Obstruction Light](https://mods.paradoxplaza.com/mods/150287/Any)*

[Image:  | file: Pulsing_Light_Timings.png] — Caption: Animation curve details for a pulsing aviation warning light — Image description (added during capture): Animation Curves (Count 1), Element 0: Duration 10.000; curve is a smooth bell-shaped pulse: near 0 at time 0, rising to a peak of 1 around time ~0.5, back near 0 at time 1. Multi Lights Count 2; Signal Group Animations Count 0. — Image description (added during capture): Animation Curves (Count 1), Element 0: Duration 10.000; curve is a smooth bell-shaped pulse: near 0 at time 0, rising to a peak of 1 around time ~0.5, back near 0 at time 1. Multi Lights Count 2; Signal Group Animations Count 0.

This example documents the attributes to create a simple pulsing effect, as used in an aircraft warning light atop skyscrapers and tower cranes. An aircraft warning light flashes on and off at equal timings, but does so in a continuously pulsating manner with a slight acceleration and deceleration either side of the peak. Despite dimming significantly, the light never switches off completely so all values will be above Y0. We can create this in the editor using only a single additional keyframe beyond the defaults, so open the curve editor, and double-click between the existing keyframes and configure the attributes as follows.

**Duration: 10**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 |
| --- | --- | --- | --- |
| Time | 0 | 0.5 | 1 |
| Value | 0.1 | 1 | 0.1 |
| In-Tangent | N/A | 0 | 1 |
| In-Weight | N/A | 0.25 | 0 |
| Out-Tangent | 0 | 0 | N/A |
| Out-Weight | 1 | 0.25 | N/A |

This configuration delivers a sine waveform that smoothly grows and shrinks from 0.1 to 1 and back to 0.1 again, with a visible period of easing in and out of the peaks and troughs. This will create a visible "pulsing" effect where the change in intensity slows down, causing the fully-on and low states to linger slightly longer than the transition states.

Remember to save your asset once you have finished keying your animation.

## Creating moderately complex animations

### Working with multiple Animation Elements

To add another Animation Element, simply click "Add Element" below your existing animation curve. This new element will be a duplicate of the lowest element in your list. At this stage, as you only have a single element, the lowest is the same as your first.

You can use this duplication effect to your advantage when making more complex groups of animations, duplicating curves you intend to reuse or repurpose rather than manually recreating them. Use the up and down arrows to adjust the order of curves within this list, placing any element you intend to duplicate in the lowest position. Be aware that this functionally changes the order of your curves, and the Animation Element ID of the moved item will change. If you have already assigned Animation Indexes to your lights (see "Applying and testing your animation" below), ensure you move them back to their original positions after you have duplicated them.

### Lights with an alternating falloff effect

***Download the sample asset from PDX Mods:** [Runway Guard Light ("Wig-Wag")](https://mods.paradoxplaza.com/mods/150288/Any)*

[Image:  | file: Wigwag_animation_curves.png] — Caption: Animation curves for a "wig wag" effect, note the reverse sawtooth shape

This example will create an effect where light flashes on and then fades off, similar to a runway guard light or "wig-wag" used on airport taxiways to at the entrance of a runway. These are a pair of lights flashing in an alternating pattern, but due to the properties of the bulbs used, the intensity tends to fade over a few seconds rather than switching off immediately. Considering the waveform shapes detailed earlier, this is an example of a reverse-sawtooth shape.

This animation requires the use of two animation curves, identical in shape but offset from one another, which enables the alternating effect across multiple light sources.

**Animation 0**

**Duration: 5**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 |
| --- | --- | --- | --- |
| Time | 0 | 0.5 | 1 |
| Value | 1 | 0 | 0 |
| In-Tangent | N/A | 0 | 0 |
| In-Weight | N/A | 0 | 0 |
| Out-Tangent | 0 | 0 | N/A |
| Out-Weight | 0 | 0 | N/A |

**Animation 1**

**Duration: 5**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 |
| --- | --- | --- | --- |
| Time | 0 | 0.5 | 1 |
| Value | 0 | 1 | 0 |
| In-Tangent | N/A | Infinity | 0 |
| In-Weight | N/A | 1 | 0 |
| Out-Tangent | 0 | 0 | N/A |
| Out-Weight | 0 | 0 | N/A |

If you click out of the curve editor for either of these specific animations, both curves should be visible on screen you will see how each curve relates to one another. As long as the duration of each animation is consistent, offsetting the keyframes in the second animation by 50% of the X value means they will maintain synchronisation.

### Mixing animation types within a single asset

***Download the sample asset from PDX Mods:** [Animated Belisha Beacon Pack](https://mods.paradoxplaza.com/mods/150153/Any) ("Modern" Variant)*

[Image:  | file: Mixed_Animation_Curves.png] — Caption: Animation curves where one light remains on while the other flashes

For some use cases, you may wish to have some lights of the asset animated while others appear static. This is possible, but you still need to provide animation data to the "static" light, as if one light is animated they should all be animated.

In this example, we will revisit the Belisha beacon but create a more modern example which uses a combination of an always-on globe paired with a flashing LED array. In this case, it is as simple as re-using the same keyframes from the prior example and adding a second "always-on" animation for the globe by leaving the default keyframes intact at X0,Y1 and X1,Y1.

**Animation 0 (always-on)**

**Duration: 1.5**

|  | Keyframe 0 | Keyframe 1 |
| --- | --- | --- |
| Time | 0 | 1 |
| Value | 1 | 1 |
| In-Tangent | N/A | 0 |
| In-Weight | N/A | 0 |
| Out-Tangent | 0 | N/A |
| Out-Weight | 0 | N/A |

**Animation 1 (flashing)**

**Duration: 1.5**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 |
| --- | --- | --- | --- |
| Time | 0 | 0.5 | 1 |
| Value | 0 | 1 | 1 |
| In-Tangent | N/A | Infinity | 0 |
| In-Weight | N/A | 1 | 1 |
| Out-Tangent | 0 | 0 | N/A |
| Out-Weight | 1 | 1 | N/A |

## Creating advanced animations

### Neon sign effect

***Download the sample asset from PDX Mods:** [Neon "BURGERS" Sign](https://mods.paradoxplaza.com/mods/150289/Any)*

[Image:  | file: Neon_Sign_Flashing_Animation_Curves.png] — Caption: Animation curves for an eight-element neon sign where the elements light up in sequence, and then all flash in unison

The combination of multiple animations and light sources can be used to create an animated, letter-by-letter, neon sign effect. These curves can also be synced to then provide an all-on-all-off flash at the end of the cycle. For this effect, each element in your neon sign that you intend to animate separately will need its own Emissive ID and their own corresponding Animation.

In this example, a stylised hamburger sign features the word "BURGERS" sandwiched between two buns. Each letter has been given its own Emissive ID, and the buns share an Emissive ID.

**Animation 0 ("B")**

**Duration: 30**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 |
| --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.76 | 0.8 | 0.92 | 1 |
| Value | 1 | 1 | 0 | 1 | 0 |
| In-Tangent | N/A | -Infinity | -Infinity | -Infinity | -Infinity |
| In-Weight | N/A | 1 | 1 | 1 | 1 |
| Out-Tangent | 0 | -Infinity | -Infinity | -Infinity | N/A |
| Out-Weight | 0.5 | 1 | 1 | 1 | N/A |

**Animation 1 ("U")**

**Duration: 30**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 | Keyframe 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.08 | 0.76 | 0.8 | 0.92 | 1 |
| Value | 0 | 0 | 1 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | -Infinity | -Infinity | -Infinity | -Infinity |
| In-Weight | N/A | 1 | 1 | 1 | 1 | 1 |
| Out-Tangent | 0 | -Infinity | -Infinity | -Infinity | -Infinity | N/A |
| Out-Weight | 0.5 | 1 | 1 | 1 | 1 | N/A |

**Animation 2 ("R")**

**Duration: 30**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 | Keyframe 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.16 | 0.76 | 0.8 | 0.92 | 1 |
| Value | 0 | 0 | 1 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | -Infinity | -Infinity | -Infinity | -Infinity |
| In-Weight | N/A | 1 | 1 | 1 | 1 | 1 |
| Out-Tangent | 0 | -Infinity | -Infinity | -Infinity | -Infinity | N/A |
| Out-Weight | 0.5 | 1 | 1 | 1 | 1 | N/A |

**Animation 3 ("G")**

**Duration: 30**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 | Keyframe 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.24 | 0.76 | 0.8 | 0.92 | 1 |
| Value | 0 | 0 | 1 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | -Infinity | -Infinity | -Infinity | -Infinity |
| In-Weight | N/A | 1 | 1 | 1 | 1 | 1 |
| Out-Tangent | 0 | -Infinity | -Infinity | -Infinity | -Infinity | N/A |
| Out-Weight | 0.5 | 1 | 1 | 1 | 1 | N/A |

**Animation 4 ("E")**

**Duration: 30**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 | Keyframe 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.32 | 0.76 | 0.8 | 0.92 | 1 |
| Value | 0 | 0 | 1 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | -Infinity | -Infinity | -Infinity | -Infinity |
| In-Weight | N/A | 1 | 1 | 1 | 1 | 1 |
| Out-Tangent | 0 | -Infinity | -Infinity | -Infinity | -Infinity | N/A |
| Out-Weight | 0.5 | 1 | 1 | 1 | 1 | N/A |

**Animation 5 ("R")**

**Duration: 30**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 | Keyframe 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.4 | 0.76 | 0.8 | 0.92 | 1 |
| Value | 0 | 0 | 1 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | -Infinity | -Infinity | -Infinity | -Infinity |
| In-Weight | N/A | 1 | 1 | 1 | 1 | 1 |
| Out-Tangent | 0 | -Infinity | -Infinity | -Infinity | -Infinity | N/A |
| Out-Weight | 0.5 | 1 | 1 | 1 | 1 | N/A |

**Animation 6 ("S")**

**Duration: 30**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 | Keyframe 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.48 | 0.76 | 0.8 | 0.92 | 1 |
| Value | 0 | 0 | 1 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | -Infinity | -Infinity | -Infinity | -Infinity |
| In-Weight | N/A | 1 | 1 | 1 | 1 | 1 |
| Out-Tangent | 0 | -Infinity | -Infinity | -Infinity | -Infinity | N/A |
| Out-Weight | 0.5 | 1 | 1 | 1 | 1 | N/A |

**Animation 7 ("Buns")**

**Duration: 30**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 | Keyframe 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.56 | 0.76 | 0.8 | 0.92 | 1 |
| Value | 0 | 0 | 1 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | -Infinity | -Infinity | -Infinity | -Infinity |
| In-Weight | N/A | 1 | 1 | 1 | 1 | 1 |
| Out-Tangent | 0 | -Infinity | -Infinity | -Infinity | -Infinity | N/A |
| Out-Weight | 0.5 | 1 | 1 | 1 | 1 | N/A |

When keying similar animations, remember that all elements must be aligned to each other and set to complete across the same Duration. In this example, except for the final flash, the light for the letter B is effectively on the entire time, so you must key it to a value of 1 for almost the entire span of X0 to X1. The effect is achieve by each subsequent letter activating, and then remaining on, until they all switch off in unison. This results in a stepping effect across the timelines for each additional element.

### Artistic rainbow effect

***Download the sample asset from PDX Mods:** [The Restless Course](https://mods.paradoxplaza.com/mods/149791/Any)*

[Image:  | file: LED_Clock_Timings.png] — Caption: Overview of animation timings for a multi-emissive animated clock — Image description (added during capture): Animation Curves Count 8: Elements 0-3 have Duration 60.000 and Elements 4-7 have Duration 120.000; each element's curve is a smooth bump offset in time (the bumps shift progressively across the 0-1 range from element to element). — Image description (added during capture): Animation Curves Count 8: Elements 0-3 have Duration 60.000 and Elements 4-7 have Duration 120.000; each element's curve is a smooth bump offset in time (the bumps shift progressively across the 0-1 range from element to element).

For the final effect, we will use multiple animations, with varied durations, across multiple lights. This example shows the power of the system to create complex, varied, artistic effects with the tools provided.

*The Restless Course* is a light-based artwork in London which uses louvres and programmable LED strips to simulate the effect of clock hands rotating around a backlit clockface, in addition to a glowing effect around its rim. The these elements smoothly transition between a range of colours, providing an ever-changing appearance while maintaining the function of a clockface. The lights around the rim transition less frequently than the lights on the clockface and hands, providing an additional sense of motion.

To recreate this, each of the four elements (rim, clockface, hours hand, minutes hand) has been mapped on four separate Emissive maps with **unique** Emissive IDs across all four maps. The colour for each element varies across each of these maps, and the animation curves will be used to gradually transition between each of them. Additionally, by overlapping these curves, the game will create more colours than are encoded into the Emissive maps, thanks to additive colour mixing. To simulate the slower transition of the rim element, that set of animations will be given a duration that is twice as long as what is used for the clockface and hands.

**Animation 0 (hands and clockface)**

**Duration: 60**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 |
| --- | --- | --- | --- |
| Time | 0 | 0.5 | 1 |
| Value | 1 | 0 | 0 |
| In-Tangent | N/A | 0 | 0 |
| In-Weight | N/A | 0.5 | 0.5 |
| Out-Tangent | 0 | 0 | N/A |
| Out-Weight | 0.5 | 0.5 | N/A |

**Animation 1 (hands and clockface)**

**Duration: 60**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 |
| --- | --- | --- | --- | --- |
| Time | 0 | 0.25 | 0.5 | 1 |
| Value | 0 | 1 | 0 | 0 |
| In-Tangent | N/A | 0 | 0 | 0 |
| In-Weight | N/A | 0.5 | 0.5 | 0.5 |
| Out-Tangent | 0 | 0 | 0 | N/A |
| Out-Weight | 0.5 | 0.5 | 0 | N/A |

**Animation 2 (hands and clockface)**

**Duration: 60**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 |
| --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.25 | 0.5 | 0.75 | 1 |
| Value | 0 | 0 | 1 | 0 | 0 |
| In-Tangent | N/A | 0 | 0 | 0 | 0 |
| In-Weight | N/A | 0 | 0.5 | 0.5 | 0.5 |
| Out-Tangent | 0 | 0 | 0 | 0 | N/A |
| Out-Weight | 0.5 | 0.5 | 0.5 | 0.5 | N/A |

**Animation 3 (hands and clockface)**

**Duration: 60**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 |
| --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.25 | 0.5 | 0.75 | 1 |
| Value | 0 | 0 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | 0 | 0 | 0 |
| In-Weight | N/A | 0 | 0.5 | 0.5 | 0.5 |
| Out-Tangent | 0 | 0 | 0 | 0 | N/A |
| Out-Weight | 0.5 | 0.5 | 0.5 | 0.5 | N/A |

**Animation 4 (rim)**

**Duration: 120**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 |
| --- | --- | --- | --- |
| Time | 0 | 0.5 | 1 |
| Value | 1 | 0 | 0 |
| In-Tangent | N/A | 0 | 0 |
| In-Weight | N/A | 0.5 | 0.5 |
| Out-Tangent | 0 | 0 | N/A |
| Out-Weight | 0.5 | 0.5 | N/A |

**Animation 5 (rim)**

**Duration: 120**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 |
| --- | --- | --- | --- | --- |
| Time | 0 | 0.25 | 0.5 | 1 |
| Value | 0 | 1 | 0 | 0 |
| In-Tangent | N/A | 0 | 0 | 0 |
| In-Weight | N/A | 0.5 | 0.5 | 0.5 |
| Out-Tangent | 0 | 0 | 0 | N/A |
| Out-Weight | 0.5 | 0.5 | 0 | N/A |

**Animation 6 (rim)**

**Duration: 120**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 |
| --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.25 | 0.5 | 0.75 | 1 |
| Value | 0 | 0 | 1 | 0 | 0 |
| In-Tangent | N/A | 0 | 0 | 0 | 0 |
| In-Weight | N/A | 0 | 0.5 | 0.5 | 0.5 |
| Out-Tangent | 0 | 0 | 0 | 0 | N/A |
| Out-Weight | 0.5 | 0.5 | 0.5 | 0.5 | N/A |

**Animation 7 (rim)**

**Duration: 120**

|  | Keyframe 0 | Keyframe 1 | Keyframe 2 | Keyframe 3 | Keyframe 4 |
| --- | --- | --- | --- | --- | --- |
| Time | 0 | 0.25 | 0.5 | 0.75 | 1 |
| Value | 0 | 0 | 0 | 1 | 0 |
| In-Tangent | N/A | 0 | 0 | 0 | 0 |
| In-Weight | N/A | 0 | 0.5 | 0.5 | 0.5 |
| Out-Tangent | 0 | 0 | 0 | 0 | N/A |
| Out-Weight | 0.5 | 0.5 | 0.5 | 0.5 | N/A |

**Animation**

This asset additionally features elements which include the `TimeRotation` procedural animation to key it to the in-game time. This article will not cover instructions for this animation system except to note that emissive animations are fully compatible with procedural polygonal animations within the game. The procedural animation system does not differentiate between polygons with emissive textures and those without, regardless of whether those emissive textures have additional animations.

## Applying and testing your animation

Once you have keyed your animation, you can click out of the curve editor and it will collapse down to a simplified view showing the duration and a small graph of the curve itself.

Each item in the list will be denoted by an **Animation** **Element ID,** e.g., Element 0, Element 1, and so on. These Element IDs will be used in conjunction with the Multi Light Element IDs generated by your Emissive ID map to apply your animation curve to each light in your asset.

Each Multi Light Element can only have a **single** Animation Element, however an Animation Element can be applied to **many** Multi Light Elements. You can exploit this freedom to create complex animations, as was used in the example of *the Restless Course* provided above.

### Assigning animations

Open the mesh object for your asset, and navigate to the Multi Lights section of the Emissive Properties component. Open the properties for the light you want to apply an animation to. Ideally, your earlier values like Intensity, Luminosity, etc have been retained at their previous values. To assign an animation to a light, add the **Animation Element ID** to the field labelled **Animation Index**. Ensure "Preview Effect" is ticked, and as long as your editor is not paused, your lights should now being animating according to the curve and duration you set in the animation editor.

In some circumstances, the animation may not play. To check if this is a temporary glitch or something more serious, simply save your asset, bulldoze it from the editor space, and re-plop it from the Asset Brower. Your animation should then play according to your configuration. Animations can occasionally stutter or flicker on their first loop or at higher speeds (especially if a low duration is assigned). Usually allowing the animation to loop a few times, or reducing the editor's speed is enough for this effect to subside.

If lights are operating in an incorrect sequence, it may be that you've accidentally transposed or incorrectly entered the value added to a light's Animation Index field. Alternatively, the Duration values for your animations may not be consistent. Check these again, ensuring that "Preview Effect" is ticked for each light, and try again.

Once you have sure you've assigned the correct Animation Element IDs to the appropriate Animation Index for each of your lights, and you are happy with the sequence in which each light activates, save your asset by clicking the (⋯) button next to your asset name and selecting the save option.

### Testing animations

As mentioned earlier in this article, although the Duration value resolves to real-world seconds in the Editor, animations will run more slowly in the game. If you have not yet assigned a UI Object to your asset, add the [Developer Mode launch option](https://cs2.paradoxwikis.com/Developer_mode) and load the game. Open or create a vanilla save and press the `🏠 Home` key to open the asset browser. Your will be available under the Custom Assets section, and can be placed in the world space. Ensure you've unpaused the game and then observe the pace of the animation at 1x, 2x, and 3x speeds.

If the animation is running too fast or slow, you will need to adjust the Duration value for **all** animations accordingly. There is no fixed amount here, you will need to go by feel and your own sense of perspective. If it is too fast, try doubling the value (so the loop takes *more time* to complete). If the result is too slow, try reducing the new value by 25% (so the loop takes *less time* to complete), and so on.

Remember, if you have added complex animations that have different relative durations, you will need to adjust these accordingly. For the Artistic rainbow effect detailed above, if 60 / 120 was deemed too slow, and you wanted to double the speed, the new durations should be **30** ***and* 60.** If left at 30 and 120, the first set of animations would speed up while the second set remained at the too-slow pace.

## Re-importing animated assets

At times, you may need to re-import your source files to correct errors or oversights (e.g., changing Emissive maps, ID pairs, correcting mesh geometry, or changing object origins).

Animation curves are retained during re-imports, however the values for intensity, luminosity, and occasionally animation index, assigned to your multiple emissive light sources will be reset.

This is why it’s recommended to keep a separate log of element IDs, values, and their functions so you can quickly adjust these back to their intended values following a re-import.

## Finalising your animated asset

Once you're satisfied with how your animation is displaying in-game, return to the editor and finalise it according to the [pipeline for Prop creation](https://cs2.paradoxwikis.com/Asset_Pipeline:_Props). There is nothing additional you need to do during packaging or sharing an asset to share the animation or light effects.
