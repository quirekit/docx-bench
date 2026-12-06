"""Weighted scores per product: python3 tools/report/score.py <results-dir>

Each probe counts its catalog weight (3 common, 2 ordinary, 1 rare); the best grade of a dimension earns
the full weight and the partial grade half. 待复核 and blank cells are left out of both earned and
possible weight, so a product is not marked down for evidence that is still missing. The total combines
display, edit and round trip 5 : 3 : 2 and is shown only once all three have been judged.
Edit grades come from edit/<product>.csv; the WPS desktop client is not edit-tested and counts every probe
it was judged on as 可编辑 (METHODOLOGY 3.2). The edit score uses the common probes, the set every
product is tested on. A 可编辑 grade drops to 部分 when edit-check/<product>.csv finds the change only
partly or not at all in the product's edit export (部分 or 未体现).
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
# Products whose edit dimension is credited in full instead of tested.
EDIT_FULL_MARKS = {"wps"}
# Report names for product ids that differ from the id.
DISPLAY_NAMES = {"kdocs": "WPS 网页版", "wps": "WPS 桌面版"}
DIMENSIONS = {
    # Column(s) of the verdict sheet, credit per grade, and share of the total (METHODOLOGY 3.5).
    "显示": (("显示",), {"正确": 1.0, "偏差": 0.5, "错误": 0.0, "缺失": 0.0}, 0.5),
    "编辑": (("编辑",), {"可编辑": 1.0, "部分": 0.5, "仅保留": 0.0, "受损": 0.0, "不可用": 0.0}, 0.3),
    "往返": (("往返-原样", "往返-编辑"), {"保留": 1.0, "部分": 0.5, "丢失": 0.0, "损坏": 0.0, "无法导出": 0.0}, 0.2),
}


def weights() -> dict[str, int]:
    """Read probe weights from the catalog.

    @returns Weight by probe id.
    """
    catalog = yaml.safe_load((ROOT / "documents/probes/catalog.yaml").read_text())
    return {p["id"]: p["weight"] for c in catalog["categories"] for p in c["probes"]}


def compute(results: Path) -> dict:
    """Score every product of a round.

    @param results Round directory holding verdicts/C*.csv.
    @returns ``{"shared": [probe ids of the edit score], "products": {id: {"总分", "显示", "编辑", "往返",
        "显示-常用", "显示-一般", "显示-冷门", ...}}}``, each value a percentage or None, products in display order.
    """
    w = weights()
    # earned[dimension][product][tier] and possible[...] in probe-weight units.
    earned = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    possible = defaultdict(lambda: defaultdict(lambda: defaultdict(float)))
    rows = [row for sheet in sorted((results / "verdicts").glob("C*.csv"))
            for row in csv.DictReader(sheet.open(encoding="utf-8-sig"))]
    edit_rows = [row for sheet in sorted((results / "edit").glob("*.csv"))
                 for row in csv.DictReader(sheet.open(encoding="utf-8-sig"))]
    lost = {(r["探针"], r["产品"]) for sheet in (results / "edit-check").glob("*.csv")
            for r in csv.DictReader(sheet.open(encoding="utf-8-sig")) if r["导出核对"] in ("部分", "未体现")}
    lost |= {(probe, "onlyoffice") for probe, product in lost if product == "onlyoffice-web"}
    for row in edit_rows:
        if row["编辑"] == "可编辑" and (row["探针"], row["产品"]) in lost:
            row["编辑"] = "部分"
    rows += [{**row, "产品": p} for row in edit_rows for p in [row["产品"]] if p not in EDIT_FULL_MARKS]
    rows += [{"探针": row["探针"], "产品": row["产品"], "编辑": "可编辑"}
             for row in rows if row["产品"] in EDIT_FULL_MARKS and row.get("显示")]
    for row in rows:
        if row["探针"] in w:
            tier = w[row["探针"]]
            for dim, (columns, credit, _) in DIMENSIONS.items():
                for column in columns:
                    value = credit.get((row.get(column) or "").strip())
                    if value is None:
                        continue
                    share = tier / len(columns)
                    earned[dim][row["产品"]][tier] += value * share
                    possible[dim][row["产品"]][tier] += share

    def pct(dim: str, product: str, tiers: tuple[int, ...] = (3, 2, 1)) -> float | None:
        total = sum(possible[dim][product][t] for t in tiers)
        return 100 * sum(earned[dim][product][t] for t in tiers) / total if total else None

    # Edit scores compare the common probes every edit-tested product has a grade for.
    graded = defaultdict(set)
    for row in rows:
        if (row.get("编辑") or "").strip() in DIMENSIONS["编辑"][1] and w.get(row["探针"]) == 3:
            graded[row["产品"]].add(row["探针"])
    shared = set.intersection(*graded.values()) if graded else set()
    edit = defaultdict(lambda: [0.0, 0.0])
    for row in rows:
        value = DIMENSIONS["编辑"][1].get((row.get("编辑") or "").strip())
        if value is not None and row["探针"] in shared:
            edit[row["产品"]][0] += value
            edit[row["产品"]][1] += 1

    def score(dim: str, product: str) -> float | None:
        if dim != "编辑":
            return pct(dim, product)
        got, n = edit[product]
        return 100 * got / n if n else None

    def total(product: str) -> float | None:
        parts = [(score(dim, product), share) for dim, (_, _, share) in DIMENSIONS.items()]
        return None if any(v is None for v, _ in parts) else sum(v * s for v, s in parts)

    out = {}
    for p in sorted(possible["显示"], key=lambda p: -(pct("显示", p) or 0)):
        out[p] = {"总分": total(p), "显示": pct("显示", p), "编辑": score("编辑", p), "往返": pct("往返", p)}
        for t, name in ((3, "常用"), (2, "一般"), (1, "冷门")):
            for dim in ("显示", "往返"):
                out[p][f"{dim}-{name}"] = pct(dim, p, (t,))
    return {"shared": sorted(shared), "products": out}


def main(results: Path) -> None:
    """Print weighted scores per dimension, display by weight tier, and the 5:3:2 total.

    @param results Round directory holding verdicts/C*.csv.
    """
    data = compute(results)
    show = lambda v: "—" if v is None else f"{v:.1f}"
    print(f"编辑维度比较 {len(data['shared'])} 个共同测过的常用探针")
    print("产品\t总分\t显示\t编辑\t往返\t显示-常用\t显示-一般\t显示-冷门")
    for p, s in data["products"].items():
        cells = [s[k] for k in ("总分", "显示", "编辑", "往返", "显示-常用", "显示-一般", "显示-冷门")]
        print(DISPLAY_NAMES.get(p, p), *map(show, cells), sep="\t")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
