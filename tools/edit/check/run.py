"""Run the edit checks over products' edit exports.

python3 -m tools.edit.check.run <results-dir> [product ...] [--probe C01-03 ...] [--dump C01-03]

For each product writes <results-dir>/edit-check/<product>.csv with 探针,产品,编辑,导出核对,说明 and prints a
summary. ``编辑`` is the product's grade from edit/<product>.csv; a probe graded 可编辑 or 部分 whose change
is 未体现 in the export is a lost edit. ``--dump`` prints the probe slice of the original and of each export,
for writing and calibrating a check.
"""
from __future__ import annotations

import argparse
import csv
import importlib
import pkgutil
import sys
from pathlib import Path

from . import checks as checks_pkg
from .docx import Docx, xml
from .registry import CHECKS, Result

ROOT = Path(__file__).resolve().parents[3]
PROBES = ROOT / "documents/probes/docx"
# Folders whose edit exports belong to a product id used in edit/<product>.csv.
PRODUCT_DIRS = {"onlyoffice-web": "onlyoffice-web"}


def load_checks() -> None:
    """Import every module under checks/ so their checks register."""
    for mod in pkgutil.iter_modules(checks_pkg.__path__):
        importlib.import_module(f"{checks_pkg.__name__}.{mod.name}")


def source(probe_id: str) -> Path:
    """Original probe document for a probe.

    @param probe_id Probe id.
    @returns Path of the category document.
    """
    return next(PROBES.glob(f"{probe_id[:3]}-*.docx"))


def grades(results: Path, product: str) -> dict[str, str]:
    """Edit grades of a product.

    @param results Results directory.
    @param product Product id.
    @returns Grade by probe id.
    """
    sheet = results / "edit" / f"{product}.csv"
    if not sheet.exists():
        return {}
    return {r["探针"]: r["编辑"] for r in csv.DictReader(sheet.open(encoding="utf-8-sig"))}


def run_one(results: Path, product: str, probe_id: str, cache: dict) -> Result:
    """Check one probe of one product.

    @param results Results directory.
    @param product Product id.
    @param probe_id Probe id.
    @param cache Parsed packages by path.
    @returns The check result.
    """
    src = source(probe_id)
    export = results / product / src.stem / "edit" / "export-ops.docx"
    if not export.exists():
        return Result("无法判定", "没有 edit/export-ops.docx")
    for p in (src, export):
        if p not in cache:
            cache[p] = Docx.open(p)
    try:
        return CHECKS[probe_id](cache[src], cache[export])
    except Exception as error:  # A malformed export must not stop the run.
        return Result("无法判定", f"核对出错：{type(error).__name__}: {error}"[:200])


def main() -> None:
    """Parse arguments and run."""
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("products", nargs="*")
    ap.add_argument("--probe", nargs="*")
    ap.add_argument("--dump")
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args()
    results = Path(args.results)
    load_checks()
    products = args.products or sorted(p.stem for p in (results / "edit").glob("*.csv"))
    if args.dump:
        src = Docx.open(source(args.dump))
        print("=== 原文件"); [print(xml(el, 3000)) for el in src.probe(args.dump)]
        for product in products:
            export = results / product / source(args.dump).stem / "edit" / "export-ops.docx"
            if export.exists():
                print(f"=== {product}"); [print(xml(el, 3000)) for el in Docx.open(export).probe(args.dump)]
        return
    probes = args.probe or sorted(CHECKS)
    cache: dict = {}
    for product in products:
        grade = grades(results, product)
        rows, lost = [], []
        for probe_id in probes:
            if probe_id not in CHECKS:
                continue
            res = run_one(results, product, probe_id, cache)
            rows.append([probe_id, product, grade.get(probe_id, ""), res.verdict, res.note])
            if grade.get(probe_id) in ("可编辑", "部分") and res.verdict == "未体现":
                lost.append(probe_id)
        counts = {v: sum(r[3] == v for r in rows) for v in ("保留", "部分", "未体现", "无法判定")}
        print(product, counts, "编辑判可编辑/部分但导出未体现:", " ".join(lost) or "无")
        if not args.no_write:
            out = results / "edit-check" / f"{product}.csv"
            out.parent.mkdir(exist_ok=True)
            with out.open("w", encoding="utf-8-sig", newline="") as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow(["探针", "产品", "编辑", "导出核对", "说明"])
                w.writerows(rows)


if __name__ == "__main__":
    sys.exit(main())
