# Photographs, layout and asset credits

[Photo-sources.csv](Photo-sources.csv) indexes all 80 acquired photographs by ID, with archive, image dimensions, source page or original file, download URL and SHA-256. It lists 60 images from the Pike Place Market archive and 20 from Wikimedia. Follow the source links to see the photographs. The reference images themselves are excluded from this repository.

The photographs are for visual reference. Rights and reuse terms vary by source. Check the individual credits and license before redistribution. The Blender scene uses modeled architecture, lettering and merchandise. None of the market reference photos serve as textures or backdrops.

## Reading the westward view

The supplied elevated photograph establishes the view down Pike Street. With the bay ahead, the Economy Market façade and LaSalle Hotel are on the left. Lower Pike descends beside the covered walk. The sign and clock stand near the far end of the canopy, across from the upper floors of Corner Market. The lower street goes beneath the glazed bridge and turns toward the south at Ghost Alley Espresso.

| Photo IDs | What to compare | Blender cameras |
| --- | --- | --- |
| 1.01–1.03, 1.07 | Lower Pike grade, shop windows, Il Bistro and bridge | 05, 06, 08 |
| 1.04–1.06 | Theater marquee, curved stair and railing beside the opening | 06, 08 |
| 1.08–1.11 | Espresso window, posters and entrance at the bend | 07, 08 |
| 1.12–1.16 | Exit into daylight, street materials, Gum Wall and alley proportions | 08, 10 |
| 2.01–2.10 | Clock truss, canopy height, roof garden, public seating and hotel | 01, 05, 09 |
| 2.11–2.16 | Clock face, lettering and Farmers Market entrance | 00, 01, 05 |
| 3.01–3.16 | Buildings across Pike Place, street width and storefronts | 01, 05 |
| 4.01–4.16 | Sign, upper streetscape, crowds and Rachel | 00, 01 |
| 5.01–5.16 | Vendor displays, interior lighting, fish, flowers, produce and aisle | 00, 02, 03, 04 |

The images span different years. For example, 1.02 is a historical view from 1972. The supplied photo shows parking beside the covered walk. The model follows the public seating configuration in 2.01 and 2.04–2.07. The angle between the approach and arcade, the 32 m long canopy, the 4.36 m grade change and the 20 stair treads are construction estimates. The rear alley, rooflines and waterfront are simplified for the views along the two walks.

## Other sources for orientation

- [Pike Place Market visitor information](https://www.pikeplacemarket.org/about-pike-place-market/plan-your-visit/) and the [visitor guide and map](https://images.pikeplacemarket.org/wp-content/uploads/2026/03/11155313/MB_PPM_Visitor-Guide_CI_03-12-24-printable-TS.pdf)
- Market directory entries for [Il Bistro](https://www.pikeplacemarket.org/vendor/il-bistro/), [Ghost Alley Espresso](https://www.pikeplacemarket.org/vendor/ghost-alley-espresso/) and [Pike Place Fish Market](https://www.pikeplacemarket.org/vendor/pike-place-fish-market/)
- [Map around Pike Street and Pike Place](https://www.openstreetmap.org/#map=19/47.60865/-122.34060) © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), ODbL. Street alignments and building outlines informed the layout.

## Assets included in the project

[Poly Haven](https://polyhaven.com/license) publishes its environment lighting and scanned materials under CC0. The texture sets include diffuse, normal and roughness maps.

| Asset | Creator |
| --- | --- |
| [Red Brick](https://polyhaven.com/a/red_brick), [Old Planks 02](https://polyhaven.com/a/old_planks_02) | Rob Tuytel |
| [Red Brick Floor](https://polyhaven.com/a/red_brick_floor), [Rusty Corrugated Iron](https://polyhaven.com/a/rusty_corrugated_iron) | Charlotte Baglioni |
| [Concrete Tiles](https://polyhaven.com/a/concrete_tiles) | Dimitrios Savva |
| [Concrete Floor Worn 001](https://polyhaven.com/a/concrete_floor_worn_001), [Weathered Brown Planks](https://polyhaven.com/a/weathered_brown_planks) | Dimitrios Savva and Rico Cilliers |
| [Rusty Painted Metal](https://polyhaven.com/a/rusty_painted_metal) | Amal Kumar |
| [Ouchy Pier](https://polyhaven.com/a/ouchy_pier), a stand-in for marine light and the distant water | Alexander Scholten |

**Characters.** The clothed characters in `assets/Locals.blend` use [MakeHuman data](https://github.com/makehumancommunity/makehuman/tree/master/makehuman/data) and the [MakeHuman system assets](https://static.makehumancommunity.org/assets/assetpacks/makehuman_system_assets.html) released under CC0. Credits include the MakeHuman community, Manuel Bastioni, Data Collection AB, Joel Palmius and Jonas Hauquier. The generator uses the base mesh, body targets, skeleton and weights, eyes, hair, skin, clothing and shoes to create a small Blender character library. Rebuilding this library requires the [CC0 asset pack](https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip). Opening the scene or rebuilding the market from the supplied library works offline.

**Signs.** The large neon letters are built from individual strokes. Other signs use text converted to geometry with [URW Base 35](https://github.com/ArtifexSoftware/urw-base35-fonts) fonts during generation. The Blender file contains no external fonts. The web interface bundles DM Sans and Fraunces with their licenses. Business names and signage are used for location reference. Hours, prices and some stall names are illustrative.
