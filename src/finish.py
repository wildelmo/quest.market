section("10 | Eyes • walking tour")


def camera(name, p, target, lens):
    d = bpy.data.cameras.new(name)
    d.lens = lens
    d.clip_start = 0.035
    d.clip_end = 350
    o = link(name, d)
    o.location = p
    o.rotation_euler = (V(target) - V(p)).to_track_quat("-Z", "Y").to_euler()
    return o


outside = camera(
    "01   Pike St • public clock", street_pos(18.85, 14.25, 1.62), street_pos(-1.4, 3.8, 5.15), 29
)
inside = camera("02   Main Arcade", (0.04, 7.26, 1.64), (-0.22, 14.87, 1.63), 21)
seafood = camera("03   Fishmongers", (2.71, -2.66, 1.62), (-2.47, -2.33, 1.69), 24.5)
blooms = camera("04   Flowers", (-0.91, 12.7, 1.61), (-2.35, 14.86, 1.4), 26)
high = camera("05   Over Pike Street", street_pos(55, -0.55, 16.87), street_pos(-1, 5.1, 3.41), 39.4)
lower = camera("06   Lower Pike", street_pos(14.66, -5.32, -0.763), street_pos(0, -6.18, 1.124), 22)
bend = camera("07   Post Alley", street_pos(1.09, -6.88, -2.583), street_pos(-4.89, -10.09, -2.612), 19)
tunnel = camera(
    "10   Post Alley • south", street_pos(-3.73, -14.24, -2.702), street_pos(-0.641, -26, -3.267), 22
)
patio = camera("09   Public seating", street_pos(17.76, 5.15, 1.686), street_pos(0, 3.01, 5.28), 24)
uphill = camera(
    "11   Beneath the bridge • uphill",
    street_pos(-2.95, -8.46, -2.79),
    street_pos(-0.77, -3.75, -2.531),
    13,
)
clock_left = camera(
    "12   Under the clock • south", street_pos(-2.65, 0.72, 1.61), street_pos(-0.14, -6.277, 1.735), 17
)
corner = camera(
    "13   Theater bridge • Economy Market",
    street_pos(-0.26, -7.346, 1.62),
    street_pos(1.55, -13.743, 1.674),
    16,
)
economy = camera(
    "14   Economy Market • looking back",
    street_pos(24.513, -13.16, 1.622),
    street_pos(12.735, -13.524, 1.926),
    19,
)
first = camera(
    "15   First Avenue • newsstand",
    street_pos(36.231, -8.516, 1.65),
    street_pos(30.116, -9.997, 2.073),
    14,
)
camera(
    "17   Public Market Center • elevation",
    street_pos(26, 0.04, 10.6),
    street_pos(-1.3, 0.3, 8.52),
    79,
)
# Turning left beside the fish market and then left again toward the newsstand.
east = camera("16   Under the clock to First Avenue  |  40 seconds", (0, 0, 0), (0, 1, 0), 18)
for t, u, v, yaw, pitch in [
    (1, -4.07, 0.71, 116, 1),
    (54, -3.133, -1.327, 149, -1),
    (107, -1.019, -2.922, 146, 0),
    (172, -0.115, -6.421, 182, 1),
    (226, -0.115, -9.53, 192, 1),
    (270, 0.531, -12.072, 221, 0),
    (317, 2.753, -13.119, 259, 1),
    (390, 6.773, -13.163, 271, 4),
    (482, 11.65, -13.157, 247, -1),
    (556, 15.86, -13.188, 266, 1),
    (637, 20.184, -13.177, 283, 1),
    (721, 24.598, -13.14, 274, 0),
    (844, 31.271, -13.026, 270, 0),
    (900, 34.087, -12.969, 296, 1),
    (960, 35.106, -10.125, 367, 4),
]:
    east.location = street_pos(u, v, 1.642)
    east.rotation_euler = (rad(90 + pitch), 0, ANGLE + rad(yaw))
    for keyfield in ["location", "rotation_euler"]:
        east.keyframe_insert(data_path=keyfield, frame=t)

