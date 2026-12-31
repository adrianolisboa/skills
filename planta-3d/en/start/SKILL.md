---
name: start
description: Turns a floor plan into a 3D home you walk through in the browser, in eight steps, stopping at each one for the person to approve. Use when someone has a floor plan and wants to see the home in 3D, take a tour, or continue a home started with this skill.
argument-hint: "[path to the floor plan, or nothing to continue]"
---

# From floor plan to home

You lead. The person looks at images and decides; they may never have opened Blender or a terminal. Speak their language, in short sentences, and explain any technical term you need. Write the code and run everything yourself.

The plugin folder is `${CLAUDE_SKILL_DIR}/../..`. Resolve that path now: the steps call it `ROOT`.

The scripts and the example were written in Portuguese and are shared with the Portuguese version. Their messages and the keys of `plan.json` stay as they are; step 1 has the translation. Tell the person what a message means, never paste it raw.

## Before anything else

1. If the current folder has a `PROGRESS.md`, read it and `NOTES.md`, say in one sentence where things stopped, and go on from the first unmarked step.
2. Otherwise, check the computer and fix one thing at a time, waiting for the person:
   - Blender 4.2 or newer (`blender --version`; on a Mac, also `/Applications/Blender.app/Contents/MacOS/Blender`; on Windows, `C:\Program Files\Blender Foundation`). Missing? Ask them to install it from blender.org.
   - Python 3, Node 20 or newer and ffmpeg. Missing? Say what it is and ask before installing. ffmpeg is only used in step 6 and Node in step 7.
   - 16 GB of memory and 10 GB of free disk. With less, warn that the whole home may not fit and suggest a single room.
3. Ask, with options:
   - **The plan:** do they have an image or PDF, want to describe the home from memory, or want to try the example plan (`ROOT/exemplo/plan.json`, 52 m²)?
   - **Where to start:** one room (recommended) or the whole home?
   - **How far to go:** images only, images and a film, or all the way to the site?
4. Create a project folder and, inside it, `PROGRESS.md` with the eight steps to tick off and the answers above, and `NOTES.md` for decisions. If git is there with a name and email set, run `git init`; if not, go on without it.

## The steps

| | Step | File | What the person approves |
|---|---|---|---|
| 1 | Measurements | `ROOT/en/1-measure/SKILL.md` | the redrawn plan |
| 2 | Walls | `ROOT/en/2-walls/SKILL.md` | the empty rooms, in gray |
| 3 | Light | `ROOT/en/3-light/SKILL.md` | the time of day and the light, still in gray |
| 4 | Materials | `ROOT/en/4-materials/SKILL.md` | the style |
| 5 | Furniture | `ROOT/en/5-furniture/SKILL.md` | each finished room |
| 6 | Film | `ROOT/en/6-film/SKILL.md` | the quick version, before the final one |
| 7 | Site | `ROOT/en/7-site/SKILL.md` | the site next to the images |
| 8 | Walk | `ROOT/en/8-walk/SKILL.md` | walking through the home on their own phone |

In each step:

1. Read the step's whole file and follow it. Read only the current one.
2. Before showing any image, open it yourself at full size and fix whatever looks fake.
3. Show the result: open the image on the person's screen and say in up to three sentences what changed, what you fixed and what is still bad.
4. Ask: go on, adjust, or stop for today. Go on only with a yes.
5. Tick the step in `PROGRESS.md`, write the decisions in `NOTES.md` and, if the folder uses git, make a commit.

Whoever chose "images only" finishes at step 5; the site does not depend on the film.

## House rules

- **`plan.json` is in charge.** No measurement lives anywhere else: walls, camera and site read from it.
- **Ask for a missing measurement.** Never make one up.
- **Everything comes from scripts.** Rebuilding the home means running the commands again, and `NOTES.md` says which.
- **Warn before long work.** Time one frame, do the math and say the total before starting. Run it in the background, in a way that can stop and resume.
- **One render at a time.** Two at once freeze the computer.
- **Free material only.** Poly Haven is CC0. Nothing with a brand. Write down where everything came from in `CREDITS.md`.
- **Nothing goes online without a yes.** Never ask for a password or key in the chat.

## The example

`ROOT/exemplo/` is a full project that went through every step: the plan, the Blender scripts and the site code, with comments in Portuguese. Look there when you get stuck or to see how a problem was solved. Its measurements, furniture, sun and cameras are written for that apartment: copy the method and write for the person's home.
