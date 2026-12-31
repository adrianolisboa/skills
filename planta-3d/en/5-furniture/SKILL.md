---
name: 5-furniture
description: Step 5 of the 3D home. Furnishes one room at a time, with signs that someone lives there.
disable-model-invocation: true
---

# Step 5: furniture

`ROOT` is `${CLAUDE_SKILL_DIR}/../..`. Needs the materials from step 4. One room at a time, each approved before the next.

1. Ask who lives there and what cannot be missing. List the furniture with size and place, and show the list before building.
2. Ready models come from Poly Haven (`https://api.polyhaven.com/assets?t=models`): `assets.json`, then `python3 ROOT/scripts/baixa.py`. Build whatever is not there.
3. Cushions, throws and sheets go through a cloth simulation. Too much pressure makes a balloon: lower it and add internal springs. Save the result, so you do not simulate again on every build.
4. Signs of use: an open book, a mug, a chair slightly turned, a throw falling to one side.
5. Outside each window there must be something: a tree, a building, a roof. Plain sky looks like a stage set.
6. Run a check by script: no object goes through a wall, the floor or another object. Plant leaves are the ones that most often slip through.
7. Look at full size for:
   - a book or magazine cover with a brand name (swap or turn it);
   - book spines facing the wall;
   - an object floating or sunk;
   - a cushion in front of a vase, which reads as one thing;
   - a picture facing the wall.

**Done when** the person approved each room and the path between doors has 60 cm free, because steps 6 and 8 walk along it.