# At the foot of Lower Pike the alley continues south at right angles.
alley = camera(
    "08   Through the bend  |  40 seconds", street_pos(27, -5.84, 0.61), street_pos(0, -5, 0), 22
)
for t, u, v, yaw, pitch in [
    (1, 27.8, -5.89, 90, 2),
    (124, 21.5, -5.82, 89, 1),
    (242, 15.1, -5.66, 94, 6),
    (344, 10, -5.972, 108, 1),
    (425, 6.14, -6.292, 96, 5),
    (510, 2.013, -6.362, 91, 1),
    (558, -0.442, -6.479, 94, 0),
    (611, -2.665, -7.458, 130, -3),
    (679, -3.245, -10.32, 178, 1),
    (761, -3.245, -14.414, 185, 0),
    (860, -3.244, -19.803, 206, -6),
    (960, -3.214, -25.23, 177, 0),
]:
    alley.location = street_pos(u, v, -4.398 + max(0, u) * 4.36 / 32 + 1.64)
    alley.rotation_euler = (rad(90 + pitch), 0, ANGLE + rad(yaw))
    for keyfield in ["location", "rotation_euler"]:
        alley.keyframe_insert(data_path=keyfield, frame=t)
light((26, -15, 30), 0.52, 0.18, "ffecd6", (0, 0, 0), "Sun • break in cloud", "SUN")
# Optional directed path, separate from the navigable user perspective
walk = camera("00   Walk the market  |  40 seconds", (14.41, 0.2, 1.63), (3, 1, 3), 21.5)
points = [
    (1, 17.82, 0.55, 91, 12),
    (56, 13.8, 0.71, 89, 10),
    (108, 9.63, 1.12, 93, 4),
    (163, 6.39, 1.77, 103, -4),
    (213, 3.78, 1.533, 123, -7),
    (268, 1.62, 0.25, 127, -2),
    (316, 0.85, -0.14, 122, 0),
    (362, 0.25, 0.73, 63, -3),
    (412, 0, 3.14, 12, 2),
    (475, 0, 6.91, -7, 4),
    (510, 0, 9.01, -32, -3),
    (568, 0, 11.9, 9, 1),
    (616, 0, 13.81, 53, -5),
    (653, 0, 14.92, 60, -9),
    (693, 0, 16.32, 6, 0),
    (765, 0, 19.65, -23, -4),
    (850, 0, 24.12, 4, 2),
    (907, 0, 26.85, 15, -1),
    (960, 0, 29.28, -14, -2),
]
for t, x, y, yaw, pitch in points:
    walk.location = (x, y, 1.645)
    walk.rotation_euler = (rad(90 + pitch), 0, rad(yaw))
    for prop in ["location", "rotation_euler"]:
        walk.keyframe_insert(data_path=prop, frame=t)
for t, title in [
    (1, "Pike St"),
    (147, "Clock"),
    (256, "Fish"),
    (410, "Main Arcade"),
    (616, "Flowers"),
    (842, "Cross aisle"),
]:
    S.timeline_markers.new(title, frame=t)
S.camera = walk
S.sync_mode = "FRAME_DROP"
light((14, -1, 8), 975, 8, "e8f0ff", (3, -1, 3), "Street • skylight")
light((8.4, 13.4, 8), 620, 7, "e8f1ff", (4, 10, 2), "North • skylight")
# Subtle bloom around the practical lights, retained in Cycles output
S.use_nodes = True
comp = S.node_tree
glare = comp.nodes.new("CompositorNodeGlare")
glare.glare_type = "FOG_GLOW"
glare.threshold = 1.35
glare.quality = "HIGH"
glare.mix = -0.68
glare.size = 7
glare.location = (55, 250)
comp.nodes.get("Composite").location = (315, 204)
comp.links.new(comp.nodes.get("Render Layers").outputs[0], glare.inputs[0])
comp.links.new(glare.outputs[0], comp.nodes.get("Composite").inputs[0])
fit()
# Freeze type as actual geometry so the project is portable and glyphs survive glTF conversion.
bpy.ops.object.select_all(action="DESELECT")
textobjs = [o for o in S.objects if o.type == "FONT"]
for ob in textobjs:
    ob.select_set(True)
