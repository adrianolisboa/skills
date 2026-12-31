---
name: 4-materials
description: Step 4 of the 3D home. Chooses the style with the person and applies floors, walls, woods and fabrics.
disable-model-invocation: true
---

# Step 4: materials

`ROOT` is `${CLAUDE_SKILL_DIR}/../..`. Needs the light approved in step 3.

1. Offer three styles, one sentence each, tied to the person's city and home: floor, wood, main color, one supporting color. Wait for the choice and write it in `NOTES.md`.
2. Choose the textures on Poly Haven (`https://api.polyhaven.com/assets?t=textures`), put them in `assets.json` in the format of `ROOT/exemplo/assets.json` and download them with `python3 ROOT/scripts/baixa.py`.
3. For each texture, before using it:
   - **Real size.** The API says how many millimeters it covers (`dimensions`). Save it in `textures.json` and use it for the scale.
   - **Average color.** Measure the image. Names mislead: a linen that sounded off-white was blue. Does it leave the style? Correct it in the material or swap it.
4. Wood grain follows the length of the piece: board, door, table leg.
5. Tile, terrazzo and slats look better when you build them, with a small change of tone in each piece.
6. A white wall is paint: a little below pure white, and never smooth like plastic.
7. Two equal pieces side by side do not show the same part of the texture: shift one of them.

**Done when** no texture visibly repeats, the scale looks right next to a door (2.10 m) and the person approved the style in two rooms, or in the only one if the project is a single room.
