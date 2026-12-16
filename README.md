# Pike Place Market in WebXR

[Open the published walk](https://wildelmo.github.io/quest.market/) · [Packed Blender scene](Pike%20Place.blend)

![Main Arcade, Seattle. Blender Cycles render.](docs/assets/cover02.webp)

This independent Blender study connects Seattle’s Main Arcade to Economy Market, First Avenue, Pike Street, the split-level approach past Market Theater, and the bend into Post Alley. The market is reconstructed by eye from reference photographs. The vendor mix, times, prices, grades, stair count and waterfront are approximate. The umbrella tables reflect the pedestrian configuration of Pike Street.

## See the clock

Start on [Pike Street](https://wildelmo.github.io/quest.market/?start=pike) and look above the covered walk. The three rows of red letters, clock and Farmers Market lettering stay intact at all four detail levels. The canopy can hide the lower row as you walk beneath it. Blender camera 17 gives a straight-on view above the canopy. [Compare the old and new signs from three viewpoints.](assets/clock-comparison.webp)

## Walk the main level

[View the main-level route](docs/route.svg)

Start [under the clock](https://wildelmo.github.io/quest.market/?start=clock). The fish display is to your right. Stay level past the stairs and follow the bridge windows toward the spice counter. Turn left there to walk through [Economy Market](https://wildelmo.github.io/quest.market/?start=economy). The stalls along the windows overlook Lower Pike. Continue past the arched openings to the newsstand at [First Avenue](https://wildelmo.github.io/quest.market/?start=first).

The same route runs in reverse. Enter beside the newsstand, keep the windows to your right and turn right at the end to return to the fish counter. In Blender, camera 16 follows this route from the clock to First Avenue. Cameras 12–15 show the four main viewpoints. The side passage through the arches is a short recess. The rest of the Economy Atrium and the full lower shopping levels are outside this model.

## Walk below the bridge

Choose [Lower Pike](https://wildelmo.github.io/quest.market/?start=lower) to follow the ramp down past Il Bistro. At the theater doors, turn left to reach the Gum Wall or look back uphill toward the angled coffee window and stairs. Camera 11 faces uphill. The [reference guide](REFERENCES.md) links to the market map, panoramic photographs and interior views.

## Walk through the market

The default walk leaves the stalls stocked and the aisles empty. It skips the people, their animation tracks, and the clothing textures. To bring back vendors and shoppers, [open the populated market](https://wildelmo.github.io/quest.market/?crowd=1).

Pick a starting point on the launch screen. In **Meta Quest Browser**, open the linked page directly over HTTPS, choose **Enter VR** and allow immersive access. Stay within your physical play boundary. If you only see setup instructions, check the browser's immersive permissions, that you opened the site directly outside an embedded viewer, and that the headset's controllers are active.

| Input | Action |
|---|---|
| Left thumbstick | Move relative to your gaze |
| Right thumbstick | Snap turn 30 degrees |
| Trigger | Hold to aim, release on a marked destination to teleport |
| A / X | Next or previous starting place |
| B | Exit VR |
| Screen | Start walking, drag to look and use WASD to move. Left and right arrows turn. Press 1–8 to switch places, Esc to return. |
| Touch screen | Drag to look, use the lower-left circle to move |

You can descend beside the raised walkway to reach the theater, turn left under the covered bridge by the espresso counter, then continue to the Gum Wall. Two overlapping navigation surfaces support both levels at the bridge. Movement uses the fixed scenery for collision. If enabled, people can walk through you.

## Run locally

Serve the **docs** directory over HTTP on localhost. No runtime build, remote assets, account or API keys are needed.

```sh
python -m http.server 3000 --directory docs
```

For immersive use, open the HTTPS site from the headset. A plain LAN HTTP address is usually ineligible for WebXR.

## Rendering

The starting points use Cycles renders of the market with the people hidden. The walk uses a separate real-time WebGL 2 renderer. The runtime includes reduced geometry, ray-baked light and occlusion, compressed mesh cells, distance-dependent detail, optional animated characters, a sign atlas, and the original market layout in meters. It uses native WebXR local-floor tracking and stereo views. With people off, nearby stall edges gain detail sooner. A 25 cm overlap between detail levels reduces switching when you move your head near a boundary. Distant objects still use simpler geometry. Frame rate depends on the headset and viewpoint.

[Asset credits](docs/credits.html) · [Three.js license](docs/vendor/THREE-LICENSE.txt) · [DM Sans license](docs/vendor/dm-sans-LICENSE.txt) · [Fraunces license](docs/vendor/fraunces-LICENSE.txt)

## Blender project

[Build the Blender scene and WebXR assets](BUILD.md) · [Study the reference photographs and credits](REFERENCES.md)

The full scene includes 15 principal arcade stalls, the Economy Market shopfronts, 104 animated people and three 40-second camera walks. The Blender generator and source assets live in `src/` and `assets/`. GitHub Pages publishes only `docs/`. After changing the model, regenerate the runtime assets before pushing to main.
