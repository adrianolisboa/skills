---
name: 1-measure
description: Step 1 of the 3D home. Reads the floor plan and saves every measurement in plan.json.
disable-model-invocation: true
---

# Step 1: measurements

`ROOT` is `${CLAUDE_SKILL_DIR}/../..`.

Only numbers in this step. A mistake here shows up in all the others.

1. Open the plan at full size and list what you can read: dimensions, scale, room names, which way each door opens, windows. If it is a crooked photo, use the written dimensions, not the pixels.
2. Ask for what is missing, all at once, with a suggestion the person only has to confirm:
   - ceiling height, city and where north is: no suggestion, they have to tell you;
   - doors: 2.10 m high, hinged on the side of the nearest wall, opening into the room;
   - windows: from a sill at 0.95 m up to 2.15 m; in the bathroom, from 1.60 m to 2.15 m;
   - where each door and window sits on its wall, when the plan does not show it.

   If the plan has no dimensions at all, ask for the size of one wall and get the others by proportion, warning that they are approximate.
3. Write `plan.json`, always in meters. If the person uses feet, convert, and show both. The format is at the top of `ROOT/scripts/planta.py`, and `ROOT/exemplo/plan.json` is a finished example. The keys and fixed values stay in Portuguese, because the scripts read them:

   | In the file | Meaning |
   |---|---|
   | `externo` | outer outline |
   | `comodos` | rooms (name them in the person's language); `"aberto": true` for a balcony or yard |
   | `paredes` | walls |
   | `vaos` | openings: `porta` door, `correr` sliding door, `janela` window, `passagem` open passage |
   | `parede`, `ini`, `fim` | which wall, start and end along it |
   | `abre` | way the door swings on the drawing: `norte` up, `sul` down, `leste` right, `oeste` left |
   | `dobradica`, `aberta` | hinge at `ini` or `fim`; degrees it stays open in the images |
   | `pe_direito`, `norte`, `latitude`, `cidade` | ceiling height, north, latitude, city |

   Add `"idioma": "en"` so the drawing uses decimal points.
4. Run `python3 ROOT/scripts/planta.py confere` (check) until it closes: the last line says "a planta fecha". `ERRO` lines say what is wrong. If the sum does not match, the difference in m² usually points to a wall that was forgotten or counted twice. Do not round a measurement to make it close: go back to the plan.
5. Run `planta.py desenha plan.png` (draw) and open the image. Drawing needs Pillow; if it is missing, install it in a virtual environment inside the project. Compare with the original, room by room and opening by opening, including which way each door swings. If the person described the home from memory, compare with each of their sentences.

**Done when** the check closes and the person has seen the drawing, next to their own plan if there is one, and said it is the same home. List separately every measurement that was suggested or taken by proportion.
