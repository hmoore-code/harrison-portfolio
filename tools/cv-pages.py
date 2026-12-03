"""Prepares Harrison's CV for the CV pop-up.

Usage (needs PyMuPDF: pip install pymupdf):

    python3 tools/cv-pages.py "path/to/CV.pdf"

It writes, replacing any earlier CV:
  assets/pdfs/harrison-moore-cv.pdf   the PDF itself, for the Download button
  assets/images/cv-page-<n>.png       a sharp picture of each page, shown in the pop-up
  assets/cv/cv-pages.json             each page's text (read out by screen readers) and
                                      where its links sit, so they stay clickable on the pictures

Run it whenever the CV changes, then build, check and push. The file names in copy.md (## CV) and
the component (src/components/CvDialog.astro) don't need to change.
"""

import json
import re
import shutil
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF_OUT = ROOT / "assets/pdfs/harrison-moore-cv.pdf"
IMAGES = ROOT / "assets/images"
JSON_OUT = ROOT / "assets/cv/cv-pages.json"
SCALE = 3  # 3x the PDF's own size: sharp on high-resolution phones, even zoomed in.
# Blocks starting left of this (in PDF points) are the left column; the rest are the right column.
COLUMN_SPLIT = 150


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("\u200b", "")).strip()


def paragraphs(block_text: str) -> list[str]:
    """Splits a block into paragraphs: a new one at each bullet and at each ALL-CAPS heading."""
    out: list[list[str]] = [[]]
    for line in block_text.replace("\u200b", "").split("\n"):
        line = line.strip()
        if not line:
            continue
        heading = line.isupper() and len(line) > 2
        if re.match(r"^[●○]", line) or heading:
            out.append([])
        line = re.sub(r"^[●○]\s*", "", line)
        if line:
            out[-1].append(line)
        if heading:
            out.append([])
    return [clean(" ".join(p)) for p in out if p]


def page_text(page: pymupdf.Page) -> list[str]:
    blocks = [b for b in page.get_text("blocks") if b[6] == 0 and clean(b[4])]
    left = sorted((b for b in blocks if b[0] < COLUMN_SPLIT), key=lambda b: b[1])
    right = sorted((b for b in blocks if b[0] >= COLUMN_SPLIT), key=lambda b: b[1])
    return [p for b in left + right for p in paragraphs(b[4])]


def words_in(page: pymupdf.Page, rect: pymupdf.Rect) -> str:
    """The words whose middle sits inside the link's area."""
    words = [w for w in page.get_text("words") if rect.contains(pymupdf.Point((w[0] + w[2]) / 2, (w[1] + w[3]) / 2))]
    return clean(" ".join(w[4] for w in words)).rstrip(",.;:")


def page_links(page: pymupdf.Page) -> list[dict]:
    w, h = page.rect.width, page.rect.height
    links = []
    for link in page.get_links():
        uri = link.get("uri")
        if not uri:
            continue
        r = link["from"]
        links.append(
            {
                "href": uri,
                "text": words_in(page, r) or uri,
                # Percentages of the page, so the clickable areas scale with the picture.
                "left": round(r.x0 / w * 100, 3),
                "top": round(r.y0 / h * 100, 3),
                "width": round(r.width / w * 100, 3),
                "height": round(r.height / h * 100, 3),
            }
        )
    return links


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    source = Path(sys.argv[1]).expanduser()
    doc = pymupdf.open(source)

    for old in IMAGES.glob("cv-page-*.png"):
        old.unlink()
    pages = []
    for page in doc:
        name = f"cv-page-{page.number + 1}.png"
        page.get_pixmap(matrix=pymupdf.Matrix(SCALE, SCALE), alpha=False).save(IMAGES / name)
        pages.append({"image": name, "text": page_text(page), "links": page_links(page)})

    PDF_OUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, PDF_OUT)
    JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
    JSON_OUT.write_text(json.dumps({"pages": pages}, indent=2, ensure_ascii=False) + "\n")
    print(f"{len(pages)} page(s) written from {source.name}")


if __name__ == "__main__":
    main()
