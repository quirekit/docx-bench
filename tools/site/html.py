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

SITE_URL = os.environ.get("SITE_URL", "https://quirekit.github.io/docx-bench/")
BASE = os.environ.get("SITE_BASE", "/docx-bench/")
REPO = "https://github.com/quirekit/docx-bench"
SITE_NAME = "DOCX 兼容性测评"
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


def url(path: str = "") -> str:
    """Site-relative URL of a page.

    @param path Path under the site root, such as ``probes/C01-03/``.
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
    text = (grade or "").strip() or "—"
    prefix = f'<span class="chip-k">{e(label)}</span>' if label else ""
    return f'<span class="chip {tone(grade)}">{prefix}{e(text)}</span>'


def num(value: float | None) -> str:
    """Format a score.

    @param value Percentage or None.
    @returns One decimal, or a dash.
    """
    return "—" if value is None else f"{value:.1f}"


NAV = [("", "总览"), ("report/", "报告"), ("probes/", "全部探针"), ("products/", "产品"), ("compare/", "对比"),
       ("method/", "方法与计分"), ("fairness/", "公正性说明"), ("data/", "数据下载")]


def page(path: str, title: str, description: str, body: str, crumbs: list[tuple[str, str]] | None = None,
         schema: list[dict] | None = None, image: str = "og.png") -> str:
    """Wrap a page body in the shared frame.

    @param path Path of the page under the site root.
    @param title Page title without the site name.
    @param description Meta description, one or two sentences.
    @param body Main HTML.
    @param crumbs Breadcrumb trail as (path, label) pairs after the home page.
    @param schema Extra JSON-LD objects.
    @param image Open Graph image path under the site root.
    @returns The full document.
    """
    full_title = f"{title} | {SITE_NAME}" if path else title
    canonical = SITE_URL + path
    trail = [("", "总览")] + (crumbs or [])
    graph = [{
        "@type": "BreadcrumbList",
        "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": name, "item": SITE_URL + p}
                            for i, (p, name) in enumerate(trail)],
    }] + (schema or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    nav = "".join(f'<a href="{url(p)}"{" aria-current=page" if p == path else ""}>{e(n)}</a>' for p, n in NAV)
    crumb_html = "" if not crumbs else '<nav class="crumbs" aria-label="位置">' + " / ".join(
        f'<a href="{url(p)}">{e(n)}</a>' for p, n in trail[:-1]) + f" / <span>{e(trail[-1][1])}</span></nav>"
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(canonical)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(canonical)}">
<meta property="og:image" content="{SITE_URL}{image}">
<meta property="og:locale" content="zh_CN">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{url('assets/site.css')}?v={VERSION}">
<link rel="icon" href="{url('assets/favicon.svg')}" type="image/svg+xml">
<link rel="alternate" type="text/plain" title="llms.txt" href="{url('llms.txt')}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{url()}">DOCX 兼容性测评<span>2026-12</span></a>
<nav class="nav">{nav}</nav>
</div></header>
<main class="wrap">
{crumb_html}
{body}
</main>
<footer class="foot"><div class="wrap">
<p>本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本表现，各产品之后的更新不在本次结果内。</p>
<p>由 <a href="https://quirekit.com/">QuireKit</a> 发起并开源，测评方同时开发参评产品 QuireKit Classic，利益关系与公正做法见<a href="{url('fairness/')}">公正性说明</a>。
发现判定有误请到 <a href="{REPO}/issues">GitHub Issues</a> 反馈，附截图即可。</p>
<p>测试文件、脚本与逐项数据：<a href="{REPO}">{REPO}</a> · 文字与数据按 CC BY 4.0 许可，代码按 MIT 许可。</p>
</div></footer>
<script src="{url('assets/site.js')}?v={VERSION}" defer></script>
</body>
</html>
"""
