"""Page bodies of the report site."""
from __future__ import annotations

import posixpath
import re
from pathlib import Path

import markdown

from . import content
from .data import DISPLAY_CREDIT, EDIT_CREDIT, PRODUCTS, ROOT, RT_CREDIT, TIERS, Probe, Product, Round
from .html import REPO, chip, e, num, page, tone, url

NAMES = {p.id: p.name for p in PRODUCTS}


def ranked(rnd: Round) -> list[Product]:
    """Products ordered by total score, then display score.

    @param rnd Round.
    @returns Products.
    """
    s = rnd.scores["products"]
    return sorted(PRODUCTS, key=lambda p: (-(s.get(p.id, {}).get("总分") or 0), -(s.get(p.id, {}).get("显示") or 0)))


def plink(probe: Probe, anchor: str = "") -> str:
    """Link to a probe page.

    @param probe Probe.
    @param anchor Optional product anchor.
    @returns HTML.
    """
    return f'<a href="{url(f"probes/{probe.id}/")}{"#" + anchor if anchor else ""}">{e(probe.id)} {e(probe.name)}</a>'


def tier_chip(probe: Probe) -> str:
    """Badge of a probe's weight tier.

    @param probe Probe.
    @returns HTML.
    """
    return f'<span class="tier t{probe.weight}">{e(probe.tier)}</span>'


def edit_grade(probe: Probe, pid: str) -> str:
    """Edit grade used for scoring: the interface grade, lowered to 部分 when the export lost the change.

    @param probe Probe.
    @param pid Product id.
    @returns Grade text.
    """
    if pid == "wps":
        return "可编辑（约定）" if probe.display.get("wps") else ""
    grade = (probe.edit.get(pid) or {}).get("编辑", "")
    check = (probe.export.get(pid) or {}).get("导出核对", "")
    if grade == "可编辑" and check in ("部分", "未体现"):
        return "部分"
    return grade


def score_table(rnd: Round, products: list[Product] | None = None) -> str:
    """The overall score table.

    @param rnd Round.
    @param products Rows to show; all ranked products by default.
    @returns HTML.
    """
    s = rnd.scores["products"]
    head = "<tr><th>#</th><th>产品</th><th>总分</th><th>显示</th><th>编辑</th><th>往返</th><th>显示·常用</th><th>显示·一般</th><th>显示·冷门</th><th>版本</th></tr>"
    body = []
    for i, p in enumerate(products or ranked(rnd), start=1):
        v = s.get(p.id, {})
        total = v.get("总分")
        star = "*" if v.get("inherited") else ""
        bar = f'<span class="bar" style="--w:{total or 0:.1f}%"></span>' if total else ""
        body.append(
            f'<tr><td>{i}</td><td><a href="{url(f"products/{p.id}/")}">{e(p.name)}</a></td>'
            f'<td class="score">{bar}<b>{num(total)}{star}</b></td><td>{num(v.get("显示"))}</td>'
            f'<td>{num(v.get("编辑"))}{star}</td><td>{num(v.get("往返"))}</td><td>{num(v.get("显示-常用"))}</td>'
            f'<td>{num(v.get("显示-一般"))}</td><td>{num(v.get("显示-冷门"))}</td><td class="muted">{e(p.version)}</td></tr>')
    return f'<div class="scroll"><table class="scores">{head}{"".join(body)}</table></div>'


