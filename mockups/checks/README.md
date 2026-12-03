# Checks

The scripts here check the repository before anything is published:

- **`check-data.py`** looks for real-looking personal data in any file, before every commit. See *Data check*, below.
- **`check-names.py`** checks the invented names in [`../NAMES.md`](../NAMES.md) against arXiv's author search. Run it after adding names.
- **`verify-mockups.py`** runs regression checks on the public paper mockups. See *Verification harness*, below.

## Data check

`check-data.py` checks the part of the rules in [*Data in a mockup*](../README.md#data-in-a-mockup) that a script can check: email addresses off the reserved example domains, IP addresses outside the documentation ranges, paper IDs that could be real in internal mockups, submission IDs under 9,000,000, and images for a person to look at. It cannot tell a real name from an invented one.

It runs before every commit in two ways:

- **The git hook**, for everyone who commits. Turn it on once in each copy of the repository:

  ```
  git config core.hooksPath .githooks
  ```

- **The Claude Code hook** in `.claude/settings.json`, for commits made by Claude Code, with no setup. When the git hook is on, this one steps aside.

To check every tracked file by hand: `python3 mockups/checks/check-data.py`.

When it finds something, replace it with invented data from [`../NAMES.md`](../NAMES.md). When the person committing decides on purpose that a finding may stay (invented data that only looks real, an image someone has looked at, or real data its owner agreed to publish), add a line to `data-allow.txt` with the reason. Never skip the check with `git commit --no-verify`.

## Verification harness

Automated regression checks for the page mockups in `mockups/`. Every check maps to a defect class found in user research, the html_feedback issue queues, or rendering audits — the script prints the research basis next to any failure.

### Run

```
pip install playwright
playwright install chromium
python3 mockups/checks/verify-mockups.py
```

Exit code 0 means all checks pass.

### What it checks

**Reflow / overflow** — no horizontal scrollable overflow on either mockup at 320 / 390 / 768 / 1440px. Covers WCAG 1.4.10 (400% zoom) and the middle-click-autoscroll bug class (any horizontal overflow breaks vertical autoscroll in Firefox — five independent html_feedback filings).

**ARIA hygiene** — no `role="radio"` without arrow-key support; switchers use `aria-pressed`; abstract-page type sizes are rem so browser font-size overrides propagate.

**Progressive enhancement (no-JS)** — with JavaScript disabled: all authors render, the search control degrades to a link, and reader footnotes are readable inline. Scripts add conveniences; they never carry content.

**Reader interactions** — TOC dropdown titles contain no raw TeX (MathML annotation leakage); citation chips are aurally compact at rest and carry contextual accessible names ("Reference 12: …"); the figure lightbox opens, paints (transformed-`<svg>` rasterization regression), keeps its zoom after pointer release, and closes on Esc.

### When to extend

Add a check whenever a fix lands for a reproducible defect — the check is what stops the bug class from regenerating. Keep each check annotated with its research basis so future maintainers know what breaks for whom if it fails.

Known gaps (manual testing still required): real screen-reader passes (NVDA/JAWS/VoiceOver), Windows High Contrast Mode, `prefers-reduced-motion` behavior, touch gestures on real devices, iOS Safari.
