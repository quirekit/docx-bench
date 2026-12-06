"""Language state of the site build and the English translations of data text.

The site is built twice: Chinese at the root and English under ``en/``. Page code picks fixed wording with ``L(zh, en)``
and passes text read from the result sheets through ``tr``, which looks it up in ``i18n/en/done/*.json`` and falls back
to the Chinese original when no translation exists.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LANGS = ("zh", "en")
_state = {"lang": "zh"}

# Wording outside the result sheets: product fields, grades, tiers and category names not covered by the batches.
EXTRA = {
    "WPS 桌面版": "WPS Office (desktop)", "WPS 网页版": "WPS Office (web)",
    "标杆": "Benchmark", "同类": "Peer", "溯源": "Lineage",
    "原生": "Native", "自研 LitAST 编解码": "In-house LitAST codec", "导入导出过滤器": "Import/export filters",
    "原生 OOXML": "Native OOXML", "ONLYOFFICE 分支": "ONLYOFFICE fork",
    "Tiptap/ProseMirror 编辑器 + 闭源 DOCX 组件": "Tiptap/ProseMirror editor + closed-source DOCX component",
    "自研 Rust 实现": "In-house Rust implementation", "原生 OOXML，只重写改动部分": "Native OOXML, rewrites only changed parts",
    "浏览器端读写（Apache-2.0 核心）": "In-browser read/write (Apache-2.0 core)",
    "命令行读写，无编辑界面": "Command-line read/write, no editing UI", "Pro 包 + 转换后端": "Pro packages + conversion backend",
    "docx4js / mammoth 转换，导出重新生成": "docx4js / mammoth conversion, export regenerated",
    "macOS 桌面版": "macOS desktop app", "金山文档网页版": "Kdocs web app", "Classic 演示页": "Classic demo page",
    "macOS 本地版": "macOS local app", "Docs 社区版 docker": "Docs Community Edition (docker)",
    "GitHub Releases 桌面版": "Desktop app from GitHub Releases", "docx-editor.dev 在线编辑器": "docx-editor.dev online editor",
    "brew / npm 命令行": "brew / npm command line", "next.jitword.com 在线 demo": "next.jitword.com online demo",
    "Docs 社区版 / Desktop 10.0.0": "Docs Community / Desktop 10.0.0",
    "常用": "Common", "一般": "Ordinary", "冷门": "Rare",
    "正确": "Correct", "偏差": "Deviation", "错误": "Wrong", "缺失": "Missing", "可编辑": "Editable", "部分": "Partial",
    "仅保留": "Preserved only", "受损": "Damaged", "不可用": "Unavailable", "保留": "Preserved", "丢失": "Lost",
    "损坏": "Corrupted", "无法导出": "Cannot export", "未体现": "Not reflected", "无法判定": "Undecidable",
    "待复核": "Pending review", "可编辑（约定）": "Editable (by convention)", "显示": "Display", "编辑": "Editing",
    "往返": "Round trip",
}
_dict: dict[str, str] = {}


def load_translations() -> None:
    """Read every finished translation batch into the lookup table."""
    for f in sorted((ROOT / "i18n/en/done").glob("*.json")):
        _dict.update({k: v for k, v in json.loads(f.read_text(encoding="utf-8")).items() if v})
    _dict.update(EXTRA)


def set_lang(lang: str) -> None:
    """Switch the language pages are rendered in.

    @param lang zh or en.
    """
    _state["lang"] = lang


def lang() -> str:
    """Current language.

    @returns zh or en.
    """
    return _state["lang"]


def en() -> bool:
    """Whether pages are rendered in English.

    @returns True for English.
    """
    return _state["lang"] == "en"


def L(zh: str, en_text: str) -> str:
    """Pick fixed wording for the current language.

    @param zh Chinese text.
    @param en_text English text.
    @returns The text in the current language.
    """
    return en_text if en() else zh


def tr(text: str) -> str:
    """Translate text read from the data when rendering English.

    @param text Chinese text.
    @returns The English translation, or the original when none exists or pages are Chinese.
    """
    if not en() or not text:
        return text
    return _dict.get(text) or _dict.get(text.strip()) or text


def missing(texts: list[str]) -> list[str]:
    """Texts without an English translation.

    @param texts Chinese texts.
    @returns Those not in the table.
    """
    return [t for t in texts if t and t not in _dict and t.strip() not in _dict]
