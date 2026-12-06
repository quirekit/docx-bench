"""Build a side-by-side figure of one probe page across products.

python3 tools/report/figure.py <results-dir> <probe> <out.png> [crop-fraction]

The Word reference page comes first, then every product with a verdict for the probe, in score order. The page
number of each product comes from the 页码 column of verdicts/<category>.csv; the Word page is the one Classic
uses, because Classic keeps Word's page breaks on the probe documents. Each tile is the top part of the page
(crop-fraction of its height, default 0.5) scaled to a common width, with the product name above it.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Folders whose pages back a product's display verdict when they differ from the product id.
PAGE_DIRS = {"onlyoffice": "onlyoffice-web"}
NAMES = {"kdocs": "WPS 网页版", "wps": "WPS 桌面版", "onlyoffice": "ONLYOFFICE", "libreoffice": "LibreOffice",
         "classic": "QuireKit Classic", "docx-editor": "docx-editor", "wordcraft": "WordCraft", "mroffice": "MROffice",
         "genoffice": "GenOffice", "euro-office": "Euro-Office", "univer": "Univer", "officecli": "OfficeCLI",
         "jitword": "JitWord"}
ORDER = ["wps", "kdocs", "classic", "libreoffice", "onlyoffice", "euro-office", "mroffice", "wordcraft", "genoffice",
         "docx-editor", "officecli", "univer", "jitword"]
TILE = 520
FONT = ImageFont.truetype("/System/Library/Fonts/Hiragino Sans GB.ttc", 26)


def tile(path: Path, label: str, verdict: str, crop: float) -> Image.Image:
    """Render one labelled tile.

    @param path Page screenshot.
    @param label Product name.
    @param verdict Display verdict shown beside the name.
    @param crop Share of the page height to keep, from the top.
    @returns The tile image.
    """
    page = Image.open(path).convert("RGB")
    page = page.crop((0, 0, page.width, int(page.height * crop)))
    page = page.resize((TILE, int(page.height * TILE / page.width)))
    out = Image.new("RGB", (TILE, page.height + 44), "white")
    ImageDraw.Draw(out).text((6, 6), f"{label}  {verdict}".strip(), fill=(30, 30, 30), font=FONT)
    out.paste(page, (0, 44))
    ImageDraw.Draw(out).rectangle((0, 44, TILE - 1, out.height - 1), outline=(200, 200, 200))
    return out


def main() -> None:
    """Write the figure for one probe."""
    results, probe, target, *rest = sys.argv[1:]
    crop = float(rest[0]) if rest else 0.5
    root = Path(results)
    sheet = root / "verdicts" / f"{probe[:3]}.csv"
    rows = {r["产品"]: r for r in csv.DictReader(sheet.open(encoding="utf-8-sig")) if r["探针"] == probe}
    doc = next(d for d in (root / "word").iterdir() if d.name.startswith(probe[:3]))
    tiles = [tile(doc / "pages" / f"{rows['classic']['页码']}.png", "Word（参考）", "", crop)]
    for product in ORDER:
        row = rows.get(product)
        if not row or not row["页码"]:
            continue
        page = root / PAGE_DIRS.get(product, product) / doc.name / "pages" / f"{row['页码']}.png"
        if page.exists():
            tiles.append(tile(page, NAMES[product], row["显示"], crop))
    cols = 5
    height = max(t.height for t in tiles)
    grid = Image.new("RGB", (cols * (TILE + 16), -(-len(tiles) // cols) * (height + 16)), "white")
    for i, t in enumerate(tiles):
        grid.paste(t, ((i % cols) * (TILE + 16), (i // cols) * (height + 16)))
    grid.save(target, optimize=True)
    print(target, len(tiles))


if __name__ == "__main__":
    main()
