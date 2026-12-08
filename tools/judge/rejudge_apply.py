"""Apply re-judged display grades to the verdict sheets.

python3 tools/judge/rejudge_apply.py <results-dir> [--out rejudge] [--dry-run]

Reads <results-dir>/<out>/answers/*.csv (探针, 产品, 现判, 新判, 新说明, 变化原因), checks that every probe and
product of the verdict sheets is answered once and that 现判 matches the sheet, then writes 新判 and 新说明 into the
display and note columns of <results-dir>/verdicts/C*.csv. Grade changes are listed in <out>/diff.csv.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

GRADES = {"正确", "偏差", "错误", "缺失", "待复核"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("results", type=Path)
    ap.add_argument("--out", default="rejudge")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    out = args.results / args.out
    answers = {}
    for f in sorted((out / "answers").glob("*.csv")):
        for row in csv.DictReader(f.open(encoding="utf-8-sig")):
            key = (row["探针"].strip(), row["产品"].strip())
            if key in answers:
                raise SystemExit(f"重复答卷 {key}（{f.name}）")
            if row["新判"].strip() not in GRADES:
                raise SystemExit(f"等级无效 {key}: {row['新判']}")
            answers[key] = row
    sheets, missing, diff, notes = {}, [], [], 0
    for sheet in sorted((args.results / "verdicts").glob("C*.csv")):
        with sheet.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            fields, rows = reader.fieldnames, list(reader)
        for row in rows:
            key = (row["探针"], row["产品"])
            ans = answers.pop(key, None)
            if ans is None:
                missing.append(key)
                continue
            old = (row["显示"] or "").strip()
            if ans["现判"].strip() != old:
                raise SystemExit(f"{key} 现判不符：答卷 {ans['现判']}，表中 {old}")
            new, note = ans["新判"].strip(), ans["新说明"].strip()
            if new != old:
                diff.append({"探针": key[0], "产品": key[1], "原判": old, "新判": new,
                             "原因": ans["变化原因"].strip(), "原说明": row["说明"], "新说明": note or row["说明"]})
            elif note and note != row["说明"]:
                notes += 1
            row["显示"] = new
            if note:
                row["说明"] = note
        sheets[sheet] = (fields, rows)
    if missing or answers:
        raise SystemExit(f"缺答 {len(missing)} 条（如 {missing[:3]}），多答 {len(answers)} 条（如 {list(answers)[:3]}）")
    print(f"改判 {len(diff)} 条，仅改说明 {notes} 条")
    if args.dry_run:
        return
    for sheet, (fields, rows) in sheets.items():
        with sheet.open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    with (out / "diff.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["探针", "产品", "原判", "新判", "原因", "原说明", "新说明"], lineterminator="\n")
        w.writeheader()
        w.writerows(diff)


if __name__ == "__main__":
    main()
