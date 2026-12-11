"""Extract theme images, QR codes and the iconography set from your copy of the dbt Meetup template (.pptx).

Usage:
  pnpm assets path/to/template.pptx
  pnpm assets https://docs.google.com/presentation/d/<ID>/edit
  (= uv run --with pillow tools/extract_assets.py <path-or-url>)

A Google Slides URL is automatically converted to an export URL and downloaded.
Images are resolved by *layout name* and *slide text*, not by media file number, so the script keeps
working when the upstream template is re-exported. It also writes tools/template-manifest.txt
(page list + image hashes, no image data) so that `git diff` shows what changed upstream (see UPDATING.md).
"""
import hashlib
import io
import re
import sys
import tempfile
import urllib.request
import zipfile
from pathlib import Path, PurePosixPath

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
EMU_PER_PX = 9144000 / 960

arg = sys.argv[1] if len(sys.argv) > 1 else ""
_tmp_file = None
if arg.startswith("https://docs.google.com/presentation/"):
    m = re.search(r"/presentation/d/([^/?#]+)", arg)
    if not m:
        sys.exit("ERROR: Could not extract presentation ID from URL")
    export_url = f"https://docs.google.com/presentation/d/{m.group(1)}/export/pptx"
    print(f"Downloading {export_url} …")
    _tmp_file = tempfile.NamedTemporaryFile(suffix=".pptx", delete=False)
    urllib.request.urlretrieve(export_url, _tmp_file.name)
    pptx_path = _tmp_file.name
elif arg:
    pptx_path = arg
else:
    sys.exit("Usage: pnpm assets <path/to/template.pptx | https://docs.google.com/presentation/d/<ID>/...>")

z = zipfile.ZipFile(pptx_path)
warnings: list[str] = []
written: dict[str, str] = {}


def read(path: str) -> str:
    return z.read(path).decode("utf-8")


def rels_of(path: str) -> dict[str, str]:
    p = PurePosixPath(path)
    rel_path = str(p.parent / "_rels" / (p.name + ".rels"))
    x = read(rel_path)
    out = {}
    for tag in re.findall(r"<Relationship [^>]*>", x):
        rid = re.search(r'Id="([^"]+)"', tag).group(1)
        target = re.search(r'Target="([^"]+)"', tag).group(1)
        out[rid] = str(PurePosixPath(p.parent / target)).replace("ppt/slides/../", "ppt/").replace(
            "ppt/slideLayouts/../", "ppt/").replace("ppt/slideMasters/../", "ppt/").replace("ppt/../", "ppt/")
    return out


def pics(path: str) -> list[dict]:
    """Pictures of a slide/layout: media path, position (px), srcRect."""
    x, r = read(path), rels_of(path)
    out = []
    for b in re.findall(r"<p:pic>(.*?)</p:pic>", x, re.S):
        emb = re.search(r'r:embed="(rId\d+)"', b)
        off = re.search(r'<a:off x="(-?\d+)" y="(-?\d+)"/><a:ext cx="(\d+)" cy="(\d+)"', b)
        if not emb or not off:
            continue
        src = re.search(r"<a:srcRect([^>]*)/>", b)
        crop = {k: int(v) for k, v in re.findall(r'(\w)="(-?\d+)"', src.group(1))} if src else {}
        x0, y0, w, h = (round(int(v) / EMU_PER_PX) for v in off.groups())
        out.append({"media": r[emb.group(1)], "x": x0, "y": y0, "w": w, "h": h, "crop": crop})
    return out


def bg_media(path: str) -> str | None:
    m = re.search(r"<p:bg>.*?r:embed=\"(rId\d+)\".*?</p:bg>", read(path), re.S)
    return rels_of(path)[m.group(1)] if m else None


def text_of(path: str) -> str:
    return " / ".join(t for t in (
        "".join(re.findall(r"<a:t>([^<]*)</a:t>", p)) for p in re.findall(r"<a:p>(.*?)</a:p>", read(path), re.S)
    ) if t.strip() and t != "‹#›")


def save(media: str | None, rel_dest: str, what: str) -> None:
    if not media:
        warnings.append(f"not found: {what} -> {rel_dest}")
        return
    dest = ROOT / rel_dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    data = z.read(media)
    dest.write_bytes(data)
    written[rel_dest] = hashlib.sha256(data).hexdigest()[:12]


# ---------- layouts ----------
layouts: dict[str, str] = {}
for name in z.namelist():
    if re.fullmatch(r"ppt/slideLayouts/slideLayout\d+\.xml", name):
        m = re.search(r'<p:cSld name="([^"]*)"', read(name))
        if m:
            layouts[m.group(1)] = name


def layout_pic(layout: str, pred) -> str | None:
    path = layouts.get(layout)
    if not path:
        warnings.append(f"layout missing: {layout}")
        return None
    for p in pics(path):
        if pred(p):
            return p["media"]
    return None


