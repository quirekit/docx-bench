"""Load one round of results into the model the site renders.

Everything the site shows comes from files in the repository: the probe catalog, the verdict sheets, the edit
sheets, the export checks, the kernel checks and the scores computed by tools/report/score.py.
"""
from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml
from pypdf import PdfReader

from tools.report.score import compute

ROOT = Path(__file__).resolve().parents[2]
TIERS = {3: "常用", 2: "一般", 1: "冷门"}
DISPLAY_CREDIT = {"正确": 1.0, "偏差": 0.5, "错误": 0.0, "缺失": 0.0}
EDIT_CREDIT = {"可编辑": 1.0, "部分": 0.5, "仅保留": 0.0, "受损": 0.0, "不可用": 0.0}
RT_CREDIT = {"保留": 1.0, "部分": 0.5, "丢失": 0.0, "损坏": 0.0, "无法导出": 0.0}


@dataclass
class Product:
    """One tested product."""

    id: str
    """Id used in the result sheets."""
    name: str
    """Display name."""
    version: str
    """Version tested."""
    kind: str
    """标杆, 同类 or 溯源."""
    engine: str
    """Who reads and writes DOCX."""
    entry: str
    """How it was tested."""
    url: str
    """Official site."""
    folder: str = ""
    """Result folder holding pages and edit screenshots, when it differs from the id."""
    note: str = ""
    """One-paragraph summary from the report."""


PRODUCTS = [
    Product("wps", "WPS 桌面版", "12.1.29182", "标杆", "原生", "macOS 桌面版", "https://www.wps.cn/"),
    Product("kdocs", "WPS 网页版", "2026-12", "标杆", "原生", "金山文档网页版", "https://www.kdocs.cn/"),
    Product("classic", "QuireKit Classic", "main 0402ffd43f", "同类", "自研 LitAST 编解码", "Classic 演示页",
            "https://quirekit.com/"),
    Product("libreoffice", "LibreOffice", "26.8.3", "标杆", "导入导出过滤器", "macOS 本地版", "https://www.libreoffice.org/"),
    Product("onlyoffice", "ONLYOFFICE", "Docs 社区版 / Desktop 10.0.0", "标杆", "原生 OOXML", "Docs 社区版 docker",
            "https://github.com/ONLYOFFICE/DocumentServer", folder="onlyoffice-web"),
    Product("euro-office", "Euro-Office", "9.3.8", "溯源", "ONLYOFFICE 分支", "Desktop Editors", "https://github.com/Euro-Office/DocumentServer"),
    Product("mroffice", "MROffice", "0.1.10", "同类", "Tiptap/ProseMirror 编辑器 + 闭源 DOCX 组件", "mroffice.ai",
            "https://github.com/XinaTian/MROffice"),
    Product("wordcraft", "WordCraft", "0.20.1", "同类", "自研 Rust 实现", "GitHub Releases 桌面版",
            "https://github.com/storytold/wordcraft"),
    Product("genoffice", "GenOffice", "0.14.96", "同类", "原生 OOXML，只重写改动部分", "macOS 本地版", "https://github.com/genspark-ai/genoffice"),
    Product("docx-editor", "docx-editor", "2.43.0", "同类", "浏览器端读写（Apache-2.0 核心）", "docx-editor.dev 在线编辑器",
            "https://github.com/eigenpal/docx-editor"),
    Product("officecli", "OfficeCLI", "1.0.163", "同类", "命令行读写，无编辑界面", "brew / npm 命令行",
            "https://github.com/iOfficeAI/OfficeCLI"),
    Product("univer", "Univer", "1.6.3", "同类", "Pro 包 + 转换后端", "office.univer.ai", "https://docs.univer.ai/guides/docs/features/import-export"),
    Product("jitword", "JitWord", "4.4", "同类", "docx4js / mammoth 转换，导出重新生成", "next.jitword.com 在线 demo",
            "https://jitword.com/"),
]


@dataclass
class Probe:
    """One feature probe."""

    id: str
    """Probe id such as C01-03."""
    name: str
    """Feature name."""
    category: str
    """Category id."""
    category_name: str
    """Category name."""
    weight: int
    """3 common, 2 ordinary, 1 rare."""
    check: str
    """What the display verdict looks at."""
    op: str
    """The edit operation."""
    word_pages: list[str] = field(default_factory=list)
    """Pages of Word's reference rendering, such as p04."""
    display: dict[str, dict] = field(default_factory=dict)
    """Verdict row by product."""
    edit: dict[str, dict] = field(default_factory=dict)
    """Edit row by product."""
    export: dict[str, dict] = field(default_factory=dict)
    """Export-check row by product."""
    kernel: dict[str, list[dict]] = field(default_factory=dict)
    """Kernel-check rows by product."""

    @property
    def tier(self) -> str:
        """常用, 一般 or 冷门."""
        return TIERS[self.weight]


