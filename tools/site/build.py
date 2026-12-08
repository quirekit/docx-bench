"""Build the static report site: python3 -m tools.site.build results/2026-12-05 [out-dir]

Writes the site into out-dir (default site/): overview, report, probe matrix and one page per probe, one page per
product with every deduction, pairwise comparisons, method and fairness pages, data downloads, sitemap, robots and
llms.txt. Screenshots are compressed from results/ into out-dir/img/.
"""
from __future__ import annotations

import csv
import functools
import itertools
import json
import re
import shutil
import sys
from pathlib import Path

from bs4 import BeautifulSoup
from PIL import Image
from pypdf import PdfReader

from tools.report import figures

from . import content
from .data import PRODUCTS, ROOT, Round, load
from .html import SITE_URL, page, prefix, url
from .i18n import L, load_translations, set_lang
from . import images as images_module
from .images import PAGE_WIDTH, SHOT_WIDTH, WHOLE_PAGE, find, webp
from .mdview import to_markdown
from .og import og_image
from .progress import progress_page
from .readme import readme, readme_en
from .views import compare_index, compare_pair, data_page, home, method, probe_index, probe_page, product_index, \
    product_page, report_page



def write(out: Path, path: str, html: str, pages: list[str]) -> None:
    """Write one page and remember it for the sitemap.

    @param out Site directory.
    @param path Page path under the site root, ending in / for a folder page.
    @param html Document.
    @param pages Collected page paths.
    """
    target = out / path / "index.html" if path.endswith("/") or not path else out / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    if target.name == "index.html":
        (target.parent / "index.md").write_text(page_markdown(html), encoding="utf-8")
    pages.append(path)


def page_markdown(html: str) -> str:
    """The Markdown version of a built page.

    @param html Full page HTML.
    @returns Markdown.
    """
    head = BeautifulSoup(html.split("<body>", 1)[0], "html.parser")
    title = head.title.get_text() if head.title else ""
    canonical = head.find("link", rel="canonical")["href"]
    alternates = {link["hreflang"]: link["href"] + "index.md" for link in head.find_all("link", hreflang=True)
                  if link["hreflang"] != "x-default"}
    note = L(f"本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（{SITE_URL}），文字与数据按 CC BY 4.0 许可。",
             f"Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark ({SITE_URL}en/), text and data under CC BY 4.0.")
    return to_markdown(html, title, canonical, alternates, note)


@functools.cache
def pdf_pages(pdf: Path) -> list[str]:
    """Text of every page of a PDF, compacted so headings match without their spacing.

    @param pdf PDF path.
    @returns One string per page; empty when the file is missing or unreadable.
    """
    if not pdf.exists():
        return []
    try:
        reader = PdfReader(str(pdf))
        return [re.sub(r"\s+", "", page.extract_text() or "") for page in reader.pages]
    except Exception:  # noqa: BLE001 - a broken export PDF only means no screenshot
        return []


def reopen_page(pdf: Path, probe_id: str) -> str | None:
    """Name of the page image holding a probe in Word's rendering of an export.

    @param pdf Word's PDF of the export; the page images sit in the folder of the same name.
    @param probe_id Probe id, as printed in its heading.
    @returns Page name such as p05, or None when the probe is not found.
    """
    for i, text in enumerate(pdf_pages(pdf)):
        if probe_id in text:
            return f"p{i + 1:02d}"
    return None