def home(rnd: Round) -> str:
    """Overview page.

    @param rnd Round.
    @returns Document.
    """
    counts = {t: sum(p.weight == t for p in rnd.probes) for t in TIERS}
    body = f"""
<section class="hero">
<p class="eyebrow">第一轮 · 测试时间 2026-12-05 至 2026-12-06</p>
<h1>13 款编辑器打开同一批 Word 文档，<br>显示、编辑、保存后谁还完好？</h1>
<p class="lead">{e(content.SUMMARY)}</p>
<p class="note">结果只代表测试当时各产品的版本。各产品之后的更新不在本次结果内，以后各轮测评会重新测。</p>
<div class="stats">
<div><b>{len(rnd.probes)}</b><span>个特性探针</span></div>
<div><b>13</b><span>款产品</span></div>
<div><b>{counts[3]} / {counts[2]} / {counts[1]}</b><span>常用 / 一般 / 冷门</span></div>
<div><b>5 : 3 : 2</b><span>显示 : 编辑 : 往返</span></div>
</div>
</section>
<h2 id="scores">总分</h2>
<p>每个维度满分 100。探针按常用 3、一般 2、冷门 1 加权；正确、可编辑、保留记满分，偏差、部分记一半。编辑只比较每个产品都测过的 {len(rnd.scores["shared"])} 个常用探针。
点产品名看它的每一项扣分和原因。计分口径见<a href="{url("method/")}">方法与计分</a>。</p>
{score_table(rnd)}
<p class="muted small">* Euro-Office 是 ONLYOFFICE 的分支，编辑只抽样 9 项，全部与 ONLYOFFICE 一致，编辑分沿用 ONLYOFFICE。WPS 桌面版作为成熟办公软件的对照线，编辑按约定记满分，不逐项操作。
OfficeCLI 没有编辑界面，编辑用的是命令行。</p>
<h2>主要发现</h2>
{content.findings_html(rnd)}
<h2>怎么读这份测评</h2>
<div class="cards">
<a class="card" href="{url("probes/")}"><b>全部探针</b><span>{len(rnd.probes)} 个探针 × 13 款产品的判定矩阵，点任意格子看截图与原因。</span></a>
<a class="card" href="{url("compare/")}"><b>两两对比</b><span>任选两款产品，逐项看谁对谁错、差在哪里。</span></a>
<a class="card" href="{url("method/")}"><b>方法与计分</b><span>常用、一般、冷门分别包含哪些探针，判定标准与计分公式。</span></a>
<a class="card" href="{url("fairness/")}"><b>公正性说明</b><span>测评方也开发参评产品，我们怎样保证结果客观，以及盲评复核结果。</span></a>
<a class="card" href="{url("report/")}"><b>完整报告</b><span>结论、典型差异对比图、各产品要点与内核溯源。</span></a>
<a class="card" href="{url("data/")}"><b>数据下载</b><span>逐项判定 CSV / JSON、测试文件与全部脚本，可自行复算。</span></a>
</div>
"""
    schema = [{
        "@type": "Dataset",
        "name": "DOCX 兼容性测评 2026-12（13 款编辑器）",
        "description": content.SUMMARY,
        "url": url(),
        "creator": {"@type": "Organization", "name": "QuireKit", "url": "https://quirekit.com/"},
        "datePublished": "2026-12-07",
        "temporalCoverage": "2026-12-05/2026-12-06",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "keywords": ["DOCX", "Word 兼容性", "在线文档", "文档编辑器", "WPS", "LibreOffice", "ONLYOFFICE", "测评"],
        "isAccessibleForFree": True,
        "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv",
                          "contentUrl": f"{content.SITE}data/{rnd.date}/all.csv"},
                         {"@type": "DataDownload", "encodingFormat": "application/json",
                          "contentUrl": f"{content.SITE}data/{rnd.date}/all.json"}],
    }]
    return page("", "DOCX 兼容性测评 2026：13 款文档编辑器的显示、编辑与往返对比", content.SUMMARY, body, schema=schema)


def rewrite_links(html: str, source: Path) -> str:
    """Point relative Markdown links at the site or the repository.

    @param html Rendered Markdown.
    @param source Markdown file the links are relative to.
    @returns HTML with rewritten href and src attributes.
    """
    folder = source.parent.relative_to(ROOT).as_posix()

    def fix(m: re.Match) -> str:
        attr, target = m.group(1), m.group(2)
        if re.match(r"^(https?:|#|mailto:)", target):
            return m.group(0)
        path = posixpath.normpath(posixpath.join(folder, target))
        if attr == "src" and "report-figures/" in path:
            return f'src="{url("img/figures/" + Path(path).stem + ".webp")}"'
        kind = "tree" if path.endswith("/") or "." not in Path(path).name else "blob"
        return f'{attr}="{REPO}/{kind}/main/{path}"'
    return re.sub(r'(href|src)="([^"]+)"', fix, html)


