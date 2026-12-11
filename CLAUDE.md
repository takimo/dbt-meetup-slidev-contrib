# dbt Meetup slides (unofficial Slidev recreation)

Always respond in English in this repository.

Slidev theme that recreates the dbt Community Meetup presentation template, so that meetup decks can be
written as Markdown and created/edited by AI agents such as Claude Code.

**This is not an official dbt Labs asset.** Never describe it as official, and never add dbt Labs
logos/images to git: they are extracted locally from the organizer's own copy of the template
(`pnpm assets <template.pptx>`, see README).

## Files

| Path | What |
|---|---|
| `slides.md` | Every page of the original template, in the same order. Reference for copying pages. Do not use it as an event deck. |
| `example-event.md` | A minimal event deck. Start new decks from this. |
| `theme/layouts/*.vue` | One layout per page type (table below). |
| `theme/styles/dbt.css` | Colors, fonts and text styles. |
| `tools/extract_assets.py` | Extracts images from the .pptx template and writes `tools/template-manifest.txt`. |
| `UPDATING.md` | What to do when dbt Labs updates the template. |

## Creating a deck for a new meetup

1. Copy `example-event.md` to `<yyyy-mm>-<city>.md` **at the repository root** (the `public/` folder is shared only
   by decks at the root).
2. Keep the opening pages in this order unless the organizer says otherwise:
   Community Slack (with `#local-<city>`), any campaign page currently in the template (e.g. State of Analytics Survey),
   cover, agenda, speakers, talks, feedback QR, Thanks.
   Check `tools/template-manifest.txt` for the campaign pages currently in the upstream template.
3. Put speaker photos and event images in `public/images/` and reference them as `/images/<file>`.
4. Preview with `pnpm slidev <file>.md`, export with `pnpm slidev export <file>.md --output dist/<file>.pdf`.
5. Look at the exported pages (PNG export: `--format png --output dist/<name>`) before reporting that the deck is done.
   Text that does not fit is the most common problem: shorten the text first, then use the size props.

## Layouts

Coordinates are px on a 960x540 canvas. Title = default slot (`# ...`). Other areas are named slots (`::body::`).

| layout | template page | slots / frontmatter |
|---|---|---|
| `notice` | 1 (organizer notice) | `# title`, `::note::` |
| `plan` | 2, 3, 5–8, 21, 26 | `# title`, `::body::` (use `### Heading` for the orange heading). `variant: 1-4` = position of the orange squares. `qr: /qr/x.png`, `qrRounded`, `titleTop`, `titleWidth`, `bodyTop`, `bodyWidth` |
| `cover` | 4 | `# title`, `::subtitle::` |
| `three-columns` | 9 | `# title`, `::col1::`–`::col3::` (`#### heading` + text), `icons: [path or icon id ×3]` |
| `speaker` | 10 | frontmatter `name`, `role`, `photo`; default slot = extra text |
| `speakers` | 11 (2 people), 12 (3 people) | frontmatter `speakers: [{ name, role, photo }]` |
| `image-caption` | 13 | `# title`, `::body::`, `image` |
| `three-text` | 14 | `# title`, `::subtitle::`, `::col1::`–`::col3::` |
| `two-text` | 15 | `# title`, `::subtitle::`, `::left::`, `::right::` |
| `image-full-right` | 16 | `# title`, `::subtitle::`, `::body::`, `image` |
| `default` | 17, 18, 20 | `# title`, `::body::`, `::callout::` (orange box). `titleWidth`, `bodyTop`, `bodyWidth` |
| `section` | 19 | `# title` |
| `image-left` | 22 | `# title`, `::body::`, `image` |
| `quote` | 23 | `# "quote"`, `::author::` |
| `image-right` | 24 | `# title`, `::body::`, `image` |
| `facts` | 25 | `# title`, `::subtitle::`, `::body::` (orange panel) |
| `thanks` | 27 | `# title`, `::subtitle::` |
| `iconography` | 28 | `# title`; `labels: true` shows icon ids |

Text helpers: `<small>` = 10pt body text, `<span class="hl">` = white highlighter used for copy-paste values,
`<DbtIcon id="r01-c05" :size="38" />` = icon from the Iconography page (row/column; open the `iconography` page with
`labels: true` to find ids). Empty `photo`/`image` renders nothing, like an empty placeholder in Google Slides.

## Rules

- Keep the template's look: do not add new colors, fonts or decorations. Orange is `var(--dbt-orange)` (#FE6703).
- Layout changes go to `theme/`, never as inline CSS repeated across pages.
- After changing `theme/`, re-export `slides.md` and compare it with the original template (`tools/compare.sh`).
