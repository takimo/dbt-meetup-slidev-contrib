# Layout reference

All 18 layouts with markdown syntax and output. See the layout table in [CLAUDE.md](../CLAUDE.md) for
slot and frontmatter details.

---

## cover

Event or talk cover page.

```yaml
---
layout: cover
---

# Presentation Title Goes Here

::subtitle::

By Presenter Name or supporting subhead
```

![cover](layouts/cover.png)

---

## section

Section divider. Title only.

```yaml
---
layout: section
---

# New Section Title
```

![section](layouts/section.png)

---

## plan

General-purpose content slide. `variant: 1–4` changes the position of the orange square decoration.
Add a QR code with `qr:`. Use `### Heading` for the orange subheading.

```yaml
---
layout: plan
variant: 1
---

# Short impactful headline here

::body::

### The Plan

- Short supporting copy here
- Can be bullet points or short sentences
```

![plan](layouts/plan.png)

---

## default

Flexible content slide. Supports a `::callout::` orange box and size props (`titleWidth`, `bodyTop`, `bodyWidth`).

```yaml
---
layout: default
---

# Slide title here

::body::

Body text goes here.

::callout::

Callout box text
```

![default](layouts/default.png)

---

## speaker

Single speaker introduction. `photo` is optional — leave it out to hide the placeholder.

```yaml
---
layout: speaker
name: Speaker Name
role: Speaker Title, Company Name
photo: /images/speaker.jpg
---

Extra text here if needed
```

![speaker](layouts/speaker.png)

---

## speakers

Two or three speakers side by side.

```yaml
---
layout: speakers
speakers:
  - { name: Speaker Name, role: "Title, Company", photo: /images/speaker-a.jpg }
  - { name: Speaker Name, role: "Title, Company", photo: /images/speaker-b.jpg }
---
```

![speakers](layouts/speakers.png)

---

## facts

Headline statement with an orange supporting panel.

```yaml
---
layout: facts
---

# Title goes here with some facts

::subtitle::

Copy to support the statement above.

::body::

- Bullet point here
- Bullet point here
- Bullet point here
```

![facts](layouts/facts.png)

---

## quote

Pull quote slide.

```yaml
---
layout: quote
---

# "Quote from someone that knows what they are talking about."

::author::

— First Lastname
```

![quote](layouts/quote.png)

---

## image-right

Text on the left, image on the right.

```yaml
---
layout: image-right
image: /images/photo.jpg
---

# Headline here

::body::

Supporting copy here.
```

![image-right](layouts/image-right.png)

---

## image-left

Image on the left, text on the right.

```yaml
---
layout: image-left
---

# Short headline here

::body::

Supporting copy here
```

![image-left](layouts/image-left.png)

---

## image-full-right

Large image taking the right half, text on the left.

```yaml
---
layout: image-full-right
image: /images/photo.jpg
---

# Slide title here

::subtitle::

Supporting subhead if needed

::body::

Body text here.
```

![image-full-right](layouts/image-full-right.png)

---

## image-caption

Full-width image with a title and caption.

```yaml
---
layout: image-caption
image: /images/photo.jpg
---

# Slide Title

::body::

<small>Caption text here.</small>
```

![image-caption](layouts/image-caption.png)

---

## three-columns

Three equal columns, each with an optional icon and heading.

```yaml
---
layout: three-columns
icons: [/images/icon-a.png, /images/icon-b.png, /images/icon-c.png]
---

# Headline about three things

::col1::

#### Heading One

Column text here.

::col2::

#### Heading Two

Column text here.

::col3::

#### Heading Three

Column text here.
```

![three-columns](layouts/three-columns.png)

---

## three-text

Three equal text columns with a shared title and subtitle.

```yaml
---
layout: three-text
---

# Slide title here

::subtitle::

Supporting subhead here

::col1::

<small>Column one text.</small>

::col2::

<small>Column two text.</small>

::col3::

<small>Column three text.</small>
```

![three-text](layouts/three-text.png)

---

## two-text

Two equal text columns with a shared title and subtitle.

```yaml
---
layout: two-text
---

# Slide title here

::subtitle::

Supporting subhead here

::left::

<small>Left column text.</small>

::right::

<small>Right column text.</small>
```

![two-text](layouts/two-text.png)

---

## notice

Organizer notice shown before the deck starts.

```yaml
---
layout: notice
---

# Please make a copy of this template before editing

::note::

Additional note here.
```

![notice](layouts/notice.png)

---

## thanks

Closing slide.

```yaml
---
layout: thanks
---

# Thanks!

::subtitle::

getdbt.com
```

![thanks](layouts/thanks.png)

---

## iconography

Full grid of icons extracted from the template. Add `labels: true` to show icon IDs for use
with `<DbtIcon id="r01-c05" />`.

```yaml
---
layout: iconography
labels: true
---

# Iconography
```

![iconography](layouts/iconography.png)
