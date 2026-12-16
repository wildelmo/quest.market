# Pike Place Market in WebXR

[Open the walk in Meta Quest Browser or on a screen](https://wildelmo.github.io/quest.market/) · [Download the packed Blender scene (81 MiB)](https://raw.githubusercontent.com/wildelmo/quest.market/main/Pike%20Place.blend)

![Main Arcade, Seattle. Blender Cycles render.](docs/assets/cover02.webp)

This independent Blender study connects a section of Seattle's Main Arcade to Pike Street, the split-level approach past Market Theater, and the bend into Post Alley. The market is reconstructed by eye from reference photographs. The vendor mix, times, prices, grades, stair count and waterfront are approximate. The umbrella tables reflect the pedestrian configuration of Pike Street.

## Walk through the market

Pick a starting point on the launch screen. In **Meta Quest Browser**, open the linked page directly over HTTPS, choose **Enter VR** and allow immersive access. Stay within your physical play boundary. If you only see setup instructions, check the browser's immersive permissions, that you opened the site directly outside an embedded viewer, and that the headset's controllers are active.

| Input | Action |
|---|---|
| Left thumbstick | Move relative to your gaze |
| Right thumbstick | Snap turn 30 degrees |
| Trigger | Hold to aim, release on a marked destination to teleport |
| A / X | Next or previous starting place |
| B | Exit VR |
| Screen | Start walking, drag to look and use WASD to move. Left and right arrows turn. Press 1–5 to switch places, Esc to return. |
| Touch screen | Drag to look, use the lower-left circle to move |

You can descend beside the raised walkway to reach the theater, turn left under the covered bridge by the espresso counter, then continue to the Gum Wall. Two overlapping navigation surfaces support both levels at the bridge. Movement uses the fixed scenery for collision. The crowd is animated scenery and can pass through you.

## Run locally

Serve the **docs** directory over HTTP on localhost. No runtime build, remote assets, account or API keys are needed.

```sh
python -m http.server 3000 --directory docs
```

For immersive use, open the HTTPS site from the headset. A plain LAN HTTP address is usually ineligible for WebXR.

## Rendering

The full-quality Cycles artwork on the start screen illustrates the Blender master. The walk uses a separate real-time WebGL 2 renderer. The runtime includes reduced geometry, ray-baked light and occlusion, compressed mesh cells, distance-dependent detail, textured skinned characters, a sign atlas, and the original market layout in meters. It uses native WebXR local-floor tracking and stereo views. Quest performance depends on the device and scene, and needs a hardware test. Characters repeat and some distant surfaces, joints or small details may show animation and approximation artifacts.

[Asset credits](docs/credits.html) · [Three.js license](docs/vendor/THREE-LICENSE.txt) · [DM Sans license](docs/vendor/dm-sans-LICENSE.txt) · [Fraunces license](docs/vendor/fraunces-LICENSE.txt)

## Blender project

[Build the Blender scene and WebXR assets](BUILD.md) · [Study the reference photographs and credits](REFERENCES.md)

The full scene includes 15 principal stalls, 104 animated people and two 40-second camera walks. The Blender generator and source assets live in `src/` and `assets/`. GitHub Pages publishes only `docs/`. After changing the model, regenerate the runtime assets before pushing to main.
