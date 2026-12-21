# Submission steps: notes for the build

**Status.** Adopted. The design system has this now: build the steps bar from [Navigation: Steps](https://arxiv.github.io/design-system/docs/navigation.html#steps). This mockup stays as the record of the proposal.

It shows Submit's steps bar at every screen width. [Open the mockup](https://arxiv.github.io/product-whiteboard/mockups/public/submission-steps/index.html).

## What this mockup changes

1. **A step that is a link looks like one**: Link Blue, as in a list of links.
2. **On a narrow screen the bar becomes a pager**, when the steps no longer fit on one row: "Step 8 of 9" on the left, Previous and Next on the right, on one row at every width.
3. **Previous and Next lead only to steps the list links to.** A reader can go back to a completed step and never ahead to one that is not available yet.

## Views

Each view is a URL parameter.

| `?view=` | What it shows |
|---|---|
| none | A new submission on Metadata, step 8 of 9 |
| `first` | The first step, with nothing done yet |
| `back` | Gone back to Category: the later steps stay links |
| `replacement` | A replacement, which has 8 steps, on Upload Files |
| `today` | The page without `steps.css`. It was the comparison with the design system before the change. The design system has the change now, so this view no longer shows the older look. |

## What to build each part from

| Part | Design system |
|---|---|
| Steps bar, and its pager on a narrow screen | [Navigation: Steps](https://arxiv.github.io/design-system/docs/navigation.html#steps), with the design system's `subnav.js` |

## CSS and script in this folder

| File | Label | For the build |
|---|---|---|
| `steps.css` | Copy of a design system rule | Do not copy. The design system's stylesheet has these rules. The last rule in the file is mockup only. |
| `steps.js` | Copy of a design system script | Do not copy. The design system's `subnav.js` does this. |

## Not real

- Every person on the page is made up.