def md(path: Path, drop_title: bool = True) -> str:
    """Render a repository Markdown file.

    @param path File.
    @param drop_title Remove the leading # heading.
    @returns HTML.
    """
    text = path.read_text(encoding="utf-8")
    if drop_title:
        text = re.sub(r"\A# .*\n", "", text)
    html = markdown.markdown(text, extensions=["tables", "toc", "sane_lists"])
    return rewrite_links(html, path)


def report_page(rnd: Round) -> str:
    """The full written report.

    @param rnd Round.
    @returns Document.
    """
    body = f'<h1>DOCX 兼容性测评报告（{rnd.date} 第一轮）</h1><article class="prose">{md(rnd.results / "report.zh-CN.md")}</article>'
    return page("report/", f"DOCX 兼容性测评报告（{rnd.date} 第一轮）",
                "13 款文档编辑器 DOCX 兼容性测评的完整报告：结论、总分、典型差异对比图、各产品要点、内核溯源与编辑导出核对。",
                body, [("report/", "报告")], [{"@type": "Report", "name": "DOCX 兼容性测评报告", "datePublished": "2026-12-07"}])


def method(rnd: Round) -> str:
    """Method, tiers and scoring.

    @param rnd Round.
    @returns Document.
    """
    tiers = []
    for t, name in TIERS.items():
        items = [p for p in rnd.probes if p.weight == t]
        lis = "".join(f'<li>{plink(p)}<span class="muted"> · {e(p.category_name)}</span></li>' for p in items)
        tiers.append(f'<section class="tierlist"><h3 id="tier-{t}">{e(name)}（权重 {t}，{len(items)} 个）</h3>'
                     f'<p class="muted">{e(content.TIER_MEANING[t])}</p><ul class="cols">{lis}</ul></section>')
    body = f"""<h1>测评方法与计分</h1>
<nav class="toc"><a href="#tiers">常用、一般、冷门</a><a href="#grades">判定等级</a><a href="#formula">计分公式</a><a href="#method">完整方法</a><a href="#judging">判定细则</a></nav>
<h2 id="tiers">常用、一般、冷门分别是哪些</h2>
<p>每个探针按真实文档里出现的频率标一个权重。下面列出每一档的全部探针，点进去能看到这个探针在各产品里的截图和判定。</p>
{"".join(tiers)}
<h2 id="grades">判定等级</h2>
{content.GRADES_HTML}
<h2 id="formula">计分公式</h2>
{content.FORMULA_HTML.format(shared=len(rnd.scores["shared"]))}
<h2 id="method">完整方法</h2>
<article class="prose">{md(ROOT / "METHODOLOGY.zh-CN.md")}</article>
<h2 id="judging">判定细则</h2>
<article class="prose">{md(ROOT / "JUDGING.zh-CN.md")}</article>
"""
    return page("method/", "测评方法与计分：常用、一般、冷门探针清单与判定标准",
                "DOCX 兼容性测评的方法：121 个特性探针按常用、一般、冷门分档的完整清单，显示、编辑、往返的判定等级与 5:3:2 计分公式。",
                body, [("method/", "方法与计分")])


MATRIX_DIMS = [("display", "显示", lambda p, pid: (p.display.get(pid) or {}).get("显示", "")),
               ("edit", "编辑", edit_grade),
               ("rt", "往返", lambda p, pid: rt_grade(p, pid))]


def rt_grade(probe: Probe, pid: str) -> str:
    """Worse of the two round-trip grades.

    @param probe Probe.
    @param pid Product id.
    @returns Grade text.
    """
    row = probe.display.get(pid) or {}
    grades = [row.get("往返-原样", ""), row.get("往返-编辑", "")]
    known = [g for g in grades if g in RT_CREDIT]
    return min(known, key=lambda g: RT_CREDIT[g]) if known else (grades[0] or "")


