---
name: 3-light
description: Step 3 of the 3D home. Puts the sun in the right place and sets the exposure of each room, with the home still gray.
disable-model-invocation: true
---

# Step 3: light

`ROOT` is `${CLAUDE_SKILL_DIR}/../..`. Needs the empty home from step 2.

The home stays gray: color hides mistakes in the light.

1. Ask what mood the person wants (morning, late afternoon, cloudy day) and suggest a date and time.
2. Run `python3 ROOT/scripts/sol.py <latitude> <date> <time>`; run it without arguments to see the format. It gives the sun's height and direction. Add the plan's `norte` to the direction and say which windows get sun. If none do, suggest another date. The midday sun is to the south in the northern half of the world and to the north in the southern half; near the tropics, in summer, it can switch sides.
3. Run `python3 ROOT/scripts/ceus.py <height>`: it lists the Poly Haven skies whose sun is closest to that height, already measured. Accept up to 1 degree of difference; if none fits, shift the time until one does. Put the name in `assets.json` (`{"ceus": {"name": "4k"}}`) and download it with `python3 ROOT/scripts/baixa.py`, run from the project folder.
4. Rotate the sky until the sun is in the computed direction. Check it in the view from above of step 2, with the ceiling invisible to the camera only: the patch of sun leaves the window away from the sun. Do not trust the angle number, because it is easy to get wrong which way Blender counts.
5. Give each camera its own exposure, like a photographer. A room on the shady side may need four times more than one on the sunny side. With a single exposure, some room comes out black. A room that only sees sky turns blue: adjust that camera's white balance.
6. Color through the AgX conversion. Lamps stay off in daytime, unless the person asks.

**Done when** every room reads well in gray, the patch of sun falls where the math says, the window is not a white rectangle and the person likes the time of day. Write the date, time, sky and exposures in `NOTES.md`.
