# dbt Meetup slides — unofficial Slidev theme

> **Unofficial.** This is a personal side project by a dbt Meetup organizer. It is not made, endorsed or
> maintained by dbt Labs. The design belongs to dbt Labs' 2026 Community Meetup presentation template;
> this repository only re-implements its layouts as a [Slidev](https://sli.dev) theme.

The official Meetup template is great, and it keeps getting better (it now ships with an icon set).
Building a deck for each meetup still takes some manual work, though, especially when the template is updated.
This theme turns the template into Markdown so that organizers — or an AI agent such as Claude Code — can create
and update a meetup deck in minutes, and re-sync with the official template when it changes.

| Original template (Google Slides) | This theme (Slidev) |
|---|---|
| Edit pages by hand | `example-event.md` → copy, fill in, export to PDF |
| Re-copy the template when it changes | `pnpm assets <new template.pptx>` + `git diff` (see [UPDATING.md](UPDATING.md)) |

## Setup

Requires Node.js ≥ 22.22, pnpm, [uv](https://docs.astral.sh/uv/) and the official template.

```sh
pnpm install
# Download your copy of the official template: File → Download → Microsoft PowerPoint (.pptx)
pnpm assets ~/Downloads/2026-meetup-template.pptx
pnpm dev                       # all template pages (slides.md)
pnpm slidev example-event.md   # an example meetup deck
```

**No dbt Labs images are stored in this repository.** Logos, backgrounds, icons and QR codes are extracted
locally from the template you already have access to as an organizer (`theme/assets/`, `public/qr/`,
`public/images/` are git-ignored).

## Make a deck for your meetup

```sh
cp example-event.md 2027-01-tokyo.md
pnpm slidev 2027-01-tokyo.md
pnpm slidev export 2027-01-tokyo.md --output dist/2027-01-tokyo.pdf
```

With Claude Code: run `/new-meetup Tokyo 2027-01-20` in this folder. [CLAUDE.md](CLAUDE.md) lists every layout
and how it maps to the pages of the original template.

## What is reproduced

All 28 pages of the template as of December 2026, as 18 layouts (see the table in CLAUDE.md).
Known differences:

- Fonts are loaded from Google Fonts (Poppins, IBM Plex Mono); line breaks can differ slightly from Google Slides.
- The organizer note on the "Before you leave…" page and the State of Analytics Survey instructions are kept as
  presenter notes instead of text on the page.
- Icons are named by their position on the Iconography page (`icon-r01-c01` …), because the template has no icon names.

## License

The code in this repository (layouts, styles, scripts) is MIT licensed.
dbt, the dbt logo and the Community Meetups badge are trademarks of dbt Labs, Inc. and are **not** covered by
this license; they are not included in this repository.