def probe_index(rnd: Round) -> str:
    """Matrix of every probe and product.

    @param rnd Round.
    @returns Document.
    """
    products = ranked(rnd)
    tabs, panels = [], []
    for i, (key, label, grade) in enumerate(MATRIX_DIMS):
        tabs.append(f'<button role="tab" data-tab="{key}" aria-selected="{str(i == 0).lower()}">{label}</button>')
        head = "<tr><th>探针</th><th>层级</th>" + "".join(
            f'<th class="vh"><a href="{url(f"products/{p.id}/")}"><span>{e(p.name)}</span></a></th>' for p in products) + "</tr>"
        rows, last = [], None
        for probe in rnd.probes:
            if probe.category != last:
                rows.append(f'<tr class="cat"><th colspan="{len(products) + 2}">{e(probe.category)} {e(probe.category_name)}</th></tr>')
                last = probe.category
            cells = []
            for p in products:
                g = grade(probe, p.id)
                cells.append(f'<td class="cell {tone(g.replace("（约定）", ""))}"><a href="{url(f"probes/{probe.id}/")}#{p.id}" '
                             f'title="{e(p.name)}：{e(g or "未测")}">{e(g[:2] if g else "")}</a></td>')
            rows.append(f'<tr><th class="pn">{plink(probe)}</th><td>{tier_chip(probe)}</td>{"".join(cells)}</tr>')
        panels.append(f'<div class="panel" data-panel="{key}"{"" if i == 0 else " hidden"}><div class="scroll"><table class="matrix">{head}{"".join(rows)}</table></div></div>')
    body = f"""<h1>全部 {len(rnd.probes)} 个探针的判定矩阵</h1>
<p>每行一个探针，每列一个产品，按总分排列。绿色为正确、可编辑或保留，黄色为偏差或部分，红色为错误、缺失、受损或丢失，灰色为只能保留不能修改，空白为未测或待复核。
点格子跳到该探针页面里这个产品的截图与原因。编辑列已按导出核对降级：界面里改成了，但导出的文件没带上改动的，记为“部分”。</p>
<div class="tabs" role="tablist">{"".join(tabs)}</div>
{"".join(panels)}"""
    return page("probes/", f"{len(rnd.probes)} 个 DOCX 特性探针 × 13 款编辑器判定矩阵",
                "121 个 Word 特性探针在 WPS、LibreOffice、ONLYOFFICE、QuireKit Classic 等 13 款编辑器里的显示、编辑、往返判定总表，每格可点开看截图与原因。",
                body, [("probes/", "全部探针")])


def figure(shots: list, caption: str, cls: str = "", tags: list[str] | None = None) -> str:
    """A row of screenshots, each with a small label in its corner.

    @param shots (src, width, height, label) tuples.
    @param caption Caption.
    @param cls Extra class.
    @param tags Label per shot; defaults to the shot's own label.
    @returns HTML.
    """
    if not shots:
        return ""
    tags = tags or [label for *_, label in shots]
    imgs = "".join(f'<a href="{src}" class="zoom"><span class="tag">{e(tag)}</span><img src="{src}" width="{w}" height="{h}" '
                   f'loading="lazy" decoding="async" alt="{e(caption)} {e(tag)}"></a>'
                   for (src, w, h, _), tag in zip(shots, tags))
    return f'<figure class="shots {cls}">{imgs}<figcaption>{e(caption)}</figcaption></figure>'


def display_figure(shots: dict, probe: Probe, product: Product, caption: str) -> str:
    """Word's reference page beside the product's page, so each verdict can be checked at a glance.

    @param shots Screenshots from build.images.
    @param probe Probe.
    @param product Product.
    @param caption Caption.
    @returns HTML.
    """
    own = shots["pages"].get((product.id, probe.id), [])
    if not own:
        return ""
    ref = shots["word"].get(probe.id, [])[:1]
    tags = ["Word 参考"] * len(ref) + [f"{product.name} {label}" for *_, label in own]
    return figure(ref + own, caption + "，左为 Word 参考（点图放大）", "pair", tags)