def rows(path: Path) -> list[dict]:
    """Read a CSV sheet.

    @param path Sheet.
    @returns Its rows.
    """
    return list(csv.DictReader(path.open(encoding="utf-8-sig")))


def pages(value: str) -> list[str]:
    """Expand a 页码 cell such as ``p03-p05`` or ``p06,p08`` into page names.

    @param value Cell text.
    @returns Page names in order.
    """
    out = []
    for part in re.split(r"[,，、\s]+", value.strip()):
        m = re.fullmatch(r"p(\d+)(?:-p(\d+))?", part)
        if m:
            a, b = int(m.group(1)), int(m.group(2) or m.group(1))
            out += [f"p{i:02d}" for i in range(a, b + 1)]
    return out


def word_pages(category_dir: Path) -> dict[str, list[str]]:
    """Map each probe to the pages of Word's rendering that hold it.

    Only the PDF's text is read, to find the probe titles; the images shown are Word's editor screenshots in ui/,
    which paginate the same (ui/status.json records the page count Word reported).

    @param category_dir Word result folder of one category document.
    @returns Page names by probe id; a probe runs from its title page to the page before the next title.
    """
    reader = PdfReader(category_dir / "render.pdf")
    out: dict[str, list[str]] = {}
    current = None
    for i, page in enumerate(reader.pages, start=1):
        ids = re.findall(r"C\d\d-\d\d", page.extract_text() or "")
        if ids:
            current = ids[0]
            for probe_id in ids:
                out.setdefault(probe_id, [])
        if current:
            out[current].append(f"p{i:02d}")
    return out


@dataclass
class Round:
    """All results of one round."""

    date: str
    """Round date."""
    results: Path
    """Round directory."""
    probes: list[Probe]
    """Probes in catalog order."""
    categories: list[dict]
    """Catalog categories."""
    scores: dict
    """Output of tools.report.score.compute."""
    environment: dict
    """environment.json."""

    def probe(self, probe_id: str) -> Probe:
        """A probe by id.

        @param probe_id Probe id.
        @returns The probe.
        """
        return next(p for p in self.probes if p.id == probe_id)


def load(results: Path) -> Round:
    """Read a round.

    @param results Round directory such as results/2026-12-05.
    @returns The round.
    """
    import json

    catalog = yaml.safe_load((ROOT / "documents/probes/catalog.yaml").read_text())
    probes = [Probe(p["id"], p["name"], c["id"], c["name"], p["weight"], p.get("check", ""), p.get("op", ""))
              for c in catalog["categories"] for p in c["probes"]]
    by_id = {p.id: p for p in probes}
    for folder in sorted((results / "word").iterdir()):
        if folder.is_dir() and (folder / "render.pdf").exists():
            for probe_id, names in word_pages(folder).items():
                if probe_id in by_id:
                    by_id[probe_id].word_pages = names
    for sheet in sorted((results / "verdicts").glob("C*.csv")):
        for r in rows(sheet):
            if r["探针"] in by_id:
                by_id[r["探针"]].display[r["产品"]] = r
    for sheet in sorted((results / "edit").glob("*.csv")):
        for r in rows(sheet):
            if r["探针"] in by_id:
                by_id[r["探针"]].edit[r["产品"]] = r
    for sheet in sorted((results / "edit-check").glob("*.csv")):
        for r in rows(sheet):
            product = "onlyoffice" if r["产品"] == "onlyoffice-web" else r["产品"]
            if r["探针"] in by_id:
                by_id[r["探针"]].export[product] = r
    for sheet in sorted((results / "kernel-check").glob("*.csv")):
        dim = sheet.stem.split("-")[-1]
        for r in rows(sheet):
            if r["探针"] in by_id:
                by_id[r["探针"]].kernel.setdefault(r["产品"], []).append({**r, "维度": dim})
    env = json.loads((results / "environment.json").read_text())
    scores = compute(results)
    # Euro-Office is an ONLYOFFICE fork whose edit sample matched ONLYOFFICE in every probe, so it inherits that score.
    euro, onlyoffice = scores["products"].get("euro-office"), scores["products"].get("onlyoffice")
    if euro and onlyoffice and euro["编辑"] is None:
        euro["编辑"] = onlyoffice["编辑"]
        euro["总分"] = 0.5 * euro["显示"] + 0.3 * euro["编辑"] + 0.2 * euro["往返"]
        euro["inherited"] = True
    return Round(results.name, results, probes, catalog["categories"], scores, env)
