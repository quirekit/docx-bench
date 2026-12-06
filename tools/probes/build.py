"""Build raw probe packages: python3 tools/probes/build.py <out-dir> [C01 ...].

Each category module under categories/ exposes PROBES (id -> body XML) and may
expose STYLES, NUMBERING, SECT, PARTS, RELS, CONTENT_TYPES, SETTINGS and
PACKAGE_RELS for package-level content.
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ooxml import A4_SECT, probe_page, write_package  # noqa: E402

CATALOG = HERE.parents[1] / "documents" / "probes" / "catalog.yaml"
MODULES = {p.stem.split("_")[0].upper(): p.stem for p in (HERE / "categories").glob("c*.py")}


def build(category: dict, out: Path) -> Path:
    """Build one category document.

    @param category Catalog category.
    @param out Output directory.
    @returns Path of the written package.
    """
    mod = importlib.import_module(f"categories.{MODULES[category['id']]}")
    missing = [p["id"] for p in category["probes"] if p["id"] not in mod.PROBES]
    if missing:
        raise SystemExit(f"{category['id']} 缺少探针内容：{', '.join(missing)}")
    body = "".join(probe_page(p, mod.PROBES[p["id"]], i == 0) for i, p in enumerate(category["probes"]))
    path = out / f"{category['id']}-{category['name']}.raw.docx"
    write_package(path, body, styles_extra=getattr(mod, "STYLES", ""), numbering=getattr(mod, "NUMBERING", None),
                  sect=getattr(mod, "SECT", A4_SECT), extra_parts=getattr(mod, "PARTS", None),
                  extra_rels=getattr(mod, "RELS", ""), content_types=getattr(mod, "CONTENT_TYPES", None),
                  settings=getattr(mod, "SETTINGS", None), package_rels_extra=getattr(mod, "PACKAGE_RELS", ""),
                  background=getattr(mod, "BACKGROUND", ""))
    return path


def main() -> None:
    """Build the requested categories, or every category that has a module."""
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    wanted = set(sys.argv[2:])
    for cat in yaml.safe_load(CATALOG.read_text())["categories"]:
        if (wanted and cat["id"] not in wanted) or cat["id"] not in MODULES:
            continue
        print(build(cat, out))


if __name__ == "__main__":
    main()
