"""Overview figure of one probe: Word's reference page beside every product's page, labelled with each display verdict.

    python3 -m tools.report.figures results/2026-12-05 C07-05 C14-01 ...   # PNGs into results/<round>/report-figures/
    python3 -m tools.report.figures results/2026-12-05 --all [--lang en]   # every probe

The site build calls ``overview`` for every probe, so the probe pages and the report draw from the same code.
Products appear in total-score order; a product without a page for the probe gets an empty tile marked as not tested.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from tools.site.data import PRODUCTS, Probe, Round, load, pages
from tools.site.images import WHOLE_PAGE, find, trim

FONT = "/System/Library/Fonts/Hiragino Sans GB.ttc"
COLUMNS, TILE, GAP, LABEL = 5, 520, 16, 46
INK, MUTED, LINE = (23, 27, 38), (102, 110, 128), (214, 218, 226)
TONES = {"正确": (31, 122, 77), "偏差": (138, 90, 0), "错误": (180, 35, 24), "缺失": (180, 35, 24)}
EN = {"正确": "Correct", "偏差": "Deviation", "错误": "Wrong", "缺失": "Missing", "待复核": "Pending review",
      "未测": "Not tested", "WPS 桌面版": "WPS Office (desktop)", "WPS 网页版": "WPS Office (web)", "Word（参考）": "Word (reference)"}


def ranked(rnd: Round) -> list:
    """Products in total-score order.

    @param rnd Round.
    @returns Products.
    """
    s = rnd.scores["products"]
    return sorted(PRODUCTS, key=lambda p: (-(s.get(p.id, {}).get("总分") or 0), -(s.get(p.id, {}).get("显示") or 0)))


def first_page(rnd: Round, probe: Probe, product_id: str | None) -> Path | None:
    """Screenshot of the first page holding a probe.

    @param rnd Round.
    @param probe Probe.
    @param product_id Product, or None for Word.
    @returns Image path, or None when there is none.
    """
    cat = next((d for d in (rnd.results / "word").iterdir() if d.name.startswith(probe.category)), None)
    if cat is None:
        return None
    if product_id is None:
        return find(cat / "pages", probe.word_pages[0]) if probe.word_pages else None
    product = next(p for p in PRODUCTS if p.id == product_id)
    row = probe.display.get(product_id)
    names = pages(row["页码"]) if row else []
    return find(rnd.results / (product.folder or product.id) / cat.name / "pages", names[0]) if names else None


def tile(src: Path | None, crop: bool, height: int) -> Image.Image:
    """A page scaled into a tile of the given height, framed in light grey.

    @param src Page image, or None for an empty tile.
    @param crop Cut blank margins first.
    @param height Tile height.
    @returns Tile image.
    """
    out = Image.new("RGB", (TILE, height), "white")
    if src:
        with Image.open(src) as im:
            im = im.convert("RGB")
            im = trim(im) if crop else im
            im.thumbnail((TILE - 2, height - 2), Image.LANCZOS)
            out.paste(im, ((TILE - im.width) // 2, (height - im.height) // 2))
    ImageDraw.Draw(out).rectangle((0, 0, TILE - 1, height - 1), outline=LINE)
    return out


def overview(rnd: Round, probe: Probe, lang: str = "zh") -> Image.Image:
    """The overview figure of a probe.

    @param rnd Round.
    @param probe Probe.
    @param lang zh or en, for the labels.
    @returns RGB image.
    """
    word = lang == "zh" and (lambda t: t) or (lambda t: EN.get(t, t))
    crop = probe.category not in WHOLE_PAGE
    # Tile height follows Word's trimmed page so every tile shares one shape.
    ref = first_page(rnd, probe, None)
    ratio = 0.6
    if ref:
        with Image.open(ref) as im:
            im = trim(im.convert("RGB")) if crop else im
            ratio = min(1.42, max(0.32, im.height / im.width))
    height = round(TILE * ratio)
    entries = [(word("Word（参考）"), "", ref)]
    for product in ranked(rnd):
        verdict = (probe.display.get(product.id) or {}).get("显示", "") or "未测"
        entries.append((word(product.name), verdict, first_page(rnd, probe, product.id)))
    rows = -(-len(entries) // COLUMNS)
    canvas = Image.new("RGB", (COLUMNS * TILE + (COLUMNS - 1) * GAP, rows * (LABEL + height + GAP)), "white")
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(FONT, 26)
    for i, (name, verdict, src) in enumerate(entries):
        x = (i % COLUMNS) * (TILE + GAP)
        y = (i // COLUMNS) * (LABEL + height + GAP)
        draw.text((x + 2, y + 6), name, font=font, fill=INK)
        if verdict:
            draw.text((x + 2 + draw.textlength(name, font=font) + 16, y + 6), word(verdict), font=font,
                      fill=TONES.get(verdict, MUTED))
        canvas.paste(tile(src, crop, height), (x, y + LABEL))
    return canvas


def main() -> None:
    """Write overview PNGs for the probes named on the command line."""
    args = sys.argv[1:]
    lang = args[args.index("--lang") + 1] if "--lang" in args else "zh"
    rnd = load(Path(args[0]).resolve())
    ids = [p.id for p in rnd.probes] if "--all" in args else [a for a in args[1:] if a[:1] == "C" and "-" in a]
    out = rnd.results / "report-figures"
    out.mkdir(exist_ok=True)
    for probe_id in ids:
        overview(rnd, rnd.probe(probe_id), lang).save(out / f"{probe_id}{'' if lang == 'zh' else '.' + lang}.png", optimize=True)
        print(probe_id)


if __name__ == "__main__":
    main()
