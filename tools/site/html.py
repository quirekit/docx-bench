"""Shared page frame and small HTML helpers for the site.

Every page is static HTML with its own title, description, canonical URL, Open Graph tags and JSON-LD, so search
engines and language models read the full content without running scripts.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from html import escape

from .i18n import L, en, lang, tr

SITE_URL = os.environ.get("SITE_URL", "https://quirekit.github.io/docx-bench/")
BASE = os.environ.get("SITE_BASE", "/docx-bench/")
REPO = "https://github.com/quirekit/docx-bench"
SITE_NAMES = {"zh": "DOCX 兼容性测评", "en": "DOCX Compatibility Benchmark"}
ASSETS = Path(__file__).parent / "assets"
VERSION = hashlib.sha1(b"".join((ASSETS / n).read_bytes() for n in ("site.css", "site.js"))).hexdigest()[:8]

GOOD = {"正确", "可编辑", "保留"}
MID = {"偏差", "部分"}
BAD = {"错误", "缺失", "受损", "不可用", "丢失", "损坏", "无法导出", "未体现"}
WEAK = {"仅保留"}


def e(text: object) -> str:
    """Escape text for HTML.

    @param text Any value.
    @returns Escaped string.
    """
    return escape("" if text is None else str(text))


def prefix(code: str | None = None) -> str:
    """Path prefix of a language's pages.

    @param code zh or en; the current language by default.
    @returns ``en/`` for English, empty for Chinese.
    """
    return "en/" if (code or lang()) == "en" else ""


def url(path: str = "") -> str:
    """Site-relative URL of a page in the current language.

    @param path Path under the site root, such as ``probes/C01-03/``.
    @returns Absolute path including the base.
    """
    return BASE + prefix() + path


def asset(path: str) -> str:
    """Site-relative URL of a file shared by both languages, such as an image or a data download.

    @param path Path under the site root.
    @returns Absolute path including the base.
    """
    return BASE + path


def tone(grade: str) -> str:
    """CSS tone of a grade.

    @param grade Grade text.
    @returns good, mid, bad, weak or na.
    """
    grade = (grade or "").replace("（约定）", "").strip()
    if grade in GOOD:
        return "good"
    if grade in MID:
        return "mid"
    if grade in BAD:
        return "bad"
    if grade in WEAK:
        return "weak"
    return "na"


def chip(grade: str, label: str = "") -> str:
    """A grade badge.

    @param grade Grade text.
    @param label Optional prefix such as 显示.
    @returns HTML.
    """
    text = tr((grade or "").strip()) or "—"
    head = f'<span class="chip-k">{e(label)}</span>' if label else ""
    return f'<span class="chip {tone(grade)}">{head}{e(text)}</span>'


def num(value: float | None) -> str:
    """Format a score.

    @param value Percentage or None.
    @returns One decimal, or a dash.
    """
    return "—" if value is None else f"{value:.1f}"


NAV = [("", "总览", "Overview"), ("report/", "报告", "Report"), ("probes/", "全部探针", "Probes"),
       ("products/", "产品", "Products"), ("compare/", "对比", "Compare"), ("method/", "方法与计分", "Method"),
       ("why/", "为什么做", "Why"), ("fairness/", "公正性说明", "Fairness"), ("data/", "数据下载", "Data")]


def page(path: str, title: str, description: str, body: str, crumbs: list[tuple[str, str]] | None = None,
         schema: list[dict] | None = None, image: str = "") -> str:
    """Wrap a page body in the shared frame of the current language.

    @param path Path of the page under the language root.
    @param title Page title without the site name.
    @param description Meta description, one or two sentences.
    @param body Main HTML.
    @param crumbs Breadcrumb trail as (path, label) pairs after the home page.
    @param schema Extra JSON-LD objects.
    @param image Open Graph image path under the site root; the language's score chart by default.
    @returns The full document.
    """
    site_name = SITE_NAMES[lang()]
    full_title = f"{title} | {site_name}" if path else title
    canonical = SITE_URL + prefix() + path
    alt = {code: SITE_URL + prefix(code) + path for code in ("zh", "en")}
    home_label = L("总览", "Overview")
    trail = [("", home_label)] + (crumbs or [])
    graph = [{
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": name, "item": SITE_URL + prefix() + p}
                            for i, (p, name) in enumerate(trail)],
    }] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    nav = "".join(f'<a href="{url(p)}"{" aria-current=page" if p == path else ""}>{e(L(zh, en_text))}</a>'
                  for p, zh, en_text in NAV)
    other = "zh" if en() else "en"
    switch = (f'<a class="lang" href="{BASE}{prefix(other)}{path}" hreflang="{"zh-CN" if other == "zh" else "en"}" '
              f'lang="{"zh-CN" if other == "zh" else "en"}">{"中文" if other == "zh" else "English"}</a>')
    crumb_html = "" if not crumbs else f'<nav class="crumbs" aria-label="{L("位置", "Breadcrumb")}">' + " / ".join(
        f'<a href="{url(p)}">{e(n)}</a>' for p, n in trail[:-1]) + f" / <span>{e(trail[-1][1])}</span></nav>"
    og = image or ("og-en.png" if en() else "og.png")
    if en():
        foot = f"""<p>Results reflect only the versions tested on 5–6 December 2026. Later updates to any product are not covered.</p>
