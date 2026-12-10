#!/bin/bash
# Export the deck to PNG and build a side-by-side sheet against reference PNGs of the original template.
# Usage: tools/compare.sh <reference_png_dir> <out.html>
#   reference files: ref/<page>.png (page number of the original template)
set -eu
ROOT=$(cd "$(dirname "$0")/.." && pwd)
REF=$1; OUT=$2
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
rm -rf "$ROOT/dist/png"
(cd "$ROOT" && npx slidev export slides.md --format png --output dist/png --executable-path "$CHROME" >/dev/null 2>&1)
{
  echo '<html><body style="margin:0;background:#666;font:14px sans-serif">'
  for f in $(ls "$ROOT/dist/png" | sort -n); do
    n=${f%.png}
    echo "<div style='display:flex;gap:6px;margin:6px'><b style='width:30px;color:#ff0'>$n</b>"
    if [ -f "$REF/$n.png" ]; then echo "<img src='$REF/$n.png' width=480>"; else echo "<div style='width:480px;color:#ccc'>(no reference)</div>"; fi
    echo "<img src='$ROOT/dist/png/$f' width=480></div>"
  done
  echo '</body></html>'
} > "$OUT"