full = lambda p: p["w"] >= 950 and p["h"] >= 530  # noqa: E731
master = next(n for n in z.namelist() if re.fullmatch(r"ppt/slideMasters/slideMaster\d+\.xml", n))
save(bg_media(master), "theme/assets/bg-plain.png", "master background")
save(bg_media(layouts["TITLE_AND_BODY"]), "theme/assets/bg-grid.png", "TITLE_AND_BODY background")
save(layout_pic("TITLE_AND_BODY", full), "theme/assets/grid-overlay.png", "grid overlay")
save(layout_pic("TITLE_AND_BODY", lambda p: 150 < p["w"] < 220), "theme/assets/badge.png", "Community Meetups badge")
save(bg_media(layouts["SECTION_HEADER"]), "theme/assets/bg-section.png", "SECTION_HEADER background")
save(bg_media(layouts["TITLE_1"]), "theme/assets/bg-title.png", "TITLE_1 background")
for n, lname in enumerate(["TITLE_ONLY", "TITLE_ONLY_3", "TITLE_ONLY_3_1", "TITLE_ONLY_3_1_1"], 1):
    save(bg_media(layouts[lname]), f"theme/assets/bg-squares-{n}.png", f"{lname} background")
    overlays = [p["media"] for p in pics(layouts[lname]) if full(p)]
    save(overlays[-1] if overlays else None, f"theme/assets/squares-{n}.png", f"{lname} squares")

# dbt mark: layouts show only the left part of the "dbt Labs" wordmark (srcRect r=...).
logo = next((p for p in pics(layouts["TITLE_AND_BODY"]) if p["w"] < 40 and p["y"] > 480), None)
if logo:
    img = Image.open(io.BytesIO(z.read(logo["media"])))
    w, h = img.size
    right = logo["crop"].get("r", 0) / 100000
    out = ROOT / "theme/assets/dbt-mark.png"
    img.crop((0, 0, round(w * (1 - right)), h)).save(out)
    written["theme/assets/dbt-mark.png"] = hashlib.sha256(out.read_bytes()).hexdigest()[:12]
else:
    warnings.append("not found: dbt mark")

# ---------- slides ----------
pres = read("ppt/presentation.xml")
prels = rels_of("ppt/presentation.xml")
slides = [prels[rid] for rid in re.findall(r'<p:sldId [^>]*r:id="(rId\d+)"', pres)]


def slide_layout(path: str) -> str:
    lp = next(v for v in rels_of(path).values() if "slideLayouts/" in v)
    return re.search(r'<p:cSld name="([^"]*)"', read(lp)).group(1)


def find_slide(pattern: str) -> str | None:
    return next((s for s in slides if re.search(pattern, text_of(s), re.I)), None)


def first_pic(slide: str | None, pred=lambda p: True) -> str | None:
    return next((p["media"] for p in pics(slide) if pred(p)), None) if slide else None


qr = lambda p: p["w"] > 200  # noqa: E731
save(first_pic(slides[0]), "theme/assets/badge-small.png", "badge on the first (notice) page")
save(first_pic(find_slide(r"Community Slack"), qr), "public/qr/community-slack.png", "Community Slack QR")
save(first_pic(find_slide(r"State of Analytics Survey"), qr), "public/qr/state-of-analytics-survey.png",
     "State of Analytics Survey QR (the page is removed when the survey closes)")
save(first_pic(find_slide(r"feedback"), qr), "public/qr/meetup-feedback.png", "post-Meetup feedback QR")
speaker = next((s for s in slides if slide_layout(s) == "TITLE_AND_BODY_1_1_1"), None)
save(first_pic(speaker), "public/images/speaker-placeholder.png", "speaker placeholder photo")
cols = next((s for s in slides if slide_layout(s) == "TITLE_AND_TWO_COLUMNS"), None)
col_pics = sorted(pics(cols), key=lambda p: p["x"]) if cols else []
for p, name in zip(col_pics, ["webinar", "meetups", "office-hours"]):
    save(p["media"], f"public/images/column-{name}.png", f"column icon {name}")

# Iconography page: name icons by grid position (row-major): icon-r01-c01.png ...
icon_slide = find_slide(r"^Iconography$")
icon_dir = ROOT / "theme/assets/icons"
icon_dir.mkdir(parents=True, exist_ok=True)
for old in icon_dir.glob("*.png"):
    old.unlink()
if icon_slide:
    items = pics(icon_slide)
    row_keys = sorted({round(p["y"] / 5) for p in items})
    rows: dict[int, list[dict]] = {}
    for p in items:
        rows.setdefault(row_keys.index(round(p["y"] / 5)), []).append(p)
    for r, row in sorted(rows.items()):
        for c, p in enumerate(sorted(row, key=lambda p: p["x"])):
            save(p["media"], f"theme/assets/icons/icon-r{r + 1:02d}-c{c + 1:02d}.png", "icon")
else:
    warnings.append("not found: Iconography page")

# ---------- manifest (committed; contains no image data) ----------
lines = ["# Generated by tools/extract_assets.py. Commit this file; `git diff` it after re-extracting.", "", "## Pages"]
for i, s in enumerate(slides, 1):
    t = text_of(s)
    lines.append(f"{i:02d}. [{slide_layout(s)}] {t[:110]}{'…' if len(t) > 110 else ''}")
lines += ["", "## Assets (sha256, first 12 chars)"]
lines += [f"{k}  {v}" for k, v in sorted(written.items()) if "/icons/" not in k]
icons = {k: v for k, v in written.items() if "/icons/" in k}
lines.append(f"theme/assets/icons/*  {len(icons)} files, combined "
             + hashlib.sha256("".join(f"{k}{v}" for k, v in sorted(icons.items())).encode()).hexdigest()[:12])
(ROOT / "tools/template-manifest.txt").write_text("\n".join(lines) + "\n")

if _tmp_file:
    Path(_tmp_file.name).unlink(missing_ok=True)

print(f"pages: {len(slides)}, assets: {len(written) - len(icons)}, icons: {len(icons)}")
for w in warnings:
    print("WARNING:", w)
sys.exit(1 if any(w.startswith("layout missing") for w in warnings) else 0)
