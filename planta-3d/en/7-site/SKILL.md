---
name: 7-site
description: Step 7 of the 3D home. Takes the home to the browser with Blender's light already baked in.
disable-model-invocation: true
---

# Step 7: site

`ROOT` is `${CLAUDE_SKILL_DIR}/../..`. Needs the rooms approved in step 5.

The browser does not compute light the way Blender does. So the light goes ready, baked onto the surfaces. The whole path is in `ROOT/exemplo/scripts/site_*.py` (the order, in `site.sh`) and in `ROOT/exemplo/site/main.js`.

1. **Prepare.** Join the pieces by room and by material. Remove what nobody sees: backs of cabinets, outer faces of walls, the inside of upholstery. Look for anything going through a wall: its shadow would be baked on the other side.
2. **Bake the light** in Cycles, direct and indirect, without the color. Walls, floors and large pieces get one image per room. Fabric, plants and small things get the light on each vertex, in an attribute with its own name starting with `_`: the exporter puts a white color first if you use the common vertex color.
3. **Clean the noise** from the baked image. Fill the margin around each piece with a mirror of its edge; a stretched edge becomes a streak.
4. **Reflections:** one 360-degree image per room. **Windows:** one image of the view.
5. **Build with three.js.** Texture color times the baked light, plus the reflection. No lamps. The reflection does not light things again: if the site is brighter than the photo, the light went in twice.
6. **Color:** the same AgX table as Blender, exported to a file, with the exposure of each room.
7. **Compress:** meshopt and WebP. Use the same position grid for every piece, or dotted gaps appear between them. What loads before entering stays under 10 MB.
8. If a file fails on the way, try again before showing an error: a phone with a weak signal is common.

**Done when** three views from Blender and from the site, with the same camera and side by side, look like the same photo. Show the pairs to the person and say what still differs.