def images(rnd: Round, out: Path) -> dict:
    """Compress every screenshot a page shows.

    @param rnd Round.
    @param out Site directory.
    @returns ``{"word": {probe: [(src, w, h)]}, "pages" | "edit" | "reopen": {(product, probe): [...]}, "overview": ...}``.
    """
    found = {"word": {}, "pages": {}, "edit": {}, "reopen": {}}
    folders = {p.id: p.folder or p.id for p in PRODUCTS}
    cat_dirs = {d.name[:3]: d.name for d in (rnd.results / "word").iterdir() if d.is_dir()}
    for probe in rnd.probes:
        cat = cat_dirs.get(probe.category)
        if not cat:
            continue
        shots = []
        for name in probe.word_pages[:4]:
            src = rnd.results / "word" / cat / "pages" / f"{name}.png"
            if src.exists():
                w, h = webp(src, out / "img/word" / probe.category / f"{name}.webp", PAGE_WIDTH, crop=probe.category not in WHOLE_PAGE)
                shots.append((url(f"img/word/{probe.category}/{name}.webp"), w, h, name))
        found["word"][probe.id] = shots
        for product in PRODUCTS:
            folder = folders[product.id]
            row = probe.display.get(product.id)
            shots = []
            from .data import pages as page_names
            for name in page_names(row["页码"])[:4] if row else []:
                if product.id == "wps" and probe.category == "C13":
                    src = find(rnd.results / folder / cat / "ui", name) or find(rnd.results / folder / cat / "pages", name)
                else:
                    src = find(rnd.results / folder / cat / "pages", name) or find(rnd.results / folder / cat / "ui", name)
                if src:
                    w, h = webp(src, out / "img" / folder / probe.category / f"{name}.webp", PAGE_WIDTH, crop=probe.category not in WHOLE_PAGE)
                    shots.append((url(f"img/{folder}/{probe.category}/{name}.webp"), w, h, name))
            found["pages"][(product.id, probe.id)] = shots
            shots = []
            for stage in ("before", "after"):
                src = find(rnd.results / folder / cat / "edit", f"{probe.id}-{stage}")
                if src:
                    w, h = webp(src, out / "img" / folder / probe.category / "edit" / f"{probe.id}-{stage}.webp",
                                SHOT_WIDTH, 68)
                    shots.append((url(f"img/{folder}/{probe.category}/edit/{probe.id}-{stage}.webp"), w, h, stage))
            found["edit"][(product.id, probe.id)] = shots
            # Word reopening the product's export, only where the round trip lost something. The page is found by
            # the probe's heading in Word's PDF of the export, since an export may paginate differently.
            shots = []
            for col, sub in (("往返-原样", "export"), ("往返-编辑", "export-edited")):
                if not row or row.get(col) not in ("部分", "丢失", "损坏"):
                    continue
                reopen = rnd.results / folder / cat / "word-reopen"
                name = reopen_page(reopen / f"{sub}.pdf", probe.id)
                src = find(reopen / sub, name) if name else None
                if src:
                    w, h = webp(src, out / "img" / folder / probe.category / "reopen" / sub / f"{name}.webp", PAGE_WIDTH,
                                crop=probe.category not in WHOLE_PAGE)
                    shots.append((url(f"img/{folder}/{probe.category}/reopen/{sub}/{name}.webp"), w, h, sub))
            found["reopen"][(product.id, probe.id)] = shots
    found["overview"] = overviews(rnd, out)
    return found


def overviews(rnd: Round, out: Path) -> dict:
    """Overview figure of every probe in both languages: Word beside every product, labelled with its verdict.

    A figure is redrawn only when the probe's verdict sheet or the drawing code is newer than it.

    @param rnd Round.
    @param out Site directory.
    @returns ``{(lang, probe): (src, w, h)}``.
    """
    code = max(Path(m.__file__).stat().st_mtime for m in (figures, images_module))
    sheets = {f.name[:3]: f.stat().st_mtime for f in (rnd.results / "verdicts").glob("C*.csv")}
    found = {}
    for lang in ("zh", "en"):
        for probe in rnd.probes:
            dst = out / "img/overview" / lang / f"{probe.id}.webp"
            if not dst.exists() or dst.stat().st_mtime < max(code, sheets.get(probe.category, 0)):
                im = figures.overview(rnd, probe, lang)
                im.thumbnail((2000, 4000), Image.LANCZOS)
                dst.parent.mkdir(parents=True, exist_ok=True)
                im.save(dst, "WEBP", quality=74, method=6)
            with Image.open(dst) as im:
                found[(lang, probe.id)] = (url(f"img/overview/{lang}/{probe.id}.webp"), *im.size)
        # Evidence figures of the report's product notes, drawn from every verdict sheet.
        for product in PRODUCTS:
            dst = out / "img/overview" / lang / f"evidence-{product.id}.webp"
            if not dst.exists() or dst.stat().st_mtime < max(code, *sheets.values()):
                im = figures.evidence(rnd, product.id, lang)
                if im is None:
                    continue
                im.thumbnail((2000, 4000), Image.LANCZOS)
                im.save(dst, "WEBP", quality=74, method=6)
    return found


