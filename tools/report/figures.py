"""Report figures: the overview of a probe, and the evidence of a product's typical display problems.

    python3 -m tools.report.figures results/2026-12-05 C07-05 C14-01 ...   # PNGs into results/<round>/report-figures/
    python3 -m tools.report.figures results/2026-12-05 --all [--lang en]   # every probe
    python3 -m tools.report.figures results/2026-12-05 --evidence          # evidence-<product>.png for every product

An overview puts Word's reference page beside every product's page, labelled with each display verdict. An evidence
figure pairs Word's page with one product's page on the probes where that product is furthest from Word.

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
# Probes shown for each product in the report's product notes, matching what each note says.
EVIDENCE = {
    "wps": ["C07-09", "C09-03", "C12-01", "C11-02"],
    "kdocs": ["C01-03", "C01-12", "C08-03", "C08-08"],
    "classic": ["C01-09", "C05-04", "C08-05", "C08-12"],
    "libreoffice": ["C10-02", "C10-03", "C11-01", "C02-09"],
    "mroffice": ["C04-06", "C08-08", "C06-05", "C11-02"],
    "wordcraft": ["C02-05", "C02-09", "C04-06", "C09-02"],
    "genoffice": ["C13-04", "C09-02", "C08-05", "C08-08"],
    "onlyoffice": ["C01-03", "C02-01", "C01-09", "C14-01"],
    "euro-office": ["C01-03", "C02-01", "C01-09", "C14-01"],
    "docx-editor": ["C14-01", "C13-01", "C08-08", "C01-09"],
    "officecli": ["C06-04", "C11-01", "C05-04", "C09-03"],
    "univer": ["C13-04", "C04-06", "C05-05", "C09-02"],
    "jitword": ["C09-01", "C06-05", "C11-01", "C05-04"],
}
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
    if not names:
        return None
    # Some web editors were judged from screenshots of their own UI where their PDF export paginates differently.
    folder = rnd.results / (product.folder or product.id) / cat.name
    if product_id == "wps" and probe.category == "C13":
        return find(folder / "ui", names[0]) or find(folder / "pages", names[0])
    return find(folder / "pages", names[0]) or find(folder / "ui", names[0])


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


def problems(rnd: Round, product_id: str, limit: int) -> list[Probe]:
    """The probes where a product's display is furthest from Word, most used features first.

    The report's picks in EVIDENCE come first, then errors and missing content before deviations, higher-weight probes
    first. Page-level probes are left out of the automatic picks, since their problem rarely shows on one page.

    @param rnd Round.
    @param product_id Product.
    @param limit Most probes to return.
    @returns Probes that have a screenshot of the product.
    """
    order = {"错误": 0, "缺失": 0, "偏差": 1}
    verdict = lambda p: (p.display.get(product_id) or {}).get("显示")
    picked = [rnd.probe(i) for i in EVIDENCE.get(product_id, [])]
    rest = [p for p in rnd.probes if verdict(p) in order and p.category not in WHOLE_PAGE and p not in picked]
    rest.sort(key=lambda p: (order[verdict(p)], -p.weight, p.id))
    found = [p for p in picked + rest if verdict(p) in order and first_page(rnd, p, product_id)]
    return found[:limit]


def evidence(rnd: Round, product_id: str, lang: str = "zh", limit: int = 4) -> Image.Image | None:
    """Word's page beside one product's page on its typical display problems, two pairs per row.

    @param rnd Round.
    @param product_id Product.
    @param lang zh or en, for the labels.
    @param limit Most probes to show.
    @returns RGB image, or None when the product has no problem with a screenshot.
    """
    word = lang == "zh" and (lambda t: t) or (lambda t: EN.get(t, t))
    product = next(p for p in PRODUCTS if p.id == product_id)
    chosen = problems(rnd, product_id, limit)
    if not chosen:
        return None
    from tools.site.i18n import lang as current_lang, set_lang, tr
    before = current_lang()
    set_lang(lang)
    font, small = ImageFont.truetype(FONT, 26), ImageFont.truetype(FONT, 22)
    pair_w, per_row = 2 * TILE + GAP // 2, 2
    cells = []
    for probe in chosen:
        crop = probe.category not in WHOLE_PAGE
        ref, own = first_page(rnd, probe, None), first_page(rnd, probe, product_id)
        ratio = 0.6
        if ref:
            with Image.open(ref) as im:
                im = trim(im.convert("RGB")) if crop else im
                ratio = min(1.42, max(0.32, im.height / im.width))
        cells.append((probe, crop, ref, own, round(TILE * ratio)))
    rows = [cells[i:i + per_row] for i in range(0, len(cells), per_row)]
    heights = [LABEL + 34 + max(c[4] for c in row) for row in rows]
    canvas = Image.new("RGB", (per_row * pair_w + (per_row - 1) * GAP * 2, sum(heights) + GAP * 2 * (len(rows) - 1)), "white")
    draw = ImageDraw.Draw(canvas)
    y = 0
    for row, h in zip(rows, heights):
        for i, (probe, crop, ref, own, tile_h) in enumerate(row):
            x = i * (pair_w + GAP * 2)
            verdict = probe.display[product_id]["显示"]
            title = f"{probe.id} {tr(probe.name) if lang == 'en' else probe.name}"
            draw.text((x + 2, y + 4), title, font=font, fill=INK)
            draw.text((x + 2 + draw.textlength(title, font=font) + 16, y + 4), word(verdict), font=font,
                      fill=TONES.get(verdict, MUTED))
            for j, (name, src) in enumerate(((word("Word（参考）"), ref), (word(product.name), own))):
                tx = x + j * (TILE + GAP // 2)
                draw.text((tx + 2, y + LABEL + 2), name, font=small, fill=MUTED)
                canvas.paste(tile(src, crop, tile_h), (tx, y + LABEL + 34))
        y += h + GAP * 2
    set_lang(before)
    return canvas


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
    suffix = "" if lang == "zh" else "." + lang
    if "--evidence" in args:
        for product in PRODUCTS:
            im = evidence(rnd, product.id, lang)
            if im:
                im.save(out / f"evidence-{product.id}{suffix}.png", optimize=True)
                print(product.id, [p.id for p in problems(rnd, product.id, 4)])
        return
    for probe_id in ids:
        overview(rnd, rnd.probe(probe_id), lang).save(out / f"{probe_id}{suffix}.png", optimize=True)
        print(probe_id)


if __name__ == "__main__":
    main()
