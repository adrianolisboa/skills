# floor-plan-3d: from a floor plan to a home you walk through

[Português](README.md)

[![Living room of the 3D apartment](sala.jpg)](https://www.adrianolisboa.com/guia-planta-que-vira-casa/apartamento/)

[Walk through this apartment](https://www.adrianolisboa.com/guia-planta-que-vira-casa/apartamento/) (its buttons are in Portuguese). It came from a 52 m² floor plan.

## Install

Inside Claude Code:

```
/plugin install floor-plan-3d --marketplace adrianolisboa/skills
```

To make yours, open Claude Code in an empty folder and type:

```
/floor-plan-3d:start
```

Claude checks what you still need to install, asks for the plan and does one step at a time. At the end of each one, it shows the result and waits for your yes. You can stop and come back another day: the same command picks up where you left off.

| Step | Command | What you get |
|---|---|---|
| 1 | `/floor-plan-3d:1-measure` | the plan in numbers, checked |
| 2 | `/floor-plan-3d:2-walls` | the empty home, in gray |
| 3 | `/floor-plan-3d:3-light` | your city's sun, at the time you choose |
| 4 | `/floor-plan-3d:4-materials` | floors, walls, wood and fabric |
| 5 | `/floor-plan-3d:5-furniture` | the furnished home |
| 6 | `/floor-plan-3d:6-film` | a film of about 30 seconds |
| 7 | `/floor-plan-3d:7-site` | the home in the browser |
| 8 | `/floor-plan-3d:8-walk` | walking through it on a computer and a phone |

The step commands are for redoing a single part.

**You need** Claude Code on a paid plan, [Blender](https://www.blender.org) (free) and a computer with 16 GB of memory. Start with one room: the whole home takes hours of computer time.

To do it by hand, request by request, see the [guide](https://www.adrianolisboa.com/en/floor-plan-to-3d-home/). The apartment's code is in [`exemplo/`](exemplo), with comments in Portuguese.

The idea and the order of the steps come from [Kevin Vaghasiya's video](https://x.com/KevinVaghasiya5/status/2137564228500496467).

## What's in the folder

- `pt/` and `en/`: the same skills in both languages. Change a step in one, change it in the other.
- `scripts/`: `planta.py` checks and draws the plan, `sol.py` says where the sun is, `ceus.py` finds a sky with the sun at that height, `baixa.py` gets free models and textures from Poly Haven.
- `exemplo/`: a 52 m² apartment that went through every step.
