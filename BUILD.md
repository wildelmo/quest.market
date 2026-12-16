# Building the market

The published walk runs from the static files in `docs/`. Load the project over localhost for desktop development or HTTPS in the headset. The commands below use Linux and run from the repository root.

## Blender

Use Blender 4.3.2 with the URW Base 35 OpenType fonts. The default font directory is `/usr/share/fonts/opentype/urw-base35` from Debian's `fonts-urw-base35`. Set `URW_FONTS` to override it. The CC0 library at `assets/Locals.blend` supplies the character meshes. See [the credits](REFERENCES.md) for asset sources.

The first command below replaces the generated scene. Save manual changes elsewhere first. With `XR_CACHE` unset, Blender creates the full scene, packs its textures and saves the ready-to-open file. The check validates packed assets, all 104 rigs and all three 960-frame tours.

```sh
unset XR_CACHE
blender -b --factory-startup --python-exit-code 1 -P src/market.py
blender -b "Pike Place.blend" --python-exit-code 1 -P src/check.py
NO_PEOPLE=1 VIEWS="02 01 03 06 07 14 12 15" WIDTH=1440 SAMPLES=12 blender -b "Pike Place.blend" --python-exit-code 1 -P src/render.py
```

The render command hides the characters and their attached props for the eight launch images in `views/empty/`. It leaves the packed Blender scene unchanged. Omit `NO_PEOPLE` and `VIEWS` for the populated tour gallery in `views/`. Use `VIEWS="11"` for the additional uphill camera under the bridge.

Open the scene and use **F3 → Walk Navigation** to explore, or **Numpad 0** and **Space** to play the main tour. Camera 08 follows Lower Pike into Post Alley. Select camera 16 in the Outliner, press **Ctrl + Numpad 0** to make it active, return to frame 1 and press **Space** to follow the upper aisle toward First Avenue. Use the Rendered viewport or F12 for Cycles lighting. Free walk in Blender allows movement through objects.

Edit the sections listed at the end of `src/market.py` to update both builds. The XR export generates a lighter scene from the same scripts. Edits made only in the saved Blender file do not carry over to WebXR.

## WebXR

Use Python 3.12 in a virtual environment, Node 22.12 or newer, and ImageMagick 7. Install the dependencies outside Blender. The IWER and Playwright packages only run in tests.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install numpy scipy embreex==4.4.0.post1
npm install --no-save sharp playwright iwer@2.9.2
```

The main arcade uses the world grid with +Y along the stalls. In the street grid defined by `src/street.py`, +u runs toward First Avenue and +v toward Corner Market. The theater bridge passes above the lower road at u near zero. The upper aisle in `src/economy.py` turns along v near −13 m. For WebXR, the clear sections of the shop windows retain their mullions and sills. The renderer omits the thin reflective film present in Cycles.

Generate the walkable surfaces before the visibility and lighting bake. The lighting pass samples the space from the player's eye level. The floor pass traces shadows on both levels near the bridge. The image step uses the rendered camera views above.

```sh
XR_CACHE=/tmp/pike-bake blender -b --factory-startup --python-exit-code 1 -P src/market.py
python tools/ground.py
python tools/bake.py
python tools/floors.py
node tools/images.cjs
magick assets/tex/ouchy_pier_2k.hdr -resize 1536x768 -evaluate multiply 0.78 -colorspace sRGB -quality 89 docs/assets/harbour.webp
```

To refresh just the launch images after rendering, run `node tools/images.cjs --covers`. Character meshes, movements and clothing are optional downloads. The default site skips `crowd.gzbin`, `poses.gzbin` and `wardrobe.webp`. Use `?crowd=1` to load all 104 people.

The exporter writes intermediate geometry, joint tracks and image data to `/tmp/pike-bake`. To choose another directory set `XR_CACHE` for all the commands in this section. Unset it before rebuilding the Blender master.

## Verification

```sh
node tools/routes.mjs
node tools/sign.mjs
python -m http.server 3000 --directory docs
```

Leave the server running. In a second terminal use a local Chromium installation, by default `/usr/bin/chromium`, or set `CHROME` to the executable.

```sh
node tools/smoke.cjs
node tools/quest.cjs
URL='http://127.0.0.1:3000/?crowd=1' node tools/quest.cjs
```

The sign test reads the published mesh. It checks the number of separate enamel letters in each row, the twelve clock numerals and the draw counts at all four detail levels. To render the matching front elevation, set `VIEWS="17"` in the Blender render command.

The route test exercises the upper passage in both directions, the newsstand exit, the atrium recess and the existing lower paths. The menu accepts `?start=clock`, `?start=economy`, `?start=first`, `?start=fish`, `?start=arcade`, `?start=pike`, `?start=lower` and `?start=alley`.

Set `URL` to the deployed HTTPS site including its trailing slash to repeat these tests there. The browser test checks the eight starting points, movement, menu and fallback for browsers without XR. The Quest test injects Meta's IWER Quest 3 simulation into its own browser context. It checks immersive entry, stick movement, turning, all eight locations, teleport, exit, the actor count and which files the browser requests. A physical headset is required to evaluate frame timing, scale, comfort and controller tracking.

### Rendering comparison

These are baseline stereo renderer counts for the earlier walk at commit `7cabc28` from one run of the Quest 3 emulator at each starting point. Character positions change over time. The default walk uses some of the savings to draw stall details earlier. Actual frame rates require testing on the headset.

| Starting view | Draw calls with people | Draw calls by default | Triangles with people | Triangles by default |
| --- | ---: | ---: | ---: | ---: |
| Main Arcade | 118 | 86 | 542,604 | 467,724 |
| Pike Street | 156 | 136 | 395,712 | 337,860 |
| Fish Market | 92 | 74 | 328,112 | 308,520 |
| Lower Pike | 130 | 118 | 349,062 | 319,384 |
| Post Alley | 90 | 80 | 280,544 | 264,758 |


### Main-level revision

Quest 3 simulation of the crowd-free scene, two eyes combined. The figures below are renderer counters from one run in Chromium with IWER. They measure submitted geometry and draw calls. They do not predict headset frame rate.

| Starting view | Draw calls | Triangles |
| --- | ---: | ---: |
| Main Arcade | 84 | 469,020 |
| Pike Street | 158 | 405,624 |
| Fish Market | 72 | 322,064 |
| Lower Pike | 134 | 394,978 |
| Post Alley | 80 | 272,010 |
| Economy Market | 152 | 432,444 |
| Under the clock | 140 | 435,566 |
| First Avenue | 154 | 377,422 |
