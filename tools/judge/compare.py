"""Compare revealed blind display grades with the original verdicts.

python3 tools/judge/compare.py <results-dir> [--void C08-09,...] [--replace revealed-pack-ui.csv:wps] [--drop kdocs]
                                [--correct corrections.csv]

Reads <results-dir>/blind/revealed.csv and <results-dir>/verdicts/C*.csv (display column only) and prints,
per product: agreement, how often the original grade is higher or lower than the blind one, and the weighted
display score under both (tools/report/score.py rules). The paired scores count only rows that both the original
and the blind verdict graded; the blind-only score counts every graded blind row. --void drops probes whose
reference is unusable from everything. --replace takes a product's rows from a supplementary pack's revealed file;
--drop leaves products out. --correct overrides blind grades from a reviewed file under blind/
(columns 探针, 产品, 盲评, 依据). A second table gives the 5:3:2 total from tools/report/score.py with the display
score replaced by the blind one; probes the blind run did not cover (C12, voided ones) keep their original grade.
Writes the differing rows to <results-dir>/blind/diff.csv.
"""
from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "report"))
from score import DIMENSIONS, DISPLAY_NAMES, weights  # noqa: E402

CREDIT = DIMENSIONS["显示"][1]


def original(results: Path) -> dict[tuple[str, str], tuple[str, str]]:
    """@returns (probe, product) -> (display grade, note) from the original verdicts."""
    out = {}
    for sheet in sorted((results / "verdicts").glob("C*.csv")):
        for row in csv.DictReader(sheet.open(encoding="utf-8-sig")):
            out[(row["探针"], row["产品"])] = ((row.get("显示") or "").strip(), (row.get("说明") or "").strip())
    return out


def score(grades: dict[str, str], w: dict[str, int]) -> float | None:
    """Weighted display score as in tools/report/score.py; 待复核 and blanks are left out.

    @param grades Probe -> grade for one product.
    @param w Probe weights.
    """
    earned = possible = 0.0
    for pid, g in grades.items():
        if g in CREDIT:
            earned += CREDIT[g] * w[pid]
            possible += w[pid]
    return 100 * earned / possible if possible else None


def official(results: Path) -> dict[str, dict[str, float | None]]:
    """@returns product id -> {总分, 显示, 编辑, 往返} as printed by tools/report/score.py."""
    out = subprocess.run([sys.executable, str(Path(__file__).resolve().parents[1] / "report/score.py"), str(results)],
                         capture_output=True, text=True, check=True).stdout.splitlines()
    names = {v: k for k, v in DISPLAY_NAMES.items()}
    header = next(i for i, line in enumerate(out) if line.startswith("产品\t"))
    cols = out[header].split("\t")
    num = lambda v: None if v == "—" else float(v)
    return {names.get(c[0], c[0]): {k: num(v) for k, v in zip(cols[1:5], c[1:5])}
            for c in (line.split("\t") for line in out[header + 1:] if line)}