def probe_page(rnd: Round, probe: Probe, shots: dict) -> str:
    """One probe across every product.

    @param rnd Round.
    @param probe Probe.
    @param shots Screenshots from build.images.
    @returns Document.
    """
    products = ranked(rnd)
    idx = rnd.probes.index(probe)
    prev_p = rnd.probes[idx - 1] if idx else None
    next_p = rnd.probes[idx + 1] if idx + 1 < len(rnd.probes) else None
    summary_rows, sections = [], []
    for p in products:
        d = probe.display.get(p.id) or {}
        ed = probe.edit.get(p.id) or {}
        ex = probe.export.get(p.id) or {}
        eg = edit_grade(probe, p.id)
        summary_rows.append(
            f'<tr><td><a href="#{p.id}">{e(p.name)}</a></td><td>{chip(d.get("显示", ""))}</td><td>{chip(eg)}</td>'
            f'<td>{chip(d.get("往返-原样", ""))}</td><td>{chip(d.get("往返-编辑", ""))}</td></tr>')
        notes = []
        if d.get("说明"):
            notes.append(f'<p><b>显示与往返</b>：{e(d["说明"])}</p>')
        if ed.get("说明"):
            notes.append(f'<p><b>编辑操作</b>（界面判定 {e(ed.get("编辑"))}）：{e(ed["说明"])}</p>')
        if ex.get("说明"):
            notes.append(f'<p><b>导出核对</b>（{e(ex.get("导出核对"))}）：{e(ex["说明"])}</p>')
        for k in probe.kernel.get(p.id, []):
            notes.append(f'<p><b>内核抽样·{e(k["维度"])}</b>：{e(k["说明"])}</p>')
        if p.id == "wps" and d:
            notes.append('<p class="muted">WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。</p>')
        page_label = f'{p.name} 显示（{d.get("页码", "")}）' if d.get("页码") else f"{p.name} 显示"
        sections.append(
            f'<section class="product" id="{p.id}"><h3><a href="{url(f"products/{p.id}/")}">{e(p.name)}</a> '
            f'<span class="ver">{e(p.version)}</span></h3>'
            f'<div class="chips">{chip(d.get("显示", ""), "显示")}{chip(eg, "编辑")}{chip(d.get("往返-原样", ""), "往返·原样")}'
            f'{chip(d.get("往返-编辑", ""), "往返·编辑后")}</div>{"".join(notes) or "<p class=muted>本探针未测。</p>"}'
            f'{display_figure(shots, probe, p, page_label)}'
            f'{figure(shots["edit"].get((p.id, probe.id), []), f"{p.name} 编辑前 / 编辑后（点图放大）", "edit", ["编辑前", "编辑后"])}</section>')
    nav = '<nav class="pager">' + (f'<a href="{url(f"probes/{prev_p.id}/")}">← {e(prev_p.id)} {e(prev_p.name)}</a>' if prev_p else "<span></span>") \
        + (f'<a href="{url(f"probes/{next_p.id}/")}">{e(next_p.id)} {e(next_p.name)} →</a>' if next_p else "") + "</nav>"
    good = [p.name for p in products if (probe.display.get(p.id) or {}).get("显示") == "正确"]
    desc = (f"Word 的{probe.name}（{probe.id}）在 13 款编辑器里的显示、编辑与往返对比：{'、'.join(good[:6]) or '没有产品'}"
            f"{'等' if len(good) > 6 else ''}显示正确。附截图与逐项原因。")
    body = f"""<p class="eyebrow">{e(probe.category)} {e(probe.category_name)} · {tier_chip(probe)}</p>
<h1>{e(probe.id)} {e(probe.name)}</h1>
<dl class="meta">
<dt>显示看什么</dt><dd>{e(probe.check or "与 Word 打开后的样子一致")}</dd>
<dt>编辑操作</dt><dd>{e(probe.op)}</dd>
<dt>测试文件</dt><dd><a href="{REPO}/tree/main/documents/probes/docx">documents/probes/docx/{e(probe.category)}-{e(probe.category_name)}.docx</a></dd>
</dl>
{figure(shots["word"].get(probe.id, []), "Microsoft Word 16.115.2 参考渲染（点图放大）", "ref", ["Word 参考 " + x[3] for x in shots["word"].get(probe.id, [])])}
<h2>各产品判定</h2>
<div class="scroll"><table class="sum"><tr><th>产品</th><th>显示</th><th>编辑</th><th>往返·原样</th><th>往返·编辑后</th></tr>{"".join(summary_rows)}</table></div>
<p class="muted small">编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。</p>
{"".join(sections)}
{nav}"""
    schema = [{"@type": "TechArticle", "headline": f"{probe.id} {probe.name}：13 款编辑器 DOCX 兼容性对比",
               "about": probe.name, "datePublished": "2026-12-07", "inLanguage": "zh-CN"}]
    return page(f"probes/{probe.id}/", f"{probe.id} {probe.name}：WPS、LibreOffice、ONLYOFFICE 等 13 款编辑器对比", desc,
                body, [("probes/", "全部探针"), (f"probes/{probe.id}/", f"{probe.id} {probe.name}")], schema)


