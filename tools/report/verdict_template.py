"""Generate the empty verdict sheet from the probe catalog: python3 tools/report/verdict_template.py"""
import csv
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    """Write results/templates/verdict.csv with one row per probe."""
    catalog = yaml.safe_load((ROOT / "documents/probes/catalog.yaml").read_text())
    out = ROOT / "results/templates/verdict.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["文件", "探针", "名称", "判定要点", "显示", "编辑", "往返", "备注"])
        for cat in catalog["categories"]:
            for p in cat["probes"]:
                w.writerow([f"{cat['id']}-{cat['name']}", p["id"], p["name"], p.get("check", ""), "", "", "", ""])


if __name__ == "__main__":
    main()