def main() -> None:
    """Print the comparison table and write blind/diff.csv."""
    ap = argparse.ArgumentParser()
    ap.add_argument("results", type=Path)
    ap.add_argument("--void", default="", help="作废的探针，逗号分隔")
    ap.add_argument("--replace", action="append", default=[], help="<blind 下的 revealed 文件>:<产品,…>，用补判结果替换")
    ap.add_argument("--drop", default="", help="不参与比较的产品，逗号分隔")
    ap.add_argument("--correct", action="append", default=[], help="blind 下的更正文件：探针,产品,盲评,依据")
    args = ap.parse_args()
    void = set(filter(None, args.void.split(",")))
    results = args.results.resolve()
    orig = original(results)
    w = weights()
    read = lambda name: list(csv.DictReader((results / "blind" / name).open(encoding="utf-8-sig")))
    rows = read("revealed.csv")
    for spec in args.replace:
        name, products = spec.split(":")
        products = set(products.split(","))
        rows = [r for r in rows if r["产品"] not in products] + [r for r in read(name) if r["产品"] in products]
    drop = set(filter(None, args.drop.split(",")))
    rows = [r for r in rows if r["产品"] not in drop]
    fixes = {(c["探针"], c["产品"]): c for name in args.correct for c in read(name)}
    for r in rows:
        if (fix := fixes.get((r["探针"], r["产品"]))):
            r["盲评"], r["来源"], r["裁定说明"] = fix["盲评"], "更正", fix["依据"]
    stats = defaultdict(lambda: defaultdict(int))
    blind_g, orig_g, blind_all = defaultdict(dict), defaultdict(dict), defaultdict(dict)
    diffs = []
    for r in rows:
        pid, product, b = r["探针"], r["产品"], r["盲评"]
        if pid in void:
            continue
        o, note = orig.get((pid, product), ("", ""))
        blind_all[product][pid] = b
        s = stats[product]
        if r["判卷人1"] in CREDIT and r["判卷人2"] in CREDIT:
            s["双判可比"] += 1
            s["双判一致"] += r["判卷人1"] == r["判卷人2"]
        if b not in CREDIT or o not in CREDIT:
            s["不可比"] += 1
            continue
        s["可比"] += 1
        blind_g[product][pid], orig_g[product][pid] = b, o
        if b == o:
            s["一致"] += 1
            continue
        if CREDIT[o] > CREDIT[b]:
            s["原判偏高"] += 1
        elif CREDIT[o] < CREDIT[b]:
            s["原判偏低"] += 1
        else:
            s["同分异名"] += 1  # 错误 vs 缺失
        s["加权差"] += (CREDIT[o] - CREDIT[b]) * w[pid]
        diffs.append([pid, product, w[pid], o, b, r["来源"], note, r["说明1"], r["说明2"], r["裁定说明"]])
    with (results / "blind/diff.csv").open("w", newline="", encoding="utf-8-sig") as f:
        out = csv.writer(f)
        out.writerow(["探针", "产品", "权重", "原判", "盲评", "盲评来源", "原判说明", "判卷人1说明", "判卷人2说明", "裁定说明"])
        out.writerows(sorted(diffs))
    show = lambda v: "—" if v is None else f"{v:.1f}"
    print("| 产品 | 可比条数 | 原判与盲评一致率 | 原判偏高 | 原判偏低 | 错误/缺失互换 | 两判卷人一致率 | 原显示分 | 盲评显示分 | 差值（原−盲） | 盲评全口径分 |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for product in sorted(stats, key=lambda p: -(score(blind_g[p], w) or 0)):
        s = stats[product]
        o, b = score(orig_g[product], w), score(blind_g[product], w)
        rate = 100 * s["一致"] / s["可比"] if s["可比"] else 0
        jr = 100 * s["双判一致"] / s["双判可比"] if s["双判可比"] else 0
        diff = "—" if o is None or b is None else f"{o - b:+.1f}"
        print(f"| {product} | {s['可比']} | {rate:.1f}% | {s['原判偏高']} | {s['原判偏低']} | {s['同分异名']} | {jr:.1f}% "
              f"| {show(o)} | {show(b)} | {diff} | {show(score(blind_all[product], w))} |")
    print(f"\n分歧 {len(diffs)} 条 -> blind/diff.csv")
    if fixes:
        print(f"按 {', '.join(args.correct)} 更正 {len(fixes)} 条盲评")
    off = official(results)
    shares = {dim: share for dim, (_, _, share) in DIMENSIONS.items()}
    print("\n| 产品 | 原显示分 | 盲评显示分 | 编辑 | 往返 | 原总分 | 盲评总分 |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    merged = {}
    for product, o in off.items():
        grades = {pid: g for (pid, p), (g, _) in orig.items() if p == product and pid not in void}
        grades.update(blind_all.get(product, {}))
        d = score(grades, w) if product in blind_all else None
        parts = [d, o["编辑"], o["往返"]]
        t = None if None in parts else d * shares["显示"] + o["编辑"] * shares["编辑"] + o["往返"] * shares["往返"]
        merged[product] = (o, d, t)
    for product, (o, d, t) in sorted(merged.items(), key=lambda kv: -(kv[1][2] or kv[1][0]["总分"] or 0)):
        print(f"| {DISPLAY_NAMES.get(product, product)} | {show(o['显示'])} | {show(d)} | {show(o['编辑'])} "
              f"| {show(o['往返'])} | {show(o['总分'])} | {show(t)} |")


if __name__ == "__main__":
    main()
