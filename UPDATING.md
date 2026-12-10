# Following updates to the upstream template

dbt Labs updates the Meetup template from time to time (for example, a page for the 2027 State of Analytics
Survey was added, and it will be removed when the survey closes). To follow an update:

1. Download the latest template from Google Slides as .pptx (File → Download → Microsoft PowerPoint).
2. Re-extract the images and the page list:

   ```sh
   pnpm assets ~/Downloads/<template>.pptx
   git diff tools/template-manifest.txt
   ```

   The script resolves images by layout name and page text, so most updates need nothing else.
   `WARNING: not found: ...` means a page or layout used by this repo was removed or renamed.
3. Read the diff of `tools/template-manifest.txt`:

   | Diff | Action |
   |---|---|
   | Only image hashes changed (new QR code, refreshed badge) | Nothing more. The new images are already in place. |
   | A page was added (e.g. a campaign page) | Add the same page to `slides.md` at the same position, using an existing layout. If it is meant to be shown at every meetup, also add it to `example-event.md`. If it needs a new image, add a `save(...)` line to `tools/extract_assets.py`. |
   | A page was removed | Remove it from `slides.md` and `example-event.md` (and its `save(...)` line). |
   | A layout name changed or a new layout appeared | Update/add the layout in `theme/layouts/`. Get positions with the snippet below. |

4. Check the result visually: export the original template pages as PNG/SVG from Google Slides
   (File → Download → SVG/PNG, one page at a time), save them as `<page number>.png` in one folder, and run

   ```sh
   tools/compare.sh <folder> /tmp/compare.html   # then open /tmp/compare.html
   ```

   Left = original, right = this theme. Pages without a reference image are shown on the right only.
5. Commit `slides.md`, `example-event.md`, `theme/`, `tools/` and `tools/template-manifest.txt` (images are git-ignored).

## Getting positions of a new layout

Positions in the .pptx are in EMU; 1 px on the 960x540 canvas = 9525 EMU.

```sh
unzip -p template.pptx ppt/slideLayouts/slideLayoutN.xml \
  | grep -o '<a:off x="[0-9]*" y="[0-9]*"/><a:ext cx="[0-9]*" cy="[0-9]*"/>'
```

Text sizes are in 1/100 pt (`sz="1200"` = 12pt = 16px).
