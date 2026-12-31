---
name: 2-walls
description: Step 2 of the 3D home. Builds the empty home in Blender from plan.json.
disable-model-invocation: true
---

# Step 2: walls

`ROOT` is `${CLAUDE_SKILL_DIR}/../..`. Needs the `plan.json` from step 1.

Write `scripts/build.py`, which reads `plan.json`, builds everything from scratch and saves `renders/home.blend`. Run it with `blender -b --factory-startup -P scripts/build.py`. The `build.py` and `lib.py` in `ROOT/exemplo/scripts` show how to make the glass, the door and a wall with an opening, but the positions there belong to that apartment: do not copy the whole file.

- Real sizes for everything: wall thickness, openings, door leaf, track, window frame, glass.
- A wall with an opening becomes pieces (beside, above and below it). It is safer than cutting a hole.
- Baseboard, door frame, window sill, threshold and ceiling. Round the corners by 2 mm: a sharp edge gives away the 3D.
- Glass with thickness. On the back face, let the light go straight through, or a curved black stain appears in the window.
- Inside doors open by `aberta` degrees (write it in `plan.json`), touching no wall and no furniture to come.
- Everything in light gray for now, with a plain white sky as temporary light and enough exposure to see the corners. The real light comes in step 3.
- One camera per room, 1.35 m from the floor, level, with a 20 to 28 mm lens, inside the room.

Also write `scripts/shot.py`, which renders one camera with a chosen width and number of samples. For a check image: 960 px and few samples. Also make a view from above, with the ceiling and the walls over 1.20 m invisible to the camera only: that is where you check the doors now and the sun in step 3.

**Gap test:** cover doors and windows from outside, raise the exposure by 6 stops and render each room. It must come out black. A bright line in a corner is a wall that does not touch.

**Done when** each room has an image, passed the gap test, and the person recognized the home.
