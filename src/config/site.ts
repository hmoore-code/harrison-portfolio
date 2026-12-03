// Job-hunt mode: the one switch for every job-hunting word on the site.
//
// true  = the site exactly as it was while Harrison was looking for work (git tag job-hunt-mode-2026-12):
//         the job-hunting headline, roles, location, "share this site with" box, asks and footer offer.
// false = the same site without the job-hunting asks. The "off" words live in content/copy.md under
//         "## When I'm not job hunting"; the job-hunting words stay in copy.md, untouched.
//
// Everything this switch controls is listed in docs/job-hunt-mode/ARCHIVE.md.
// To turn it back on, see docs/job-hunt-mode/RESTORE.md.
export const JOB_HUNT_MODE = false;