bpy.context.view_layer.objects.active = textobjs[0]
bpy.ops.object.convert(target="MESH")
bpy.ops.object.select_all(action="DESELECT")
bpy.context.view_layer.objects.active = None
bpy.data.orphans_purge(do_recursive=True)
S.frame_set(1)
for m in bpy.data.materials:
    if not m.use_nodes:
        continue
    for n in m.node_tree.nodes:
        if n.type == "TEX_IMAGE" and n.image and n.image.colorspace_settings.name == "sRGB":
            m.node_tree.nodes.active = n
            break
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type != "VIEW_3D":
            continue
        v = area.spaces.active
        v.overlay.show_overlays = False
        v.show_gizmo = False
        v.lens = 38
        v.clip_start = 0.035
        v.clip_end = 375
        r = v.region_3d
        r.view_perspective = "PERSP"
        r.view_rotation = walk.rotation_euler.to_quaternion()
        r.view_distance = 10
        r.view_location = walk.location + r.view_rotation @ V((0, 0, -10))
        v.shading.type = "SOLID"
        v.shading.color_type = "TEXTURE"
        v.shading.light = "STUDIO"
        v.shading.studio_light = "paint.sl"
        v.shading.show_cavity = True
        v.shading.cavity_type = "SCREEN"
        v.shading.show_object_outline = False
        v.shading.show_shadows = False
        v.shading.background_type = "VIEWPORT"
        v.shading.background_color = (0.35, 0.48, 0.56)
        v.shading.show_specular_highlight = True
        v.shading.curvature_ridge_factor = 1.1
        v.shading.curvature_valley_factor = 1.3
S["Location"] = "Pike Place Market, Seattle, WA • interpretive reconstruction"
S["Navigation"] = "F3 > Walk Navigation • W A S D + mouse • Tab gravity • click to finish"
S["Tour"] = "Numpad 0 and Space • frame 1 through 960 at 24 fps"
guide = bpy.data.texts.new("START HERE • Walking Pike Place")
guide.write("""PIKE PLACE MARKET   /   MAIN ARCADE
Seattle, Washington   •   1 Blender unit = 1 metre

Walk freely
Start in Layout. Move the pointer over the 3D view and press F3.
Search for Walk Navigation and press Enter. Use the mouse to look around.
W A S D moves, Q and E change height. Scroll changes speed. Tab toggles gravity.
Left-click confirms your new position. Esc returns to the starting point.
Try entering under FARMERS MARKET to the right of Rachel, then turning right.
The aisle has another exit on your right between Pure Food Fish and Sound Produce.

Ride along
Use Numpad 0 (View > Cameras > Active Camera) for the guided camera.
Shift Left Arrow returns to frame 1. Space starts and stops the 40 second tour.
The people animate whenever the timeline is running. Numpad 0 exits camera view.
In Scene Properties, switch Camera from 00 to 08 for the second walk.
Rewind to see Lower Pike descend past Il Bistro and curl into Post Alley.
The marker names describe the 00 walk. Cameras 01–07, 09, 10 and 11 are still views.
Camera 11 looks back up the ramp from the turn at Ghost Alley Espresso.
Use Z > Rendered to sample the lighting or F12 to render the guided view in Cycles.
For smooth navigation use the default texture preview in Solid shading.
If playback is slow you can disable the walking crowd with collection 09.

Scope
The model covers the clock approach, entrance, Lower Pike, part of Post Alley
and a section of the Main Arcade. Map context © OpenStreetMap contributors
https://www.openstreetmap.org/copyright
It is a photo-informed interpretation. Shop positions, prices and proportions
are approximate. Surrounding shop fronts and lower level signage are scenery.
The waterfront light is a stand-in. Blender free walk has no collision limits.
Open https://wildelmo.github.io/quest.market/ in Meta Quest Browser for WebXR.
""")
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT / "Pike Place.blend"), compress=True)
