"""Build named side-by-side material for re-judging display after a change of image source.

python3 tools/judge/rejudge.py <results-dir> [--out rejudge]

For every probe, <results-dir>/<out>/probes/<probe>/ gets ref.png (Word's interface), one crop per product from the
source display is judged on (tools/judge/blind.py PAGE_DIRS), overview.png with all of them labelled by product
name, and, where the source used to be a PDF rendering, ref-pdf.png / <product>-pdf.png with sources.png pairing the
old and the new image. probes.json lists each probe's verdict points and the current display verdicts, so a judge can
confirm or change each one. Probes are located as in the blind pack (OCR of the probe headings).
"""
from __future__ import annotations

import argparse
import csv
import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blind  # noqa: E402
from blind import FULL_PAGE, PAGE_DIRS, OcrCache, catalog, locate, placeholder, segment, sheet, source_pages  # noqa: E402

PDF_BEFORE = ("libreoffice", "euro-office", "wordcraft")  # judged on their PDF renderings before this round


def verdicts(results: Path) -> dict[tuple[str, str], tuple[str, str]]:
    """@returns (probe, product) -> (display grade, note)."""
    out = {}
    for f in sorted((results / "verdicts").glob("C*.csv")):
        for row in csv.DictReader(f.open(encoding="utf-8-sig")):
            out[(row["探针"], row["产品"])] = ((row.get("显示") or "").strip(), (row.get("说明") or "").strip())
    return out


def pdf_pages(results: Path, folder: str, stem: str) -> list[Path]:
    src = results / folder / stem / "pages"
    files = [f for f in src.glob("p*.png") if blind.UI_PAGE.match(f.name)] if src.exists() else []
    return sorted(files, key=lambda f: int(f.stem[1:]))


def crop(pid: str, order: list[str], pages: list[Path], heads: dict, keep: int, full: bool):
    """@returns (image, note) of a probe on a product's pages."""
    if not pages:
        return placeholder("没有此文件的页面"), "无页面"
    spans, how = locate(pid, order, pages, heads)
    note = ""
    if len(spans) > keep:
        note, spans = f"共 {len(spans)} 页，只给出前 {keep} 页", spans[:keep]
    im = segment(spans, full)
    if im is None:
        return placeholder("截取为空"), "截取为空"
    if how == "推断":
        note = (note + "；" if note else "") + "未识别到探针标题，按前后探针位置截取"
    return im, note


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("results", type=Path)
    ap.add_argument("--out", default="rejudge")
    args = ap.parse_args()
    results = args.results
    out = results / args.out
    shutil.rmtree(out / "probes", ignore_errors=True)
    (out / "probes").mkdir(parents=True)
    cache = OcrCache(results / "blind/ocr-cache.json")
    current = verdicts(results)
    products = list(PAGE_DIRS)
    index = []
    for cat in catalog():
        stem = f"{cat['id']}-{cat['name']}"
        order = [p["id"] for p in cat["probes"]]
        full = cat["id"] in FULL_PAGE
        pages = {"word": sorted((results / "word" / stem / "ui").glob("p*.png"), key=lambda f: int(f.stem[1:])),
                 "word-pdf": pdf_pages(results, "word", stem)}
        pages |= {p: source_pages(results, p, stem) for p in products}
        pages |= {f"{p}-pdf": pdf_pages(results, PAGE_DIRS[p][0], stem) for p in PDF_BEFORE}
        heads = cache.get_many([f for fs in pages.values() for f in fs])
        for probe in cat["probes"]:
            pid = probe["id"]
            folder = out / "probes" / pid
            folder.mkdir()
            ref_spans, how = locate(pid, order, pages["word"], heads)
            keep = len(ref_spans) + 2
            images, notes = {}, {}
            for name in ["word", "word-pdf", *products, *(f"{p}-pdf" for p in PDF_BEFORE)]:
                im, note = crop(pid, order, pages[name], heads, keep, full)
                images[name] = im
                if note:
                    notes[name] = note
                im.save(folder / f"{'ref' if name == 'word' else 'ref-pdf' if name == 'word-pdf' else name}.png")
            sheet([("Word 界面（参考）", images["word"])] + [(p, images[p]) for p in products], folder / "overview.png")
            pairs = [("Word PDF（旧参考）", images["word-pdf"]), ("Word 界面（新参考）", images["word"])]
            for p in PDF_BEFORE:
                pairs += [(f"{p} PDF（旧）", images[f"{p}-pdf"]), (f"{p} 界面（新）", images[p])]
            sheet(pairs, folder / "sources.png")
            index.append({
                "探针": pid, "名称": probe["name"], "判定要点": probe.get("check", ""), "文件": f"{stem}.docx",
                "整页": full, "截取备注": notes,
                "现判": {p: {"显示": current.get((pid, p), ("", ""))[0], "说明": current.get((pid, p), ("", ""))[1]}
                       for p in products if (pid, p) in current},
            })
        print(stem, flush=True)
    (out / "probes.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))
    print(f"{len(index)} 个探针，{len(products)} 个产品")


if __name__ == "__main__":
    main()