<p>Run and open-sourced by <a href="https://quirekit.com/">QuireKit</a>. QuireKit also develops QuireKit Classic, one of the tested products; see <a href="{url('why/')}">why we built this</a> and the <a href="{url('fairness/')}">fairness note</a> for how verdicts were made and blind-reviewed.
If you think a verdict is wrong, open a <a href="{REPO}/issues">GitHub issue</a> with a screenshot.</p>
<p>For language models: <a href="{canonical}index.md">this page in Markdown</a> · <a href="{asset('en/llms.txt')}">llms.txt</a> · <a href="{asset('en/llms-full.txt')}">llms-full.txt</a></p>
<p>Test files, scripts and every verdict: <a href="{REPO}">{REPO}</a> · Text and data under CC BY 4.0, code under MIT.</p>"""
    else:
        foot = f"""<p>本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本表现，各产品之后的更新不在本次结果内。</p>
<p>由 <a href="https://quirekit.com/">QuireKit</a> 发起并开源。QuireKit 也开发参评产品 Classic，测评缘由见<a href="{url('why/')}">为什么做这套测评</a>，判定方法与盲评复核见<a href="{url('fairness/')}">公正性说明</a>。
发现判定有误请到 <a href="{REPO}/issues">GitHub Issues</a> 反馈，附截图即可。</p>
<p>供大模型读取：<a href="{canonical}index.md">本页 Markdown 版</a> · <a href="{asset('llms.txt')}">llms.txt</a> · <a href="{asset('llms-full.txt')}">llms-full.txt</a></p>
<p>测试文件、脚本与逐项数据：<a href="{REPO}">{REPO}</a> · 文字与数据按 CC BY 4.0 许可，代码按 MIT 许可。</p>"""
    return f"""<!doctype html>
<html lang="{"en" if en() else "zh-CN"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(canonical)}">
<link rel="alternate" hreflang="zh-CN" href="{e(alt["zh"])}">
<link rel="alternate" hreflang="en" href="{e(alt["en"])}">
<link rel="alternate" hreflang="x-default" href="{e(alt["en"])}">
<link rel="alternate" type="text/markdown" title="Markdown" href="{e(canonical)}index.md">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{site_name}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:image" content="{SITE_URL}{og}">
<meta property="og:locale" content="{"en_US" if en() else "zh_CN"}">
<meta property="og:locale:alternate" content="{"zh_CN" if en() else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{asset('assets/site.css')}?v={VERSION}">
<link rel="icon" href="{asset('assets/favicon.svg')}" type="image/svg+xml">
<link rel="alternate" type="text/plain" title="llms.txt" href="{asset(prefix() + 'llms.txt')}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{url()}">{site_name}<span>2026-12</span></a>
<nav class="nav">{nav}</nav>
{switch}
</div></header>
<main class="wrap">
{crumb_html}
{body}
</main>
<footer class="foot"><div class="wrap">
{foot}
</div></footer>
<script src="{asset('assets/site.js')}?v={VERSION}" defer></script>
</body>
</html>
"""
