"""Side-by-side page sheets: Word reference against each product.

python3 tools/report/compare.py <results-dir> <doc-stem> <out.png> [product ...]

<results-dir>/<product>/<doc-stem>/pages/pNN.png are produced by tools/render;
the Word reference is rasterized from documents/reference/word/<doc-stem>.pdf.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
CELL = 420
FONT = ImageFont.truetype("/System/Library/Fonts/Hiragino Sans GB.ttc", 22)


def reference_pages(stem: str) -> list[Image.Image]:
    """Rasterize the Word reference PDF.

    @param stem Document file stem.
    @returns One image per page.
    """
    doc = pdfium.PdfDocument(ROOT / "documents/reference/word" / f"{stem}.pdf")
    return [p.render(scale=1.5).to_pil().convert("RGB") for p in doc]


def product_pages(results: Path, product: str, stem: str) -> list[Image.Image]:
    """Load a product's rendered pages.

    @param results Results directory.
    @param product Product folder name.
    @param stem Document file stem.
    @returns One image per page, empty when the product failed.
    """
    folder = results / product / stem / "pages"
    return [Image.open(p).convert("RGB") for p in sorted(folder.glob("p*.png"))] if folder.exists() else []


def fit(img: Image.Image | None) -> Image.Image:
    """Scale a page into a square cell, or draw an empty cell.

    @param img Page image or None.
    @returns Cell image.
    """
    cell = Image.new("RGB", (CELL, CELL), (235, 235, 235))
    if img is not None:
        img = img.copy()
        img.thumbnail((CELL - 8, CELL - 8))
        cell.paste(img, ((CELL - img.width) // 2, (CELL - img.height) // 2))
    return cell


def main() -> None:
    """Write the comparison sheet: one column per source, one row per page."""
    results, stem, out, *products = sys.argv[1:]
    columns = [("Word 参考", reference_pages(stem))] + [(p, product_pages(Path(results), p, stem)) for p in products]
    rows = max(len(pages) for _, pages in columns)
    sheet = Image.new("RGB", (CELL * len(columns), 40 + CELL * rows), "white")
    draw = ImageDraw.Draw(sheet)
    for c, (name, pages) in enumerate(columns):
        draw.text((c * CELL + 10, 8), f"{name}（{len(pages)} 页）", fill="black", font=FONT)
        for r in range(rows):
            sheet.paste(fit(pages[r] if r < len(pages) else None), (c * CELL, 40 + r * CELL))
    sheet.save(out)


if __name__ == "__main__":
    main()
