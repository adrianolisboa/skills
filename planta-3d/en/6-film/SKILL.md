---
name: 6-film
description: Step 6 of the 3D home. Makes the film that rises from the floor plan and walks through the home.
disable-model-invocation: true
---

# Step 6: film

`ROOT` is `${CLAUDE_SKILL_DIR}/../..`. Needs the rooms approved in step 5. It can be skipped: the site does not depend on it.

1. Agree on the format (vertical, horizontal or square), the length (30 seconds is enough) and the path. One that works: the plan from above, the walls rise, the camera enters through the door and ends on the balcony.
2. Split it into short shots, one per room, each with its own exposure. See `ROOT/exemplo/scripts/film.py`.
3. Camera at 1.35 m, slow, no sudden turns, passing through the middle of the openings. While the plan rises, the camera points straight down until the end.
4. Make a quick version, at 480 px and few samples, and show it. Go on only with the path approved.
5. Render one final frame and multiply: tell the person how many hours it will take. The 34 seconds of the example took about 7 hours on a MacBook Air M5.
6. Save frame by frame as PNG, one shot at a time, skipping the ones that already exist. That way, if it stops, it resumes. Computer plugged in and set not to sleep.
7. Check for shimmer: the noise filter errs differently on each frame and plain walls seem to boil. `ROOT/exemplo/scripts/mede_mancha.py` measures it and `estabiliza.py` fixes it, by aligning neighboring frames using the camera and the depth and averaging them. For that, save the depth too.
8. Join with ffmpeg from the numbered sequence (`-framerate 24 -i %04d.png`). A list with a duration per frame loses some. Count the frames of the final file.

**Done when** the frame count matches, nothing flickers on the walls and the person watched the whole film.
