---
name: 8-walk
description: Step 8 of the 3D home. Makes the site easy to walk through, tests it and publishes it if the person wants.
disable-model-invocation: true
---

# Step 8: walk

`ROOT` is `${CLAUDE_SKILL_DIR}/../..`. Needs the site from step 7. See `ROOT/exemplo/site/main.js` and `ROOT/exemplo/scripts/site_chao.py`.

1. **Walk:** dragging looks around; clicking or tapping the floor walks there; arrow keys work too. The camera stays at eye level.
2. **Go through nothing:** save a grid of the free floor, minus the width of a person, and find the path on it.
3. **Plan in the corner**, drawn from `plan.json`: it shows where the person is and takes them to the room they tap.
4. **Enter through the front door**, which opens, waits for the camera to pass and closes.
5. One line of help, which disappears at the first move. A clear message if the device cannot open the home.

Test in a real browser, at 390x844 and at 1440x900:

- the entrance, tapping the floor, dragging, the arrow keys and the plan;
- the path from each room to all the others;
- the console with no errors.

Then ask the person to open it on their own phone, over the home network, and tell you what felt odd.

**Publish** only if they want to. Ask where: a site they already have or a new address. They do the login; you never ask for a password or key. Tell them how heavy the site is and the traffic limit of the chosen plan, checked on the company's page. After publishing, open the address and repeat the test.

**Done when** the person walked through the home on their phone. Close `PROGRESS.md` and say how to open, rebuild and change the home.
