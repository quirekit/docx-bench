"""Build the static report site: python3 -m tools.site.build results/2026-12-05 [out-dir]

Writes the site into out-dir (default site/): overview, report, probe matrix and one page per probe, one page per
product with every deduction, pairwise comparisons, method and fairness pages, data downloads, sitemap, robots and
llms.txt. Screenshots are compressed from results/ into out-dir/img/.
"""
from __future__ import annotations

import csv
import itertools
import json
import shutil
import sys
from pathlib import Path

from . import content
from .data import PRODUCTS, ROOT, Round, load
from .html import SITE_URL, page, url
from .images import PAGE_WIDTH, SHOT_WIDTH, find, webp
from .og import og_image
from .readme import readme
from .views import compare_index, compare_pair, data_page, home, method, probe_index, probe_page, product_index, \
    product_page, report_page


# Categories whose probes are about the page itself (margins, sections, headers), shown as whole pages.
WHOLE_PAGE = {"C05", "C06"}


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
    pages.append(path)


def images(rnd: Round, out: Path) -> dict:
    """Compress every screenshot a page shows.

    @param rnd Round.
    @param out Site directory.
    @returns ``{"word": {probe: [(src, w, h)]}, "pages": {(product, probe): [...]}, "edit": {(product, probe): [...]}}``.
    """
    found = {"word": {}, "pages": {}, "edit": {}}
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
                src = find(rnd.results / folder / cat / "pages", name)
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
    figures = rnd.results / "report-figures"
    for src in sorted(figures.glob("*.png")) if figures.exists() else []:
        webp(src, out / "img/figures" / f"{src.stem}.webp", 2000, 75)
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


def main() -> None:
    """Build the site."""
    results = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "site"
    rnd = load(results)
    content.PRODUCT_NOTES.update(content.product_notes(rnd))
    shots = images(rnd, out)
    data_files(rnd, out)
    assets = Path(__file__).parent / "assets"
    shutil.copytree(assets, out / "assets", dirs_exist_ok=True)
    og_image(rnd, out / "og.png")
    pages: list[str] = []
    write(out, "", home(rnd), pages)
    write(out, "report/", report_page(rnd), pages)
    write(out, "method/", method(rnd), pages)
    write(out, "fairness/", page("fairness/", "公正性说明：为什么做这套测评，怎样保证客观", content.FAIRNESS_DESC,
                                 content.fairness(rnd), [("fairness/", "公正性说明")]), pages)
    write(out, "probes/", probe_index(rnd), pages)
    for probe in rnd.probes:
        write(out, f"probes/{probe.id}/", probe_page(rnd, probe, shots), pages)
    write(out, "products/", product_index(rnd), pages)
    for product in PRODUCTS:
        write(out, f"products/{product.id}/", product_page(rnd, product), pages)
    write(out, "compare/", compare_index(rnd), pages)
    for a, b in itertools.combinations(PRODUCTS, 2):
        write(out, f"compare/{a.id}-vs-{b.id}/", compare_pair(rnd, a, b), pages)
    write(out, "data/", data_page(rnd), pages)
    write(out, "404.html", page("404.html", "页面不存在", "没有找到这个页面。", '<h1>页面不存在</h1><p><a href="' + url() + '">回到总览</a></p>'), [])
    (out / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITE_URL}{p}</loc><lastmod>{rnd.date}</lastmod></url>\n" for p in pages)
        + "</urlset>\n")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    (out / "llms.txt").write_text(content.llms(rnd), encoding="utf-8")
    (out / ".nojekyll").write_text("")
    (ROOT / "README.md").write_text(readme(rnd), encoding="utf-8")
    print(out, len(pages), "pages")


if __name__ == "__main__":
    main()