def deductions(rnd: Round, product: Product) -> str:
    """Every probe where a product did not earn full marks, by dimension.

    @param rnd Round.
    @param product Product.
    @returns HTML.
    """
    out = []
    dims = [("显示", lambda p: (p.display.get(product.id) or {}).get("显示", ""), DISPLAY_CREDIT,
             lambda p: (p.display.get(product.id) or {}).get("说明", "")),
            ("编辑", lambda p: edit_grade(p, product.id) if product.id != "wps" else "", EDIT_CREDIT,
             lambda p: "；".join(x for x in [(p.edit.get(product.id) or {}).get("说明", ""),
                                             ("导出核对：" + (p.export.get(product.id) or {}).get("说明", ""))
                                             if (p.export.get(product.id) or {}).get("导出核对") in ("部分", "未体现") else ""] if x)),
            ("往返", lambda p: rt_grade(p, product.id), RT_CREDIT, lambda p: (p.display.get(product.id) or {}).get("说明", ""))]
    for name, grade, credit, note in dims:
        items = [p for p in rnd.probes if grade(p) in credit and credit[grade(p)] < 1]
        full = sum(1 for p in rnd.probes if credit.get(grade(p)) == 1)
        rows = "".join(f'<tr><td>{plink(p, product.id)}</td><td>{tier_chip(p)}</td><td>{chip(grade(p))}</td>'
                       f'<td class="why">{e(note(p))}</td></tr>'
                       for p in sorted(items, key=lambda p: (-p.weight, credit[grade(p)], p.id)))
        out.append(f'<h2 id="{name}">{name}扣分项（{len(items)} 项未得满分，{full} 项满分）</h2>'
                   + (f'<div class="scroll"><table class="ded"><tr><th>探针</th><th>层级</th><th>判定</th><th>原因</th></tr>{rows}</table></div>'
                      if items else "<p>没有扣分项。</p>"))
    return "".join(out)


def product_index(rnd: Round) -> str:
    """List of products.

    @param rnd Round.
    @returns Document.
    """
    rows = "".join(f'<tr><td><a href="{url(f"products/{p.id}/")}">{e(p.name)}</a></td><td>{e(p.kind)}</td><td>{e(p.version)}</td>'
                   f'<td>{e(p.engine)}</td><td>{e(p.entry)}</td></tr>' for p in ranked(rnd))
    body = f"""<h1>参评产品</h1>
<p>按总分排列。层次：标杆是成熟办公软件，作为对照线；同类是这一轮新出现的开源与 AI 编辑器；溯源是复用成熟内核的产品，只抽样核对与原内核是否一致。
版本均为 2026-12-05 至 2026-12-06 测试时的版本。</p>
<div class="scroll"><table><tr><th>产品</th><th>层次</th><th>测试版本</th><th>DOCX 读写由谁完成</th><th>测试入口</th></tr>{rows}</table></div>
<p class="muted small">参考：Microsoft Word for Mac 16.115.2，macOS 26.5.2。永中 Office 没有 macOS 桌面版，本轮未测。</p>"""
    return page("products/", "参评的 13 款 DOCX 编辑器与测试版本",
                "参与 DOCX 兼容性测评的 13 款编辑器：WPS、LibreOffice、ONLYOFFICE、QuireKit Classic、WordCraft、MROffice、GenOffice、docx-editor、OfficeCLI、Univer、JitWord 等的测试版本与入口。",
                body, [("products/", "产品")])


