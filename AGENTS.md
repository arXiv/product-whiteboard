# Agent guide — product-whiteboard

Instructions for every AI assistant working in this repository. `CLAUDE.md` points here.

**This repository is public, and a push is published.** GitHub Pages serves `main` at https://arxiv.github.io/product-whiteboard/ a minute or two after a push, with no review in between. Read *Data* before you write anything.

## Data

The rules are in [README.md, *Data in this repository*](README.md#data-in-this-repository) and [mockups/README.md, *Data in a mockup*](mockups/README.md#data-in-a-mockup). In short:

- **People are made up.** Names come from [`mockups/NAMES.md`](mockups/NAMES.md); email addresses end in `example.org`, `example.edu` or `example.com`; IP addresses are `192.0.2.x` or `203.0.113.x`.
- **On a page that judges work** (moderation, ownership, overlap), **papers are made up:** IDs arXiv cannot reach, such as `2607.93842` and `submit/9104582`, with invented titles, abstracts and authors.
- **arXiv's rules for judging work never appear:** no thresholds, no criteria, no detail of how a check finds problems. Put a placeholder where such a message goes.
- **Screenshots and saved pages the person shares are reference only.** Read them, build with invented data, and never commit them. No screenshot of an internal tool with real data goes in the repository.
- **The person can override a rule on purpose.** Flag the real data, explain the rule, and keep the data only when they confirm; then add it to `mockups/checks/data-allow.txt` with the reason.

`mockups/checks/check-data.py` runs before every commit, from a git hook and a Claude Code hook. In a new copy of the repository, turn the git hook on once: `git config core.hooksPath .githooks`. The check cannot judge names or images; that part is yours. Never skip it with `--no-verify`. Details: [mockups/checks/README.md](mockups/checks/README.md#data-check).

## Two kinds of mockup

**A change to something that exists,** such as an arXiv Check screen, an Admin Console page or an arxiv.org page. First copy it as it is today, from the saved page or screenshots the person gives you: its markup, its stylesheet and its layout. Then change only the elements the proposal is about. Do not redesign, restyle or tidy the rest: the mockup shows one change against today. Keep only the parts of the live stylesheet the page uses. Example: [`mockups/internal/arxiv-check/checkmark-status/`](mockups/internal/arxiv-check/checkmark-status/), where `build.py` builds the page and `check.css` is the live stylesheet trimmed to the rules it uses.

**A new page.** Build it from the design system, [arXiv/design-system](https://github.com/arXiv/design-system):

1. Read the design system's [`AGENTS.md`](https://github.com/arXiv/design-system/blob/master/AGENTS.md). Its routing table names the docs page for each component, and its rules apply here.
2. Start from [*Using the design system*](https://arxiv.github.io/design-system/docs/using.html) for the page skeleton.
3. Link the design system's published files, in this order:

   ```html
   <link rel="stylesheet" href="https://arxiv.github.io/design-system/docs/fonts.css">
   <link rel="stylesheet" href="https://arxiv.github.io/design-system/docs/design-system.css">
   <script src="https://arxiv.github.io/design-system/docs/theme.js"></script>
   ```

   For an internal tool, add `class="ds-internal"` to `<html>`, and `internal-tools.css` from the same place after `design-system.css`.

Linking the design system's published site is the one exception to its rule against loading files from other sites; load nothing else from outside. What a mockup adds goes in one small stylesheet beside it. Example: [`mockups/internal/arxiv-check/overlap-report/`](mockups/internal/arxiv-check/overlap-report/).

## Where things go

| What | Where |
|---|---|
| A mockup of an arxiv.org page | `mockups/public/` |
| A mockup of an internal tool | `mockups/internal/<tool>/<proposal>/`, with the page named for the proposal, such as `checkmark-status.html` |
| An audit or study | `research/audit-<topic>.md`, with its screenshots in `research/<topic>-screenshots/`, as [`research/audit-labs.md`](research/audit-labs.md) does. Describe what each screenshot shows; findings and judgements are the person's |
| To-dos and open proposals | `planning/` |

A new mockup is listed in two places: a link in [`mockups/index.html`](mockups/index.html), in the menu and in the list, and an entry in [`mockups/README.md`](mockups/README.md), *The mockups by context*.

## Notes for the build

A mockup that a developer will build from has a `README.md` beside it: the notes for the build. They let a developer, or an AI assistant, take in the mockup without reading its code. Use the sections of [`mockups/public/submission-actions/README.md`](mockups/public/submission-actions/README.md), in its order:

1. **Status**, first: a current proposal, adopted in the design system, or replaced, and by what.
2. **What this mockup changes**: the short list of decisions it shows.
3. **Views**: each URL parameter and what it shows.
4. **What to build each part from**: the design system page for each part.
5. **CSS in the mockup's stylesheet**: every rule under one of three labels, with the same labels in the stylesheet's comments.
   - *Mockup only*: part of the mockup's own workings. Not for the build.
   - *Not in the design system*: a layout the design system does not provide.
   - *Copy of a design system rule*: there only until the design system publishes the rule.
6. **Not real**: placeholder text, made-up data, and scripts that stand in for a server.

The notes are the one place for these facts. The comment at the top of the page and the entry in `mockups/README.md` point to the notes and do not repeat them. When the design system publishes a rule that a mockup copied, remove the copy and update the notes.

## Before you commit

1. Open each changed page in a browser (a `file://` address works, with no server) and try what changed, at a laptop width and a phone width.
2. Run `python3 mockups/checks/check-data.py`. The hooks run it too.
3. If you changed a public paper mockup, run `python3 mockups/checks/verify-mockups.py` before and after the change, and compare.
4. Read the whole diff.

## Commits and pushes

Commit straight to `main`: this repository has no branches or pull requests. Make few, finished commits, and ask the person before every push, because a push publishes.