def data_files(rnd: Round, out: Path) -> None:
    """Copy the result sheets and write one JSON with every judgment.

    @param rnd Round.
    @param out Site directory.
    """
    target = out / "data" / rnd.date
    for sub in ("verdicts", "edit", "edit-check", "kernel-check"):
        if (rnd.results / sub).exists():
            shutil.copytree(rnd.results / sub, target / sub, dirs_exist_ok=True)
    shutil.copy(ROOT / "documents/probes/catalog.yaml", target / "catalog.yaml")
    (target / "scores.json").write_text(json.dumps(rnd.scores, ensure_ascii=False, indent=1))
    rows = [{"探针": p.id, "名称": p.name, "类别": p.category_name, "层级": p.tier, "产品": prod.id,
             "显示": (p.display.get(prod.id) or {}).get("显示", ""),
             "往返-原样": (p.display.get(prod.id) or {}).get("往返-原样", ""),
             "往返-编辑": (p.display.get(prod.id) or {}).get("往返-编辑", ""),
             "编辑": (p.edit.get(prod.id) or {}).get("编辑", ""),
             "导出核对": (p.export.get(prod.id) or {}).get("导出核对", ""),
             "显示与往返说明": (p.display.get(prod.id) or {}).get("说明", ""),
             "编辑说明": (p.edit.get(prod.id) or {}).get("说明", ""),
             "导出核对说明": (p.export.get(prod.id) or {}).get("说明", "")}
            for p in rnd.probes for prod in PRODUCTS]
    (target / "all.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    with (target / "all.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def site_pages(rnd: Round, out: Path, shots: dict, pages: list[str]) -> None:
    """Write every page in the current language.

    @param rnd Round.
    @param out Site directory.
    @param shots Screenshots from images().
    @param pages Collected page paths, relative to the language root.
    """
    root = out / prefix()
    write(root, "", home(rnd), pages)
    write(root, "report/", report_page(rnd), pages)
    write(root, "method/", method(rnd), pages)
    write(root, "why/", page("why/", L("为什么做这套测评：QuireKit Classic 做到了什么程度", "Why we built this benchmark: how far QuireKit Classic has come"),
                             L(content.WHY_DESC_ZH, content.WHY_DESC_EN), content.why(), [("why/", L("为什么做这套测评", "Why we built this"))]), pages)
    write(root, "fairness/", page("fairness/", L("公正性说明：测试时间点、利益关系与盲评复核", "Fairness: point in time, our interest and the blind review"),
                                  L(content.FAIRNESS_DESC, content.FAIRNESS_DESC_EN), content.fairness(rnd),
                                  [("fairness/", L("公正性说明", "Fairness"))]), pages)
    write(root, "probes/", probe_index(rnd), pages)
    for probe in rnd.probes:
        write(root, f"probes/{probe.id}/", probe_page(rnd, probe, shots), pages)
    write(root, "products/", product_index(rnd), pages)
    for product in PRODUCTS:
        write(root, f"products/{product.id}/", product_page(rnd, product, shots), pages)
    write(root, "compare/", compare_index(rnd), pages)
    for a, b in itertools.combinations(PRODUCTS, 2):
        write(root, f"compare/{a.id}-vs-{b.id}/", compare_pair(rnd, a, b, shots), pages)
    write(root, "data/", data_page(rnd), pages)
    write(root, "classic-progress/", progress_page(rnd), pages)
    if not prefix():
        write(out, "404.html", page("404.html", "页面不存在 · Page not found", "没有找到这个页面。Page not found.",
                                    f'<h1>页面不存在 · Page not found</h1><p><a href="{url()}">回到总览</a> · <a href="{url()}en/">English overview</a></p>'), [])


def main() -> None:
    """Build the site."""
    results = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "site"
    rnd = load(results)
    for code in ("zh", "en"):
        content.PRODUCT_NOTES[code] = content.product_notes(rnd, code)
    shots = images(rnd, out)
    data_files(rnd, out)
    assets = Path(__file__).parent / "assets"
    shutil.copytree(assets, out / "assets", dirs_exist_ok=True)
    og_image(rnd, out / "og.png", "zh")
    og_image(rnd, out / "og-en.png", "en")
    load_translations()
    pages: list[str] = []
    for code in ("zh", "en"):
        set_lang(code)
        pages = []
        site_pages(rnd, out, shots, pages)
    set_lang("zh")
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "".join(f"<url><loc>{SITE_URL}{prefix(code)}{p}</loc><lastmod>{rnd.date}</lastmod>"
                  f'<xhtml:link rel="alternate" hreflang="zh-CN" href="{SITE_URL}{p}"/>'
                  f'<xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}en/{p}"/></url>\n'
                  for code in ("zh", "en") for p in pages)
        + "</urlset>\n")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    for code in ("zh", "en"):
        set_lang(code)
        root = out / prefix()
        (root / "llms.txt").write_text(content.llms(rnd, code), encoding="utf-8")
        (root / "llms-full.txt").write_text(content.llms_full(rnd, root), encoding="utf-8")
    set_lang("zh")
    (out / ".nojekyll").write_text("")
    (ROOT / "README.md").write_text(readme(rnd), encoding="utf-8")
    (ROOT / "README.en.md").write_text(readme_en(rnd), encoding="utf-8")
    print(out, 2 * len(pages), "pages")


if __name__ == "__main__":
    main()