def product_page(rnd: Round, product: Product) -> str:
    """One product with all its deductions.

    @param rnd Round.
    @param product Product.
    @returns Document.
    """
    rank = [p.id for p in ranked(rnd)].index(product.id) + 1
    others = "".join(f'<a href="{url(f"compare/{a}-vs-{b}/")}">{e(NAMES[o])}</a>'
                     for o in [p.id for p in ranked(rnd) if p.id != product.id]
                     for a, b in [tuple(x.id for x in PRODUCTS if x.id in (product.id, o))])
    note = content.PRODUCT_NOTES.get(product.id, "")
    body = f"""<p class="eyebrow">{e(product.kind)} · 总分第 {rank} 名</p>
<h1>{e(product.name)} 的 DOCX 兼容性测评结果</h1>
<dl class="meta">
<dt>测试版本</dt><dd>{e(product.version)}（2026-12-05 至 2026-12-06 测试）</dd>
<dt>测试入口</dt><dd>{e(product.entry)}</dd>
<dt>DOCX 读写</dt><dd>{e(product.engine)}</dd>
<dt>项目地址</dt><dd><a href="{e(product.url)}" rel="nofollow noopener">{e(product.url)}</a></dd>
</dl>
{score_table(rnd, [product])}
{f'<p>{e(note)}</p>' if note else ''}
<p class="note">结果只代表测试时的版本。{e(product.name)} 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 <a href="{REPO}/issues">GitHub Issues</a> 反馈。</p>
<nav class="toc"><a href="#显示">显示扣分</a><a href="#编辑">编辑扣分</a><a href="#往返">往返扣分</a></nav>
{deductions(rnd, product)}
<h2>与其他产品逐项对比</h2>
<p class="pills">{others}</p>"""
    s = rnd.scores["products"].get(product.id, {})
    desc = (f"{product.name} {product.version} 在 121 个 Word 特性探针上的 DOCX 兼容性测评：总分 {num(s.get('总分'))}，"
            f"显示 {num(s.get('显示'))}、编辑 {num(s.get('编辑'))}、往返 {num(s.get('往返'))}，列出每一项扣分与原因。")
    return page(f"products/{product.id}/", f"{product.name} DOCX 兼容性测评：总分、扣分项与原因", desc, body,
                [("products/", "产品"), (f"products/{product.id}/", product.name)],
                [{"@type": "Review", "itemReviewed": {"@type": "SoftwareApplication", "name": product.name,
                                                      "softwareVersion": product.version, "applicationCategory": "文档编辑器"},
                  "author": {"@type": "Organization", "name": "QuireKit"}, "datePublished": "2026-12-07",
                  "reviewBody": desc}])


def compare_index(rnd: Round) -> str:
    """Pair picker.

    @param rnd Round.
    @returns Document.
    """
    order = [p.id for p in PRODUCTS]
    options = "".join(f'<option value="{p.id}">{e(p.name)}</option>' for p in ranked(rnd))
    links = []
    for p in ranked(rnd):
        items = "".join(f'<a href="{url(f"compare/{a}-vs-{b}/")}">{e(NAMES[o.id])}</a>'
                        for o in ranked(rnd) if o.id != p.id
                        for a, b in [sorted((p.id, o.id), key=order.index)])
        links.append(f"<h3>{e(p.name)} 对比</h3><p class='pills'>{items}</p>")
    body = f"""<h1>两两对比</h1>
<p>任选两款产品，逐项看两者判定不同的探针，以及各自的截图与原因。</p>
<form class="picker" data-order="{",".join(order)}" data-base="{url("compare/")}">
<select name="a">{options}</select><span>对比</span><select name="b">{options.replace('value="kdocs"', 'value="kdocs" selected')}</select>
<button type="submit">查看</button></form>
{"".join(links)}"""
    return page("compare/", "DOCX 编辑器两两对比：WPS、LibreOffice、ONLYOFFICE 等逐项差异",
                "任选两款文档编辑器，逐项对比 121 个 Word 特性的显示、编辑与往返判定差异。", body, [("compare/", "对比")])


