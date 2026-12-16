# Page Mockups — Preview, NOT Production

This folder contains **in-progress page mockups** for the arXiv redesign. They're hosted here so stakeholders can review the work via a GitHub Pages URL without needing to clone the repo or unzip a bundle.

> **Agent contract:** nothing in `mockups/` is a build or style reference. Patterns are promoted into the design system ([arXiv/design-system](https://github.com/arXiv/design-system)) when stable — only the promoted version is canonical.

## What this is

Mockups are organized by context: public pages and internal tools.

## Data in a mockup

This repository is public. Before committing a mockup, check its text and its images:

- **People are made up:** every name, email address and IP address. Take names from [NAMES.md](NAMES.md), which lists names already checked against arXiv and the safe values for emails, IP addresses and IDs; new names go into the list first, and `mockups/checks/check-names.py` checks them.
- **Paper IDs cannot exist.** Use a number higher than arXiv publishes in a month, such as `2607.93842`, and invent the paper's title, abstract, authors and comments too. A public mockup that only displays a paper, such as the HTML paper page, may show a real one; a page that passes judgement on a paper (moderation, ownership, overlap) never does.
- **A page that judges work never shows arXiv's rules for judging it:** no thresholds, no criteria a moderator applies, no detail of how a check finds problems. Authors who knew the rules could game them. Where such a message goes, put a placeholder, such as "Warning message will display here"; the developers know the real text.
- **No screenshots of internal tools with real data.** The checks for personal data cannot read an image.

`checks/check-data.py` checks the text for real-looking email addresses, IP addresses and IDs, and lists images for a person to look at. It runs before every commit; [checks/README.md](checks/README.md#data-check) says how to turn it on and what to do when it finds something.

## The mockups by context

**`public/` — arxiv.org pages**

- **`abstract-phase2.html`** — the abstract page (paper landing page with title, authors, abstract, format/download actions, and citation section).
- **`holiday-announcement-band/`** — a holiday announcement band and the year-end message it links to: the band above the header takes Archival Blue, and its glyph is the 35th anniversary mark in gold, drawn for the band's 18px; the page is a short thank-you that opens with "arXiv at 35" artwork (the Open Blue wordmark with the light stroke of its chi in gold, and the anniversary 35). `holiday-band.css` holds the proposed register, written to move into the design system as it is. The band's sentence and the message are placeholders. Going live needs a change to the design system: a third band color, and a field for the register and the glyph in the announcements file.
- **`html-phase1.html`** — the HTML paper: the abstract page and the full-paper reader on one continuous surface, at Phase 1 scope. This is the current HTML-paper mockup. It replaces two earlier explorations.
- **`optin-modal/`** — the Labs opt-in modal, layered on a saved arxiv.org page.
- **`submission-metadata/`** — form validation on the "Add or Edit Metadata" step of a submission; its README explains the demo.
- **`submission-actions/`** — where a submission step's buttons go, on every screen width, shown on all nine steps, which are joined up so the flow can be walked through with Continue and Go Back (a completed step in the steps bar is a link; a step that is not available yet is not): Go Back and Continue close the main column, below the form, with the reason under Continue while it waits, and Continue (Submit on the last step) is the page's only primary button; every other action sits inside the group it acts on; the sidebar holds help only, and wraps below the actions on a narrow screen. On Upload Files, Upload sits beside the file field as a secondary button, with the Ancillary option under the row. On Review Files, each top-level file has Move up, Move down and Remove at the end of its row, with Add top-level file under the list, and the files table has a bar for the count of files marked for deletion, Keep all and Download package. On Process Files, a short message reports the result; View PDF and View HTML are one group under it and stay in place in every state; and the compiler summary is one card: its bar names the summary and holds the link to the raw log and Reprocess, and under the bar one scrolling box holds the highlight key, as a panel at the top, and then the log. On Confirm, four groups are set apart by headings and space: what to do here, with links back to the steps that edit the submission; "Your submission", the paper in a plain card, as the design system shows a paper in a list, with the subjects written out and its title one level below the section's heading; "Before you submit", with Preview PDF, View HTML and the confirmation checkbox; and the page's actions. Submit waits until the PDF has been previewed and the box is checked. One page; each view is a URL parameter: none (Upload Files, before upload), `?view=uploaded` (after upload), `?view=error` (after upload, when a further upload failed), `?view=review` (Review Files), `?view=process`, `?view=process-done` and `?view=process-error` (Process Files: while processing runs, after it succeeds, after it fails), `?view=confirm` and `?view=confirm-ready` (Confirm: before the PDF has been previewed, ready to submit). The bar of views shows on a step with more than one. `actions.css` holds what the design system does not provide yet, each rule marked as proposed, as a candidate or as mockup only; it includes proposed text styles for the sidebar, a candidate list whose items and order the reader sets, a copy of the scrolling box proposed for the design system, and stand-ins for Submit's own log highlights.
- **`submission-steps/`** — the submission steps: steps that are links are Link Blue, as in a list of links, and on a narrow screen, when the steps no longer fit on one row, the bar becomes a pager (the design system's pager.html): Previous, "Step 8 of 9", Next, where Previous and Next lead only to steps the submitter may open. One page; each view is a URL parameter: none (a new submission on Metadata), `?view=first`, `?view=back`, `?view=replacement`, `?view=today` (the steps as the design system draws them today: grey links, wrapping on a narrow screen). `steps.css` and `steps.js` hold the proposal, written to move into the design system as they are.
- (`images/` holds shared assets for these pages.)

**`internal/` — staff tools**

- **`admin-console/`** — Admin Console mockups: `user-page/`, `ownership-requests/`, `paper-details/`. Home of the metadata-panel, action-bar, and category-editor patterns queued for promotion. (A standalone `category-management/` page was removed 2026-08-11 — the category editor now lives inside the user page's privileges accordion and the paper page's edit-metadata modal.)
- **`arxiv-check/`** — arXiv Check checkmark/save affordances: `checkmark-buttons.html` plus three annotated design images.
- **`arxiv-check/overlap-report/`** — the overlap report, an arXiv Check page: a moderator compares the text of two or more papers or submissions. One page; each view is a URL parameter: none (a new version sent as a new paper), `?view=fraud`, `?view=three-ids`, `?view=form`, `?view=error`. `overlap.css` holds what the design system does not provide.
- **`arxiv-check/checkmark-status/`** — the status beside the checkmark, in `checkmark-status.html`: a copy of arXiv Check as it is today (the To-Do Queue with one submission open), built from the live tool's markup and stylesheet, with only the checkmark messaging changed. Moderators read a checkmark as "this will be announced"; a checkmark says one moderator has no more work to do, and only the status decides whether a submission is announced. The page is generated: edit `build.py` and run it.
- **`activity-dashboard/`** — the moderation reports (Submissions overview, Charts, Moderator contacts), in the structure Shamsi set on 2026-10-14: the reports in the header, each report's views and the subject filter in the second row.

Each page is static HTML (some with a sibling `styles.css`/`script.js`). Open in a browser; no build step, no server required.

## What this is NOT

- **Not a working arXiv build.** Most navigation stays inside the demo page. Links to PDF/TeX source on the abstract page do point to live arxiv.org.
- **Not the canonical design system.** The validated patterns (button styles, link styles, popovers, etc.) live in the design system, [`https://arxiv.github.io/design-system/`](https://arxiv.github.io/design-system/). These mockups *use* the design language being codified there but also include exploratory and in-progress treatments that may never reach production.
- **Not final visuals.** Colors, sizes, typography, and interactions are still iterating. Treat anything you see as a draft.
- **Not the complete redesign.** Search, browse, info pages, the submission flow, and other pages are not in this set.

## Where the source of truth lives

Mockups iterate quickly. Patterns that stabilize get promoted to the canonical design system:

| Want to see... | Look at... |
|---|---|
| Validated component CSS + tokens | [`https://arxiv.github.io/design-system/docs/design-system.css`](https://arxiv.github.io/design-system/docs/design-system.css) |
| Component and pattern pages | [`https://arxiv.github.io/design-system/`](https://arxiv.github.io/design-system/) (`buttons.html`, `links.html`, etc.) |
| Color palette and rules | [`https://arxiv.github.io/design-system/docs/colors.html`](https://arxiv.github.io/design-system/docs/colors.html) |
| Typography system | [`https://arxiv.github.io/design-system/docs/typography.html`](https://arxiv.github.io/design-system/docs/typography.html) |
| Non-negotiable design rules | [`https://arxiv.github.io/design-system/docs/DESIGN-POLICIES.md`](https://arxiv.github.io/design-system/docs/DESIGN-POLICIES.md) |
| Which docs page covers which component | the routing table in the design system's [`AGENTS.md`](https://github.com/arXiv/design-system/blob/master/AGENTS.md) |
| What is planned next | [`planning/NEXT-STEPS.md`](../planning/NEXT-STEPS.md), in this repository |

## Feedback

Projects that generate mockups will have their own communication channels (Slack and shared google docs). To share other feedback or random thoughts open an issue or message Shamsi directly.
