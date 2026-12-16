import os
from pathlib import Path

import bpy

s = bpy.context.scene
s.render.resolution_percentage = 100
s.render.resolution_x = int(os.getenv("WIDTH", "720"))
s.render.resolution_y = int(s.render.resolution_x * 0.5625)
s.cycles.samples = int(os.getenv("SAMPLES", "4"))
s.cycles.use_denoising = os.getenv("DENOISE", "1") == "1"
# Keep the packed scene intact. Hide each figure and its attached props for the web covers.
out = Path(bpy.data.filepath).parent / "views"
if os.getenv("NO_PEOPLE") == "1":
    out /= "empty"
    for rig in s.objects:
        if rig.type == "ARMATURE":
            for child in rig.children_recursive:
                child.hide_render = True
out.mkdir(exist_ok=True, parents=True)
# The three tours use representative frames, all other cameras are static.
frames = {"08": 409, "16": 315, "00": 564}
for view in os.getenv("VIEWS", "00 01 02 03 04 05 06 07 08 09 10").split():
    s.render.resolution_y = int(s.render.resolution_x * (0.69 if view == "05" else 0.5625))
    s.camera = next(o for o in s.objects if o.type == "CAMERA" and o.name.startswith(view))
    s.frame_set(frames.get(view, 1))
    s.render.filepath = str(out / (view + ".png"))
    bpy.ops.render.render(write_still=True)