def compare_pair(rnd: Round, a: Product, b: Product) -> str:
    """Pairwise comparison page.

    @param rnd Round.
    @param a First product.
    @param b Second product.
    @returns Document.
    """
    credit = [DISPLAY_CREDIT, EDIT_CREDIT, RT_CREDIT]
    rows, wins = [], {a.id: 0, b.id: 0}
    for probe in rnd.probes:
        ga = [g(probe, a.id) for _, _, g in MATRIX_DIMS]
        gb = [g(probe, b.id) for _, _, g in MATRIX_DIMS]
        diff = []
        for i in range(3):
            ca = credit[i].get(ga[i].replace("（约定）", ""))
            cb = credit[i].get(gb[i].replace("（约定）", ""))
            if ca is not None and cb is not None and ca != cb:
                diff.append(i)
                wins[a.id if ca > cb else b.id] += probe.weight
        if diff:
            cells = "".join(f'<td>{chip(ga[i]) if i in diff else "<span class=muted>同</span>"}</td>'
                            f'<td>{chip(gb[i]) if i in diff else ""}</td>' for i in range(3))
            rows.append(f'<tr><td>{plink(probe)}</td><td>{tier_chip(probe)}</td>{cells}</tr>')
    s = rnd.scores["products"]
    head = (f'<tr><th rowspan="2">探针</th><th rowspan="2">层级</th><th colspan="2">显示</th><th colspan="2">编辑</th><th colspan="2">往返</th></tr>'
            f'<tr>{"".join(f"<th>{e(a.name)}</th><th>{e(b.name)}</th>" for _ in range(3))}</tr>')
    body = f"""<h1>{e(a.name)} 与 {e(b.name)} 的 DOCX 兼容性对比</h1>
{score_table(rnd, [a, b])}
<p>下表只列两者判定不同的探针（{len(rows)} 个），按维度标出各自的等级；相同的维度标“同”。
加权计，{e(a.name)} 领先 {wins[a.id]} 分权重，{e(b.name)} 领先 {wins[b.id]} 分权重。点探针名看两者的截图与原因。测试时间 2026-12-05 至 2026-12-06。</p>
<div class="scroll"><table class="cmp">{head}{"".join(rows)}</table></div>
<p class="pills"><a href="{url(f"products/{a.id}/")}">{e(a.name)} 全部扣分项</a><a href="{url(f"products/{b.id}/")}">{e(b.name)} 全部扣分项</a><a href="{url("compare/")}">换一组对比</a></p>"""
    desc = (f"{a.name} 和 {b.name} 打开同一批 Word 文档的逐项对比：总分 {num(s.get(a.id, {}).get('总分'))} 对 "
            f"{num(s.get(b.id, {}).get('总分'))}，{len(rows)} 个特性判定不同，附截图与原因。")
    return page(f"compare/{a.id}-vs-{b.id}/", f"{a.name} vs {b.name}：DOCX 兼容性逐项对比", desc, body,
                [("compare/", "对比"), (f"compare/{a.id}-vs-{b.id}/", f"{a.name} vs {b.name}")])


def data_page(rnd: Round) -> str:
    """Downloads.

    @param rnd Round.
    @returns Document.
    """
    base = url(f"data/{rnd.date}/")
    body = f"""<h1>数据下载与复现</h1>
<p>所有判定、分数与测试文件都公开，可以按自己的口径重算，或用同一批文件复测。</p>
<ul>
<li><a href="{base}all.csv">all.csv</a> / <a href="{base}all.json">all.json</a>：每个探针 × 每个产品一行，含显示、编辑、往返、导出核对的等级与说明。</li>
<li><a href="{base}scores.json">scores.json</a>：总分与分维度、分层级得分。</li>
<li><a href="{base}catalog.yaml">catalog.yaml</a>：探针清单，含权重、显示要点与编辑操作。</li>
<li>原始判定表：<code>verdicts/</code>（显示与往返）、<code>edit/</code>（编辑）、<code>edit-check/</code>（导出核对）、<code>kernel-check/</code>（内核抽样），见<a href="{REPO}/tree/main/results/{rnd.date}">仓库</a>。</li>
<li>测试文件：<a href="{REPO}/tree/main/documents/probes/docx">documents/probes/docx</a>，17 份分类文档，每个探针独占一页，均由 Word 保存。</li>
<li>脚本：<a href="{REPO}/tree/main/tools">tools/</a>，包括出图、编辑操作、导出核对断言、计分与本站生成。</li>
</ul>
<p>许可：文字与数据 CC BY 4.0，引用请注明“QuireKit DOCX 兼容性测评 2026-12”并附链接；代码 MIT。</p>"""
    return page("data/", "数据下载：DOCX 兼容性测评逐项判定与测试文件",
                "下载 DOCX 兼容性测评的全部逐项判定（CSV/JSON）、分数、探针清单与测试文件，自行复算或复测。", body,
                [("data/", "数据下载")])
