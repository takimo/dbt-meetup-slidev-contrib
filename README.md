# dbt Meetup slides — unofficial Slidev theme

> **Unofficial.** This is a personal side project by a dbt Meetup organizer. Not made, endorsed or
> maintained by dbt Labs. The design belongs to dbt Labs' Community Meetup presentation template;
> this repository only re-implements its layouts as a [Slidev](https://sli.dev) theme.

The official template is great and keeps getting better. Building a deck for each event still takes
manual work, especially when the template is updated. This theme turns it into Markdown so organizers —
or an AI agent like Claude Code — can create and update event decks in minutes.

![Demo: creating a meetup deck with Claude Code](docs/demo.gif)

## Quick start

Requires Node.js ≥ 22, pnpm, and [uv](https://docs.astral.sh/uv/).

```sh
git clone https://github.com/takimo/dbt-meetup-slidev-contrib
cd dbt-meetup-slidev-contrib
pnpm install
pnpm assets https://docs.google.com/presentation/d/12Ieg_lSfT9F8__KtEExUHTmsaFR-FJD9UjCQykoHYcc/edit
pnpm dev
```

`pnpm assets` downloads the official template and extracts dbt images locally. No dbt assets are stored
in this repository (`theme/assets/`, `public/qr/`, `public/images/` are git-ignored).

## Use with Claude Code

After setup, open this folder in Claude Code and run:

```
/new-meetup Tokyo 2027-01-20
```

Or paste this into the chat:

```
Read CLAUDE.md in this repository and create a deck for the following event:
Event name: dbt Meetup Tokyo #12
Date: January 20, 2027
Speakers: ...
```

[CLAUDE.md](CLAUDE.md) lists all 18 layouts and how they map to the original template pages.

## Layouts

18 layouts cover every page of the official template. → [Full reference](docs/layouts.md)

**cover**

```yaml
---
layout: cover
---

# Presentation Title Goes Here

::subtitle::

By Presenter Name or supporting subhead
```

![cover](docs/layouts/cover.png)

**speaker**

```yaml
---
layout: speaker
name: Speaker Name
role: Speaker Title, Company Name
photo: /images/speaker-placeholder.png
---

Extra text here if needed
```

![speaker](docs/layouts/speaker.png)

**facts**

```yaml
---
layout: facts
---

# Title goes here with some facts

::subtitle::

Copy to support the statement above.

::body::

Add bullet points or short sentences here to support the headline and subhead

- Bullet point here
- Bullet point here
- Bullet point here
```

![facts](docs/layouts/facts.png)

## Make a deck

```sh
cp example-event.md 2027-01-tokyo.md
# edit 2027-01-tokyo.md
pnpm slidev 2027-01-tokyo.md
pnpm slidev export 2027-01-tokyo.md --output dist/2027-01-tokyo.pdf
```

## What is reproduced

All 28 pages of the template as of December 2026, as 18 layouts (see the layout table in [CLAUDE.md](CLAUDE.md)).

Known differences:

- Fonts are loaded from Google Fonts (Poppins, IBM Plex Mono); line breaks can differ slightly from Google Slides.
- The organizer note on the "Before you leave…" page and the State of Analytics Survey instructions are kept as presenter notes instead of text on the page.
- Icons are named by grid position (`icon-r01-c01` …) since the template has no icon names.

## License

The code in this repository (layouts, styles, scripts) is MIT licensed.
dbt, the dbt logo and the Community Meetups badge are trademarks of dbt Labs, Inc. and are **not** covered
by this license; they are not included in this repository.
