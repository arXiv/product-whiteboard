# Submission actions: notes for the build

**Status.** Current proposal for Submit.

This mockup shows Submit's nine steps on one page, with each step's actions in the same place at every screen width. [Open the mockup](https://arxiv.github.io/product-whiteboard/mockups/public/submission-actions/index.html).

Build from the design system, not from this page's code. Each design system page has a digest for agents in `docs/spec/` of [arXiv/design-system](https://github.com/arXiv/design-system).

## What this mockup changes

1. **Go Back and Continue close the main column on every step**, below the form, on one row at every screen width.
2. **The sidebar holds help, and no action on the form.** On a narrow screen it wraps below the actions.
3. **Continue is the page's only primary button**, or Submit on the last step. While it waits, the reason is under it.
4. **Every other action sits inside the group it acts on.** Upload is beside the file field. Move up, Move down and Remove end each top-level file's row. Keep all and Download package are in the bar of the files table. Reprocess and the link to the raw log are in the bar of the compiler summary.
5. **Process Files reports its result in one message under the page heading.** View PDF and View HTML stay in place under it in every state.
6. **Confirm has four groups set apart by headings and space**, with the paper in a plain card.

## Views

Each view is a URL parameter. With none, the page shows Upload Files.

| Step | `?view=` | What the views show |
|---|---|---|
| 1 Verify User | `1`, `1-ready` | Before and after the confirmation |
| 2 Agreement | `2`, `2-ready` | Before and after the agreement is accepted |
| 3 License | `3`, `3-ready` | Before and after a license is chosen |
| 4 Category | `4`, `4-ready` | Before and after a category is chosen |
| 5 Upload Files | `5`, `5-uploaded`, `5-error` | Before upload, after upload, and a failed upload |
| 6 Review Files | `6` | After a scan that marked unused files |
| 7 Process Files | `7-running`, `7`, `7-error` | While processing runs, after it succeeds, after it fails |
| 8 Metadata | `8`, `8-ready` | Empty and filled in |
| 9 Confirm | `9`, `9-ready` | Before the PDF is previewed, and ready to submit |

## What to build each part from

| Part | Design system |
|---|---|
| Steps bar, and its pager on a narrow screen | [Navigation: Steps](https://arxiv.github.io/design-system/docs/navigation.html#steps) |
| Main column with a sidebar | [Layouts: Sidebar](https://arxiv.github.io/design-system/docs/layouts.html#sidebar) |
| Go Back and Continue | [Forms: Fields](https://arxiv.github.io/design-system/docs/forms.html#fields), [Buttons: Button groups](https://arxiv.github.io/design-system/docs/buttons.html#button-groups) |
| A button or checkbox that waits, with its reason | [Forms: Validation](https://arxiv.github.io/design-system/docs/forms.html#validation) |
| Account details on Verify User | [Cards: Data cards](https://arxiv.github.io/design-system/docs/cards.html#data-cards) |
| The agreement and the compiler log | [Layouts: Scrolling box](https://arxiv.github.io/design-system/docs/layouts.html#scrolling-box) |
| License options | [Forms: Fields](https://arxiv.github.io/design-system/docs/forms.html#fields) |
| Cross-list categories | [Tags](https://arxiv.github.io/design-system/docs/tags.html) |
| Top-level files | [Forms: Reorderable list](https://arxiv.github.io/design-system/docs/forms.html#reorderable-list) |
| Files table and its bar | [Tables: Bulk actions](https://arxiv.github.io/design-system/docs/tables.html#bulk-actions) |
| The result of processing | [Alerts: Placement](https://arxiv.github.io/design-system/docs/alerts.html#placement), [Work in progress](https://arxiv.github.io/design-system/docs/alerts.html#work-in-progress) |
| The paper on Confirm | [Cards: Basic cards](https://arxiv.github.io/design-system/docs/cards.html#basic-cards), [Papers: A paper in a list](https://arxiv.github.io/design-system/docs/papers.html#a-paper-in-a-list) |

## CSS in `actions.css`

The page takes everything else from the design system's stylesheet.

| Rules | Label | For the build |
|---|---|---|
| `.mock-bar` | Mockup only | Do not copy. It is the switcher between steps and views. |
| `.mock-key-box`, `.mock-key`, `.mock-hl` | Mockup only | Do not copy. They stand in for Submit's own log highlights, which stay in Submit's stylesheet. |
| `.mock-upload` | Not in the design system | The file field and Upload on one row, the option under the row. See the open questions. |

## Not real

- The agreement's text, every file name, the paper and the compiler log are made up. The names are from `mockups/NAMES.md`.
- Submit's own search box for categories stands here as a plain select.
- The script in the page switches views and stands in for the server. It is not written for reuse. The steps bar and the list of top-level files run on the design system's own scripts, `subnav.js` and `reorder-list.js`.
- Two things the script does are part of the design: the agreement's checkbox becomes available once the end of the agreement has been in view, and Submit becomes available once the PDF has been opened and the box is checked.

## Open questions

- **The upload row.** The design system's compact form puts its button on a line of its own in a column narrower than 544px, and the main column beside a sidebar is 530px. The mockup uses its own grid to keep Upload beside the file field.
- **Field widths.** Every field is as wide as its column. The mockup's forms are plain `<form>` elements, so each text field and select carries the design system's `.ds-field--full`. The design system's `.ds-form` makes a field that wide by itself in a column this narrow, but its spacing is set for fields, options and the action row. With a heading, an alert, a box or a list in the form, three gaps differ from the mockup's by 16px. Build these forms as the mockup does, until the design system's `.ds-form` handles such content.
