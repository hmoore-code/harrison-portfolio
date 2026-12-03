# Turning job-hunt mode back on

Everything job-hunting is still in the site, switched off. Turning it back on brings it all back exactly as it was on 3 December 2026. `ARCHIVE.md` in this folder lists every piece.

## The quick way

Ask Claude:

> Turn job-hunt mode back on: follow docs/job-hunt-mode/RESTORE.md.

## The steps

1. **Before relaunching, refresh anything dated.** The job-hunting words were written in late 2026. Read them in `content/copy.md` and update anything that has changed:
   - **Availability and location:** `## Top of page` > `Location` ("UK-based (I'd prefer hybrid, but open to remote) and available to start immediately").
   - **Target roles:** `## Top of page` > `### Roles`, the 5 role types.
   - **What you're looking for:** the headline, the "I want to join a team..." sentence in `### About me`, the "Share this site with" audiences, the `## Track record` heading and intro, and the second sentence of each project's skills box intro.
   - **The CV:** the CV pop-up still says "Come back shortly". Add the new CV if you have one.
   - **The footer offer**, "If you need a website, I'd be happy to chat": keep or drop it.
2. **Flip the switch.** In `src/config/site.ts`, change `export const JOB_HUNT_MODE = false;` to `export const JOB_HUNT_MODE = true;`.
3. **Check the build.** Run `npm run build`. It must finish with "Complete!" and no errors. If copy.md is missing a field, the build stops and lists what to fix.
4. **Check it looks right.** Open the site locally (`npm run preview`) or on a Vercel preview branch, at phone width (390px and 320px) and on desktop: the top of page, the "Help me find the right team" section, one project pop-up's skills box and the footer.
5. **Deploy.** Commit and push to `main`. Vercel publishes every push to `main` within a minute or two. Check the live site, and paste the link into a messaging app to check the share card title and description.

## If something has gone wrong

Git tag `job-hunt-mode-2026-12` is a full snapshot of the site in job-hunt mode, as it was before the switch was added. With the switch on and copy.md unchanged, the site builds identical to it, so you can compare against it, or look at any file as it was there.

## Turning it off again later

Set the switch back to `false`. The "off" words live in `content/copy.md` under `## When I'm not job hunting`.
