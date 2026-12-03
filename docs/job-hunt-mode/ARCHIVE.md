# Job-hunt mode: archive of the job-hunting copy

Saved on 3 December 2026, when Harrison started a new job and turned job-hunt mode off.

- **The switch:** `JOB_HUNT_MODE` in `src/config/site.ts`. `true` shows everything below exactly as it was; `false` shows the "off" version.
- **Full snapshot:** git tag `job-hunt-mode-2026-12` (on GitHub) is the whole site as it was on the day, before any of this was added. With the switch set to `true`, the site builds byte for byte identical to that tag (checked on 3 December 2026).
- **Where the words live:** every job-hunting word below is still in `content/copy.md`, unchanged, in its usual place. The "off" words are in a separate section at the end of `content/copy.md`, `## When I'm not job hunting`.
- **How to turn it back on:** see `RESTORE.md` in this folder.

The original copy is quoted verbatim in the code blocks below, exactly as written in `content/copy.md` (so `**bold**` and `[link](address)` are the copy file's markings for bold text and links).

---

## Homepage: top of page

All in `src/components/Hero.astro`. Words come from `## Top of page` in `content/copy.md`.

### 1. Headline (replaced)

Copy field: `## Top of page` > `Headline`

Original:

```
Hey, I'm Harrison, I'm looking to join a team working on the future of education or work
```

Off: from `## When I'm not job hunting` > `Headline`:

```
Hey, I'm Harrison, I design experiences that help people learn and do their best work
```

### 2. Last sentence of the "I've been an electrician" paragraph (hidden)

Copy field: `## Top of page` > `### About me`, third paragraph

Original paragraph:

```
I've been an electrician, an artist, a VC-backed founder, and I've studied at the world's best art and design schools. I want to join a team whose products or services empower people to learn, connect and do their best work.
```

Hidden sentence:

```
I want to join a team whose products or services empower people to learn, connect and do their best work.
```

Off: the last "About me" paragraph is swapped for `## When I'm not job hunting` > `### About me, last paragraph`:

```
I've been an electrician, an artist, a VC-backed founder, and I've studied at the world's best art and design schools.
```

The first two "About me" paragraphs (school and the mission; lifelong learning, attention and open-ended exploration) show in both modes.

### 3. Roles lead-in and list (hidden)

Copy field: `## Top of page` > `### Roles`

Original:

```
**Titles** don't mean much to me, but I'd excel in the following role types in a mission-driven team:

- Creative strategist, creative producer or content designer
- Learning and development designer or coordinator
- Coach or mentor
- Head of community or student experience
- Customer education manager
```

Shown as a lead-in paragraph and a star-bulleted list (`hero__group`, `bullets bullets--star`).

Off: nothing. The whole group is left out.

### 4. Location line (hidden)

Copy field: `## Top of page` > `Location`

Original:

```
📍 I'm UK-based (I'd prefer hybrid, but open to remote) and available to start immediately.
```

Off: nothing.

### 5. "Share this site with" box (hidden)

Copy field: `## Top of page` > `### Share this site with`

Original:

```
To help me find a team, you could share this site with…

- Heads of learning, community or programme teams
- Founders building learning or future of education products
- People who run research teams at think tanks and innovation hubs
```

Shown as the wavy-bordered box (`hero__share-with`): the lead-in as a 28px subheading, then the 3 share drawings (`src/components/SharePeople.astro`, drawings in `assets/share-icons/`) with these 3 lines as their labels.

Off: nothing. The whole box, drawings included, is left out.

### 6. "Thanks for your help!" in the closing line (hidden)

Copy field: `## Top of page` > `### Closing line`

Original:

```
Below are selected projects that showcase my experience. You can view my CV for a more in-depth look. Thanks for your help!
```

Off: from `## When I'm not job hunting` > `### Closing line`:

```
Below are selected projects that showcase my experience. You can view my CV for a more in-depth look.
```

Unchanged in both modes: the "**Skills**-wise, my biggest strengths are:" list with its 5 strengths, and the portrait.

---

## Homepage: closing section (id `cv`, heading id `record-heading`)

In `src/components/TrackRecord.astro`. Words come from `## Track record` in `content/copy.md`.

### 7. Heading (replaced)

Copy field: `## Track record` > `Label`

Original:

```
Help me find the right team
```

Off: `## When I'm not job hunting` > `Track record label`:

```
Get in touch
```

### 8. Paragraph (replaced)

Copy field: `## Track record` > `Intro`

Original:

```
I'm a people-loving, end-to-end builder who combines user research, creative production, coaching and mentoring. If you're working on the future of learning and work, or you know someone who is, get in touch or share this portfolio with them. Thanks for your help!
```

Off: `## When I'm not job hunting` > `Track record intro`:

```
I'm a people-loving, end-to-end builder who combines user research, creative production, coaching and mentoring.
```

The CV, Share and Contact buttons show in both modes.

---

## Project pop-ups (all 6)

In `src/components/ProjectDialog.astro`, in the skills box (`section.skills-box`). The pop-ups are the dialogs `worker-feedback-club`, `tempr`, `clever-constraints-for-writers`, `full-cycle-writing-workshop`, `the-steel-core` and `solo-show`.

### 9. Skills box heading (replaced, on all 6)

Copy field: each `## Project: ...` > `### The skills I could bring to your team 🫵` (the heading itself is the copy)

Original:

```
The skills I could bring to your team 🫵
```

The 🫵 shows as a separate animated span (`.point`) that "jabs" every 4 seconds.

Off: `## When I'm not job hunting` > `Skills box heading` (no emoji, so no animation):

```
Where these skills apply
```

### 10. Skills box intro, second sentence (replaced, on all 6)

Copy field: the paragraph under each project's `### The skills I could bring to your team 🫵`.

Off: the site keeps the paragraph's first sentence (the "I can..." sentence) and replaces the rest with `## When I'm not job hunting` > `Skills box lead-in`:

```
These skills also apply to problems like:
```

Original paragraphs (the replaced sentence is the second one):

Worker Feedback Club (`worker-feedback-club`):

```
I can convene groups whose interests don't necessarily align, find goals they share, and design ways to make collaboration easier. I can point these same skills at a learning setting in a variety of ways, like:
```

Angry words app, Tempr (`tempr`):

```
I can turn expert methods into something a beginner can use, design for people to learn by doing, and write instructions that make an AI behave well. I can use these skills equally well in learning and education settings. For example, in:
```

Writer's prompt library (`clever-constraints-for-writers`):

```
I can lower barriers, design fun ways into creative and intellectual practice, and help people feel they belong to something. This is what I want to be doing with an organisation in the education space. For example, working on:
```

Cohort-based writing workshop (`full-cycle-writing-workshop`):

```
I can take skills people find overwhelming and break them into manageable parts, facilitate live learning environments, and change course quickly when students need it. I'd love to use these abilities to help more people learn and grow. For instance:
```

DocFest awards trophies (`the-steel-core`):

```
I can manage diverse stakeholders, deliver end-to-end on a budget and a deadline, and help organisations close the gap between their values and what people experience. I want to do this with a team in the future of learning space, working on things like:
```

Crowdfunding my education (`solo-show`):

```
I can develop creative solutions by researching in the field, design for participation, and connect ideas from different worlds. I'd love to be directing these skills towards problems and solutions in the future of education, like:
```

The 5-item list under each intro shows in both modes, unchanged.

### 11. Skills box closing ask (hidden, on all 6)

Copy field: `## Projects` > `Skills box closing line`

Original:

```
If you're in a team working on one of these problems, or you know someone who is, please get in touch or share this project with them. Thanks!
```

Shown as `p.skills-box__closing` between the list and the Share and Contact buttons.

Off: nothing. The Share and Contact buttons and the "Next" navigation show in both modes.

---

## Footer line (foot of the homepage and of every pop-up)

In `src/components/SiteCredit.astro`, used by `src/components/Footer.astro` and the pop-ups.

### 12. Website offer (hidden)

Copy field: `## Contact and footer` > `Footer`

Original (with its em dash, as written at the time):

```
🎨 I built this website myself—from concept to copywriting to coding in Claude. If you need a website, I'd be happy to [chat](mailto:harrison@thenewworkday.com).
```

"chat" linked to `mailto:harrison@thenewworkday.com`.

Off: `## When I'm not job hunting` > `Footer` (no link):

```
🎨 I built this website myself, from concept to copywriting to coding in Claude.
```

---

## Page metadata (what link previews show)

In `src/layouts/Base.astro` (share card tags) and `src/pages/index.astro` (meta description). Words come from `## Page title and share card`.

### 13. Meta description, og:description and twitter:description (replaced)

Copy field: `## Page title and share card` > `Share card description`

Original:

```
I build learning experiences, collaboration tools and cultural artefacts that help people connect, learn and do their best work. See my projects and how you can help.
```

Off: `## When I'm not job hunting` > `Share card description`:

```
I build learning experiences, collaboration tools and cultural artefacts that help people connect, learn and do their best work. See my projects.
```

### 14. og:title and twitter:title (replaced)

Copy field: `## Page title and share card` > `Share card title`

Original:

```
Harrison is looking for a team working on the future of education
```

Off: `## When I'm not job hunting` > `Share card title`:

```
Harrison Moore: selected projects on learning and collaboration
```

The page title (`<title>`), the share image and its alt text are the same in both modes.

---

## Not changed in either mode

The CV link and the CV pop-up (which now shows the CV itself, added on 3 December 2026 and not part of job-hunt mode), all testimonials, all case study content above the skills box, every Share and Contact button, the page title, and the share card image (a photo with no words on it).
