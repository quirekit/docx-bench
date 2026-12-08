"""Page bodies of the report site."""
from __future__ import annotations

import posixpath
import re
from pathlib import Path

import markdown

from . import content
from .data import DISPLAY_CREDIT, EDIT_CREDIT, PRODUCTS, ROOT, RT_CREDIT, TIERS, Probe, Product, Round
from .html import REPO, asset, chip, e, num, page, tone, url
from .i18n import L, en, lang as lang_code, tr


def nm(product: Product) -> str:
    """Product name in the current language.

    @param product Product.
    @returns Name.
    """
    return tr(product.name)


def pn(probe: Probe) -> str:
    """Probe name in the current language.

    @param probe Probe.
    @returns Name.
    """
    return tr(probe.name)


NAMES = {p.id: p for p in PRODUCTS}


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
    return f'<a href="{url(f"probes/{probe.id}/")}{"#" + anchor if anchor else ""}">{e(probe.id)} {e(pn(probe))}</a>'


def tier_chip(probe: Probe) -> str:
    """Badge of a probe's weight tier.

    @param probe Probe.
    @returns HTML.
    """
    return f'<span class="tier t{probe.weight}">{e(tr(probe.tier))}</span>'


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
    head = L("<tr><th>#</th><th>产品</th><th>总分</th><th>显示</th><th>编辑</th><th>往返</th><th>显示·常用</th><th>显示·一般</th><th>显示·冷门</th><th>版本</th></tr>",
             "<tr><th>#</th><th>Editor</th><th>Total</th><th>Display</th><th>Editing</th><th>Round trip</th><th>Display · common</th><th>Display · ordinary</th><th>Display · rare</th><th>Version</th></tr>")
    body = []
    for i, p in enumerate(products or ranked(rnd), start=1):
        v = s.get(p.id, {})
        total = v.get("总分")
        star = "*" if v.get("inherited") else ""
        bar = f'<span class="bar" style="--w:{total or 0:.1f}%"></span>' if total else ""
        body.append(
            f'<tr><td>{i}</td><td><a href="{url(f"products/{p.id}/")}">{e(nm(p))}</a></td>'
            f'<td class="score">{bar}<b>{num(total)}{star}</b></td><td>{num(v.get("显示"))}</td>'
            f'<td>{num(v.get("编辑"))}{star}</td><td>{num(v.get("往返"))}</td><td>{num(v.get("显示-常用"))}</td>'
            f'<td>{num(v.get("显示-一般"))}</td><td>{num(v.get("显示-冷门"))}</td><td class="muted">{e(tr(p.version))}</td></tr>')
    return f'<div class="scroll"><table class="scores">{head}{"".join(body)}</table></div>'


def home(rnd: Round) -> str:
    """Overview page.

    @param rnd Round.
    @returns Document.
    """
    counts = {t: sum(p.weight == t for p in rnd.probes) for t in TIERS}
    shared = len(rnd.scores["shared"])
    if en():
        hero = f"""<p class="eyebrow">Round 1 · tested 2026-12-05 to 2026-12-06</p>
<h1>13 editors open the same Word documents.<br>Which ones display, edit and save them intact?</h1>
<p class="lead">{e(content.summary())}</p>
<p class="note">Results reflect only the versions tested at that time. Later updates to any product are not covered; future rounds will re-test. Probe coverage is limited: the 121 probes were designed and run by AI within the scope we set, covering the most common features plus the less common operations most people have run into. They cannot reproduce every edge case in Word and may be incomplete. Scores describe these probes only, not full DOCX compatibility.</p>
<div class="stats">
<div><b>{len(rnd.probes)}</b><span>feature probes</span></div>
<div><b>13</b><span>editors</span></div>
<div><b>{counts[3]} / {counts[2]} / {counts[1]}</b><span>common / ordinary / rare</span></div>
<div><b>5 : 3 : 2</b><span>display : editing : round trip</span></div>
</div>"""
        intro = f"""<p>Each dimension is scored out of 100. Probes are weighted common 3, ordinary 2, rare 1; Correct, Editable and Preserved earn full credit, Deviation and Partial earn half. Editing compares only the {shared} common probes every product was tested on.
Click a product to see every deduction and its reason. Scoring rules are on the <a href="{url("method/")}">method page</a>.</p>"""
        foot = """* Euro-Office is an ONLYOFFICE fork; its editing was sampled on 9 probes, all matching ONLYOFFICE, so it inherits ONLYOFFICE's editing score. WPS Office (desktop) is the reference line of a mature office suite and is credited full editing by convention, without per-probe operation.
OfficeCLI has no editing UI; its edits were made on the command line."""
        cards = [("probes/", "All probes", f"Verdict matrix of {len(rnd.probes)} probes × 13 editors. Click any cell for screenshots and reasons."),
                 ("compare/", "Head-to-head", "Pick any two editors and see probe by probe who got what right."),
                 ("method/", "Method and scoring", "Which probes are common, ordinary and rare, the grading rules and the formula."),
                 ("why/", "Why we built this", "QuireKit builds Classic, one of the tested editors. Why we measure it in public."),
                 ("fairness/", "Fairness", "How we keep the results objective, and the blind-review results."),
                 ("report/", "Full report", "Conclusions, typical differences, notes per product and engine lineage."),
                 ("data/", "Data", "Every verdict as CSV / JSON, the test files and all scripts, to recompute yourself.")]
        heads = ("Total scores", "Key findings", "How to read this benchmark")
    else:
        hero = f"""<p class="eyebrow">第一轮 · 测试时间 2026-12-05 至 2026-12-06</p>
<h1>13 款编辑器打开同一批 Word 文档，<br>显示、编辑、保存后谁还完好？</h1>
<p class="lead">{e(content.summary())}</p>
<p class="note">结果只代表测试当时各产品的版本。各产品之后的更新不在本次结果内，以后各轮测评会重新测。探针范围有限：121 个探针由 AI 按我们给定的范围设计和执行，选的是市面上最常用的功能，以及多数人碰到过的冷门操作；无法还原 Word 的全部边缘情况，探针也可能不完整。得分只代表产品在这些探针上的表现，不等于完整的 DOCX 兼容性。</p>
<div class="stats">
<div><b>{len(rnd.probes)}</b><span>个特性探针</span></div>
<div><b>13</b><span>款产品</span></div>
<div><b>{counts[3]} / {counts[2]} / {counts[1]}</b><span>常用 / 一般 / 冷门</span></div>
<div><b>5 : 3 : 2</b><span>显示 : 编辑 : 往返</span></div>
</div>"""
        intro = f"""<p>每个维度满分 100。探针按常用 3、一般 2、冷门 1 加权；正确、可编辑、保留记满分，偏差、部分记一半。编辑只比较每个产品都测过的 {shared} 个常用探针。
点产品名看它的每一项扣分和原因。计分口径见<a href="{url("method/")}">方法与计分</a>。</p>"""
        foot = """* Euro-Office 是 ONLYOFFICE 的分支，编辑只抽样 9 项，全部与 ONLYOFFICE 一致，编辑分沿用 ONLYOFFICE。WPS 桌面版作为成熟办公软件的对照线，编辑按约定记满分，不逐项操作。
OfficeCLI 没有编辑界面，编辑用的是命令行。"""
        cards = [("probes/", "全部探针", f"{len(rnd.probes)} 个探针 × 13 款产品的判定矩阵，点任意格子看截图与原因。"),
                 ("compare/", "两两对比", "任选两款产品，逐项看谁对谁错、差在哪里。"),
                 ("method/", "方法与计分", "常用、一般、冷门分别包含哪些探针，判定标准与计分公式。"),
                 ("why/", "为什么做这套测评", "QuireKit 开发参评产品 Classic，为什么把它放在公开的尺子下衡量。"),
                 ("fairness/", "公正性说明", "怎样保证结果客观，以及盲评复核结果。"),
                 ("report/", "完整报告", "结论、典型差异对比图、各产品要点与内核溯源。"),
                 ("data/", "数据下载", "逐项判定 CSV / JSON、测试文件与全部脚本，可自行复算。")]
        heads = ("总分", "主要发现", "怎么读这份测评")
    card_html = "".join(f'<a class="card" href="{url(h)}"><b>{e(t)}</b><span>{e(d)}</span></a>' for h, t, d in cards)
    body = f"""<section class="hero">{hero}</section>
<h2 id="scores">{heads[0]}</h2>
{intro}
{score_table(rnd)}
<p class="muted small">{foot}</p>
<h2>{heads[1]}</h2>
{content.findings_html(rnd)}
<h2>{heads[2]}</h2>
<div class="cards">{card_html}</div>
"""
    schema = [{
        "@type": "Dataset",
        "name": L("DOCX 兼容性测评 2026-12（13 款编辑器）", "DOCX Compatibility Benchmark 2026-12 (13 editors)"),
        "description": content.summary(),
        "url": url(),
        "inLanguage": L("zh-CN", "en"),
        "creator": {"@type": "Organization", "name": "QuireKit", "url": "https://quirekit.com/"},
        "datePublished": "2026-12-07",
        "temporalCoverage": "2026-12-05/2026-12-06",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "keywords": ["DOCX", L("Word 兼容性", "Word compatibility"), L("文档编辑器", "document editor"), "WPS", "LibreOffice",
                     "ONLYOFFICE", L("测评", "benchmark")],
        "isAccessibleForFree": True,
        "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv",
                          "contentUrl": f"{content.SITE}data/{rnd.date}/all.csv"},
                         {"@type": "DataDownload", "encodingFormat": "application/json",
                          "contentUrl": f"{content.SITE}data/{rnd.date}/all.json"}],
    }]
    return page("", L("DOCX 兼容性测评 2026：13 款文档编辑器的显示、编辑与往返对比",
                      "DOCX Compatibility Benchmark 2026: display, editing and round trip in 13 document editors"),
                content.summary(), body, schema=schema)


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
            return f'src="{asset(f"img/overview/{lang_code()}/" + Path(path).stem + ".webp")}"'
        kind = "tree" if path.endswith("/") or "." not in Path(path).name else "blob"
        return f'{attr}="{REPO}/{kind}/main/{path}"'
    return re.sub(r'(href|src)="([^"]+)"', fix, html)


def md(path: Path, drop_title: bool = True, links_from: Path | None = None) -> str:
    """Render a repository Markdown file.

    @param path File.
    @param drop_title Remove the leading # heading.
    @param links_from File its relative links were written against; the file itself by default.
    @returns HTML.
    """
    text = path.read_text(encoding="utf-8")
    if drop_title:
        text = re.sub(r"\A# .*\n", "", text)
    html = markdown.markdown(text, extensions=["tables", "toc", "sane_lists"])
    return rewrite_links(html, links_from or path)


def doc(zh: Path, en_name: str) -> str:
    """A Markdown document in the current language, falling back to Chinese.

    @param zh Chinese source.
    @param en_name File name of the English translation under i18n/en.
    @returns HTML.
    """
    translated = ROOT / "i18n/en" / en_name
    if en() and translated.exists():
        return md(translated, links_from=zh)
    return md(zh)


def report_page(rnd: Round) -> str:
    """The full written report.

    @param rnd Round.
    @returns Document.
    """
    title = L(f"DOCX 兼容性测评报告（{rnd.date} 第一轮）", f"DOCX Compatibility Benchmark Report ({rnd.date}, round 1)")
    text = doc(rnd.results / "report.zh-CN.md", f"round-{rnd.date}.md")
    text = re.sub(r'(<img [^>]*src="([^"]*/img/overview/[^"]+)"[^>]*>)', r'<a href="\2" class="zoom">\1</a>', text)
    body = f'<h1>{e(title)}</h1><article class="prose">{text}</article>'
    return page("report/", title,
                L("13 款文档编辑器 DOCX 兼容性测评的完整报告：结论、总分、典型差异对比图、各产品要点、内核溯源与编辑导出核对。",
                  "Full report of the DOCX compatibility benchmark of 13 document editors: conclusions, scores, typical differences, notes per product, engine lineage and the export check of edits."),
                body, [("report/", L("报告", "Report"))], [{"@type": "Report", "name": title, "datePublished": "2026-12-07"}])


def method(rnd: Round) -> str:
    """Method, tiers and scoring.

    @param rnd Round.
    @returns Document.
    """
    tiers = []
    for t, name in TIERS.items():
        items = [p for p in rnd.probes if p.weight == t]
        lis = "".join(f'<li>{plink(p)}<span class="muted"> · {e(tr(p.category_name))}</span></li>' for p in items)
        label = L(f"{name}（权重 {t}，{len(items)} 个）", f"{tr(name)} (weight {t}, {len(items)} probes)")
        tiers.append(f'<section class="tierlist"><h3 id="tier-{t}">{e(label)}</h3>'
                     f'<p class="muted">{e(content.tier_meaning(t))}</p><ul class="cols">{lis}</ul></section>')
    if en():
        top = """<h1>Method and scoring</h1>
<nav class="toc"><a href="#tiers">Common, ordinary, rare</a><a href="#grades">Grades</a><a href="#formula">Formula</a><a href="#method">Full method</a><a href="#judging">Judging rules</a></nav>
<h2 id="tiers">Which probes are common, ordinary and rare</h2>
<p>Each probe is weighted by how often the feature appears in real documents. Below is every probe in each tier; click one to see its screenshots and verdicts in every editor.</p>"""
        heads = ("Grades", "Formula", "Full method", "Judging rules")
    else:
        top = """<h1>测评方法与计分</h1>
<nav class="toc"><a href="#tiers">常用、一般、冷门</a><a href="#grades">判定等级</a><a href="#formula">计分公式</a><a href="#method">完整方法</a><a href="#judging">判定细则</a></nav>
<h2 id="tiers">常用、一般、冷门分别是哪些</h2>
<p>每个探针按真实文档里出现的频率标一个权重。下面列出每一档的全部探针，点进去能看到这个探针在各产品里的截图和判定。</p>"""
        heads = ("判定等级", "计分公式", "完整方法", "判定细则")
    body = f"""{top}
{"".join(tiers)}
<h2 id="grades">{heads[0]}</h2>
{content.grades_html()}
<h2 id="formula">{heads[1]}</h2>
{content.formula_html(len(rnd.scores["shared"]))}
<h2 id="method">{heads[2]}</h2>
<article class="prose">{doc(ROOT / "METHODOLOGY.zh-CN.md", "METHODOLOGY.md")}</article>
<h2 id="judging">{heads[3]}</h2>
<article class="prose">{doc(ROOT / "JUDGING.zh-CN.md", "JUDGING.md")}</article>
"""
    return page("method/", L("测评方法与计分：常用、一般、冷门探针清单与判定标准",
                             "Method and scoring: common, ordinary and rare probes and the grading rules"),
                L("DOCX 兼容性测评的方法：121 个特性探针按常用、一般、冷门分档的完整清单，显示、编辑、往返的判定等级与 5:3:2 计分公式。",
                  "Method of the DOCX compatibility benchmark: the full list of 121 feature probes by tier, the display, editing and round-trip grades, and the 5:3:2 formula."),
                body, [("method/", L("方法与计分", "Method"))])


MATRIX_DIMS = [("display", "显示", lambda p, pid: (p.display.get(pid) or {}).get("显示", "")),
               ("edit", "编辑", edit_grade),
               ("rt", "往返", lambda p, pid: rt_grade(p, pid))]
SHORT_EN = {"good": "✓", "mid": "½", "bad": "✗", "weak": "–"}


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


def short(grade: str) -> str:
    """Cell text of a grade in the matrix.

    @param grade Grade text.
    @returns Two Chinese characters, or a symbol in English.
    """
    if not grade:
        return ""
    return SHORT_EN.get(tone(grade), "?") if en() else grade[:2]


def probe_index(rnd: Round) -> str:
    """Matrix of every probe and product.

    @param rnd Round.
    @returns Document.
    """
    products = ranked(rnd)
    tabs, panels = [], []
    for i, (key, label, grade) in enumerate(MATRIX_DIMS):
        tabs.append(f'<button role="tab" data-tab="{key}" aria-selected="{str(i == 0).lower()}">{e(tr(label))}</button>')
        head = f"<tr><th>{L('探针', 'Probe')}</th><th>{L('层级', 'Tier')}</th>" + "".join(
            f'<th class="vh"><a href="{url(f"products/{p.id}/")}"><span>{e(nm(p))}</span></a></th>' for p in products) + "</tr>"
        rows, last = [], None
        for probe in rnd.probes:
            if probe.category != last:
                rows.append(f'<tr class="cat"><th colspan="{len(products) + 2}">{e(probe.category)} {e(tr(probe.category_name))}</th></tr>')
                last = probe.category
            cells = []
            for p in products:
                g = grade(probe, p.id)
                cells.append(f'<td class="cell {tone(g)}"><a href="{url(f"probes/{probe.id}/")}#{p.id}" '
                             f'title="{e(nm(p))}: {e(tr(g) or L("未测", "not tested"))}">{e(short(g))}</a></td>')
            rows.append(f'<tr><th class="pn">{plink(probe)}</th><td>{tier_chip(probe)}</td>{"".join(cells)}</tr>')
        panels.append(f'<div class="panel" data-panel="{key}"{"" if i == 0 else " hidden"}><div class="scroll"><table class="matrix">{head}{"".join(rows)}</table></div></div>')
    if en():
        intro = f"""<h1>Verdict matrix of all {len(rnd.probes)} probes</h1>
<p>One row per probe, one column per editor, ordered by total score. ✓ green is Correct, Editable or Preserved; ½ yellow is Deviation or Partial; ✗ red is Wrong, Missing, Damaged or Lost; – grey is preserved but not editable; blank is not tested or pending review.
Click a cell to jump to that editor's screenshots and reasons on the probe page. The editing tab already applies the export check: a change made in the UI but missing from the exported file counts as Partial.</p>"""
    else:
        intro = f"""<h1>全部 {len(rnd.probes)} 个探针的判定矩阵</h1>
<p>每行一个探针，每列一个产品，按总分排列。绿色为正确、可编辑或保留，黄色为偏差或部分，红色为错误、缺失、受损或丢失，灰色为只能保留不能修改，空白为未测或待复核。
点格子跳到该探针页面里这个产品的截图与原因。编辑列已按导出核对降级：界面里改成了，但导出的文件没带上改动的，记为“部分”。</p>"""
    body = f"""{intro}
<div class="tabs" role="tablist">{"".join(tabs)}</div>
{"".join(panels)}"""
    return page("probes/", L(f"{len(rnd.probes)} 个 DOCX 特性探针 × 13 款编辑器判定矩阵",
                             f"{len(rnd.probes)} DOCX feature probes × 13 editors: verdict matrix"),
                L("121 个 Word 特性探针在 WPS、LibreOffice、ONLYOFFICE、QuireKit Classic 等 13 款编辑器里的显示、编辑、往返判定总表，每格可点开看截图与原因。",
                  "Display, editing and round-trip verdicts of 121 Word feature probes in 13 editors including WPS, LibreOffice, ONLYOFFICE and QuireKit Classic; every cell links to screenshots and reasons."),
                body, [("probes/", L("全部探针", "Probes"))])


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
    tags = [L("Word 参考", "Word reference")] * len(ref) + [f"{nm(product)} {label}" for *_, label in own]
    return figure(ref + own, caption + L("，左为 Word 参考（点图放大）", "; Word's reference on the left (click to zoom)"), "pair", tags)


def overview_figure(shots: dict, probe: Probe) -> str:
    """Overview of a probe: Word's page beside every product's page, labelled with each display verdict.

    @param shots Screenshots from build.images.
    @param probe Probe.
    @returns HTML.
    """
    found = shots.get("overview", {}).get(("en" if en() else "zh", probe.id))
    if not found:
        return ""
    src, w, h = found
    caption = L("总图：左上为 Word，其余按总分排列，标题旁是显示判定（点图放大）。各产品的大图与原因见下方。",
                "Overview: Word at the top left, the other editors in total-score order with their display verdicts (click to zoom). Each editor's full-size page and reasons follow below.")
    return (f'<figure class="shots overview"><a href="{src}" class="zoom"><img src="{src}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" alt="{e(probe.id)} {e(pn(probe))} {e(caption)}"></a>'
            f'<figcaption>{e(caption)}</figcaption></figure>')


def reopen_figure(shots: dict, probe: Probe, product: Product) -> str:
    """Word's original page beside Word reopening the product's export, where the round trip lost something.

    @param shots Screenshots from build.images.
    @param probe Probe.
    @param product Product.
    @returns HTML, empty when there is no such screenshot.
    """
    own = shots.get("reopen", {}).get((product.id, probe.id), [])
    if not own:
        return ""
    ref = shots["word"].get(probe.id, [])[:1]
    kinds = {"export": L("原样导出", "as-opened export"), "export-edited": L("编辑后导出", "edited export")}
    tags = [L("Word 原文件", "Word original")] * len(ref) + \
        [L(f"Word 打开{nm(product)}{kinds[k]}", f"Word opening {nm(product)}'s {kinds[k]}") for *_, k in own]
    caption = L(f"往返：{nm(product)} 保存的文件在 Word 里重新打开，左为原文件（点图放大）",
                f"Round trip: {nm(product)}'s saved file reopened in Word, the original on the left (click to zoom)")
    return figure(ref + own, caption, "pair", tags)


def gallery(parts: list[str], first: int = 6, step: int = 6) -> str:
    """Figures shown a few at a time: the first batch in the page, the rest behind a load-more button.

    Later batches sit in <template> elements, so their images are not fetched until the reader asks for them.

    @param parts Figure HTML, one per item.
    @param first Items shown at once.
    @param step Items each click adds.
    @returns HTML, empty when there are no figures.
    """
    parts = [x for x in parts if x]
    if not parts:
        return ""
    rest = parts[first:]
    batches = "".join(f'<template class="more" data-count="{len(rest[i:i + step])}">{"".join(rest[i:i + step])}</template>'
                      for i in range(0, len(rest), step))
    button = (f'<button type="button" class="more-btn" data-left="{len(rest)}">'
              f'{L(f"加载更多（还有 {len(rest)} 项）", f"Load more ({len(rest)} left)")}</button>') if rest else ""
    return f'<div class="gallery">{"".join(parts[:first])}{batches}{button}</div>'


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
            f'<tr><td><a href="#{p.id}">{e(nm(p))}</a></td><td>{chip(d.get("显示", ""))}</td><td>{chip(eg)}</td>'
            f'<td>{chip(d.get("往返-原样", ""))}</td><td>{chip(d.get("往返-编辑", ""))}</td></tr>')
        notes = []
        if d.get("说明"):
            notes.append(f'<p><b>{L("显示与往返", "Display and round trip")}</b>{L("：", ": ")}{e(tr(d["说明"]))}</p>')
        if ed.get("说明"):
            ui = ed.get("编辑", "")
            head = L(f"（界面判定 {ui}）：", f" (UI verdict: {tr(ui)}): ")
            notes.append(f'<p><b>{L("编辑操作", "Editing")}</b>{e(head)}{e(tr(ed["说明"]))}</p>')
        if ex.get("说明"):
            check = ex.get("导出核对", "")
            head = L(f"（{check}）：", f" ({tr(check)}): ")
            notes.append(f'<p><b>{L("导出核对", "Export check")}</b>{e(head)}{e(tr(ex["说明"]))}</p>')
        for k in probe.kernel.get(p.id, []):
            notes.append(f'<p><b>{L("内核抽样·", "Engine sample · ")}{e(tr(k["维度"]))}</b>{L("：", ": ")}{e(tr(k["说明"]))}</p>')
        if p.id == "wps" and d:
            notes.append(L('<p class="muted">WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。</p>',
                           '<p class="muted">WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.</p>'))
        disp = L("显示", "display")
        page_label = f'{nm(p)} {disp} ({d.get("页码", "")})' if d.get("页码") else f"{nm(p)} {disp}"
        sections.append(
            f'<section class="product" id="{p.id}"><h3><a href="{url(f"products/{p.id}/")}">{e(nm(p))}</a> '
            f'<span class="ver">{e(tr(p.version))}</span></h3>'
            f'<div class="chips">{chip(d.get("显示", ""), L("显示", "Display"))}{chip(eg, L("编辑", "Editing"))}'
            f'{chip(d.get("往返-原样", ""), L("往返·原样", "Round trip · as opened"))}'
            f'{chip(d.get("往返-编辑", ""), L("往返·编辑后", "Round trip · after editing"))}</div>'
            f'{"".join(notes) or L("<p class=muted>本探针未测。</p>", "<p class=muted>Not tested on this probe.</p>")}'
            f'{display_figure(shots, probe, p, page_label)}{reopen_figure(shots, probe, p)}'
            f'{figure(shots["edit"].get((p.id, probe.id), []), L(f"{nm(p)} 编辑前 / 编辑后（点图放大）", f"{nm(p)} before / after editing (click to zoom)"), "edit", [L("编辑前", "Before"), L("编辑后", "After")])}</section>')
    nav = '<nav class="pager">' + (f'<a href="{url(f"probes/{prev_p.id}/")}">← {e(prev_p.id)} {e(pn(prev_p))}</a>' if prev_p else "<span></span>") \
        + (f'<a href="{url(f"probes/{next_p.id}/")}">{e(next_p.id)} {e(pn(next_p))} →</a>' if next_p else "") + "</nav>"
    good = [nm(p) for p in products if (probe.display.get(p.id) or {}).get("显示") == "正确"]
    if en():
        desc = (f"Word's {pn(probe)} ({probe.id}) in 13 editors: display, editing and round trip. "
                f"{', '.join(good[:6]) or 'No editor'}{' and others' if len(good) > 6 else ''} display it correctly. Screenshots and reasons for every verdict.")
        meta = f"""<dt>Display check</dt><dd>{e(tr(probe.check) or "Looks the same as in Word")}</dd>
<dt>Edit operation</dt><dd>{e(tr(probe.op))}</dd>
<dt>Test file</dt>"""
        heading, sum_head = "Verdicts by editor", "<tr><th>Editor</th><th>Display</th><th>Editing</th><th>Round trip · as opened</th><th>Round trip · after editing</th></tr>"
        sum_note = "The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word."
        ref_cap, ref_tag = "Microsoft Word 16.115.2 reference rendering (click to zoom)", "Word reference "
    else:
        desc = (f"Word 的{probe.name}（{probe.id}）在 13 款编辑器里的显示、编辑与往返对比：{'、'.join(good[:6]) or '没有产品'}"
                f"{'等' if len(good) > 6 else ''}显示正确。附截图与逐项原因。")
        meta = f"""<dt>显示看什么</dt><dd>{e(probe.check or "与 Word 打开后的样子一致")}</dd>
<dt>编辑操作</dt><dd>{e(probe.op)}</dd>
<dt>测试文件</dt>"""
        heading, sum_head = "各产品判定", "<tr><th>产品</th><th>显示</th><th>编辑</th><th>往返·原样</th><th>往返·编辑后</th></tr>"
        sum_note = "编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。"
        ref_cap, ref_tag = "Microsoft Word 16.115.2 参考渲染（点图放大）", "Word 参考 "
    body = f"""<p class="eyebrow">{e(probe.category)} {e(tr(probe.category_name))} · {tier_chip(probe)}</p>
<h1>{e(probe.id)} {e(pn(probe))}</h1>
<dl class="meta">
{meta}<dd><a href="{REPO}/tree/main/documents/probes/docx">documents/probes/docx/{e(probe.category)}-{e(probe.category_name)}.docx</a></dd>
</dl>
{overview_figure(shots, probe) or figure(shots["word"].get(probe.id, []), ref_cap, "ref", [ref_tag + x[3] for x in shots["word"].get(probe.id, [])])}
<h2>{heading}</h2>
<div class="scroll"><table class="sum">{sum_head}{"".join(summary_rows)}</table></div>
<p class="muted small">{sum_note}</p>
{"".join(sections)}
{nav}"""
    title = L(f"{probe.id} {probe.name}：WPS、LibreOffice、ONLYOFFICE 等 13 款编辑器对比",
              f"{probe.id} {pn(probe)}: WPS, LibreOffice, ONLYOFFICE and 10 more editors compared")
    schema = [{"@type": "TechArticle", "headline": title, "about": pn(probe), "datePublished": "2026-12-07",
               "inLanguage": L("zh-CN", "en")}]
    return page(f"probes/{probe.id}/", title, desc,
                body, [("probes/", L("全部探针", "Probes")), (f"probes/{probe.id}/", f"{probe.id} {pn(probe)}")], schema)


def deduction_figure(shots: dict, probe: Probe, product: Product, dim: str, grade: str) -> str:
    """The screenshots behind one deduction: the page against Word, the edit before and after, or Word reopening the export.

    @param shots Screenshots from build.images.
    @param probe Probe.
    @param product Product.
    @param dim 显示, 编辑 or 往返.
    @param grade The product's grade on that dimension.
    @returns HTML, empty when there is no screenshot.
    """
    caption = f"{probe.id} {pn(probe)} · {tr(dim)} {tr(grade)}"
    if dim == "显示":
        return display_figure(shots, probe, product, caption)
    if dim == "编辑":
        edit = shots["edit"].get((product.id, probe.id), [])
        if not edit:
            return display_figure(shots, probe, product, caption + L("（界面里没有入口，无编辑截图，附显示截图）",
                                                                     " (no entry point in the UI, so the display is shown instead)"))
        return figure(edit, caption + L("：编辑前 / 编辑后（点图放大）", ": before / after editing (click to zoom)"),
                      "edit", [L("编辑前", "Before"), L("编辑后", "After")])
    found = reopen_figure(shots, probe, product)
    if found:
        return found.replace("<figcaption>", f"<figcaption>{e(caption)} · ", 1)
    if grade == "损坏":
        return (f'<figure class="shots none"><figcaption>{e(caption)}{L("：Word 无法打开导出的文件，没有可截的页面。", ": Word cannot open the exported file, so there is no page to show.")}'
                f'</figcaption></figure>')
    return ""


def deductions(rnd: Round, product: Product, shots: dict) -> str:
    """Every probe where a product did not earn full marks, by dimension, each table followed by its screenshots.

    @param rnd Round.
    @param product Product.
    @param shots Screenshots from build.images.
    @returns HTML.
    """
    out = []
    sep = L("；", "; ")
    dims = [("显示", lambda p: (p.display.get(product.id) or {}).get("显示", ""), DISPLAY_CREDIT,
             lambda p: tr((p.display.get(product.id) or {}).get("说明", ""))),
            ("编辑", lambda p: edit_grade(p, product.id) if product.id != "wps" else "", EDIT_CREDIT,
             lambda p: sep.join(x for x in [tr((p.edit.get(product.id) or {}).get("说明", "")),
                                             (L("导出核对：", "Export check: ") + tr((p.export.get(product.id) or {}).get("说明", "")))
                                             if (p.export.get(product.id) or {}).get("导出核对") in ("部分", "未体现") else ""] if x)),
            ("往返", lambda p: rt_grade(p, product.id), RT_CREDIT, lambda p: tr((p.display.get(product.id) or {}).get("说明", "")))]
    anchors = {"显示": "display", "编辑": "edit", "往返": "rt"}
    for name, grade, credit, note in dims:
        items = [p for p in rnd.probes if grade(p) in credit and credit[grade(p)] < 1]
        full = sum(1 for p in rnd.probes if credit.get(grade(p)) == 1)
        rows = "".join(f'<tr><td>{plink(p, product.id)}</td><td>{tier_chip(p)}</td><td>{chip(grade(p))}</td>'
                       f'<td class="why">{e(note(p))}</td></tr>'
                       for p in sorted(items, key=lambda p: (-p.weight, credit[grade(p)], p.id)))
        heading = L(f"{name}扣分项（{len(items)} 项未得满分，{full} 项满分）",
                    f"{tr(name)} deductions ({len(items)} below full marks, {full} full marks)")
        ordered = sorted(items, key=lambda p: (-p.weight, credit[grade(p)], p.id))
        figs = [deduction_figure(shots, p, product, name, grade(p)) for p in ordered]
        shots_head = (f'<h3>{L(f"{name}扣分项截图", f"Screenshots of {tr(name).lower()} deductions")}</h3>'
                      if any(figs) else "")
        out.append(f'<h2 id="{anchors[name]}">{heading}</h2>'
                   + (f'<div class="scroll"><table class="ded"><tr><th>{L("探针", "Probe")}</th><th>{L("层级", "Tier")}</th>'
                      f'<th>{L("判定", "Verdict")}</th><th>{L("原因", "Reason")}</th></tr>{rows}</table></div>'
                      + shots_head + gallery(figs)
                      if items else L("<p>没有扣分项。</p>", "<p>No deductions.</p>")))
    return "".join(out)


def product_index(rnd: Round) -> str:
    """List of products.

    @param rnd Round.
    @returns Document.
    """
    rows = "".join(f'<tr><td><a href="{url(f"products/{p.id}/")}">{e(nm(p))}</a></td><td>{e(tr(p.kind))}</td><td>{e(tr(p.version))}</td>'
                   f'<td>{e(tr(p.engine))}</td><td>{e(tr(p.entry))}</td></tr>' for p in ranked(rnd))
    if en():
        body = f"""<h1>Tested editors</h1>
<p>Ordered by total score. Benchmark: mature office suites, used as reference lines. Peer: open-source and AI editors that appeared in this round. Lineage: products reusing a mature engine, only sampled to confirm they match that engine.
Versions are those tested on 2026-12-05 to 2026-12-06.</p>
<div class="scroll"><table><tr><th>Editor</th><th>Group</th><th>Version tested</th><th>Who reads and writes DOCX</th><th>Tested via</th></tr>{rows}</table></div>
<p class="muted small">Reference: Microsoft Word for Mac 16.115.2 on macOS 26.5.2. Yozo Office has no macOS desktop version and was not tested this round.</p>"""
    else:
        body = f"""<h1>参评产品</h1>
<p>按总分排列。层次：标杆是成熟办公软件，作为对照线；同类是这一轮新出现的开源与 AI 编辑器；溯源是复用成熟内核的产品，只抽样核对与原内核是否一致。
版本均为 2026-12-05 至 2026-12-06 测试时的版本。</p>
<div class="scroll"><table><tr><th>产品</th><th>层次</th><th>测试版本</th><th>DOCX 读写由谁完成</th><th>测试入口</th></tr>{rows}</table></div>
<p class="muted small">参考：Microsoft Word for Mac 16.115.2，macOS 26.5.2。永中 Office 没有 macOS 桌面版，本轮未测。</p>"""
    return page("products/", L("参评的 13 款 DOCX 编辑器与测试版本", "The 13 DOCX editors tested and their versions"),
                L("参与 DOCX 兼容性测评的 13 款编辑器：WPS、LibreOffice、ONLYOFFICE、QuireKit Classic、WordCraft、MROffice、GenOffice、docx-editor、OfficeCLI、Univer、JitWord 等的测试版本与入口。",
                  "The 13 editors in the DOCX compatibility benchmark: WPS, LibreOffice, ONLYOFFICE, QuireKit Classic, WordCraft, MROffice, GenOffice, docx-editor, OfficeCLI, Univer, JitWord and Euro-Office, with versions and how each was tested."),
                body, [("products/", L("产品", "Products"))])


def pair_path(a: str, b: str) -> str:
    """Path of the comparison page of two products, in catalog order.

    @param a Product id.
    @param b Product id.
    @returns Path under the language root.
    """
    order = [p.id for p in PRODUCTS]
    x, y = sorted((a, b), key=order.index)
    return f"compare/{x}-vs-{y}/"


def progress_link() -> str:
    """Pointer from Classic's page to its progress checklist.

    @returns HTML.
    """
    return L(f'<p class="note">这些扣分项的修复进度逐项公开在 <a href="{url("classic-progress/")}">Classic 短板补齐进度</a>，修好一项打一个钩，下一轮测评复测。</p>',
             f'<p class="note">Progress on fixing these deductions is public item by item on <a href="{url("classic-progress/")}">Classic progress</a>: each fix gets a tick and is re-tested in the next round.</p>')


def product_page(rnd: Round, product: Product, shots: dict) -> str:
    """One product with all its deductions.

    @param rnd Round.
    @param product Product.
    @param shots Screenshots from build.images.
    @returns Document.
    """
    rank = [p.id for p in ranked(rnd)].index(product.id) + 1
    others = "".join(f'<a href="{url(pair_path(product.id, o.id))}">{e(nm(o))}</a>' for o in ranked(rnd) if o.id != product.id)
    note = content.product_note(product.id)
    s = rnd.scores["products"].get(product.id, {})
    name = nm(product)
    if en():
        top = f"""<p class="eyebrow">{e(tr(product.kind))} · ranked #{rank} by total score</p>
<h1>{e(name)}: DOCX compatibility results</h1>
<dl class="meta">
<dt>Version tested</dt><dd>{e(tr(product.version))} (tested 2026-12-05 to 2026-12-06)</dd>
<dt>Tested via</dt><dd>{e(tr(product.entry))}</dd>
<dt>DOCX read/write</dt><dd>{e(tr(product.engine))}</dd>
<dt>Project</dt><dd><a href="{e(product.url)}" rel="nofollow noopener">{e(product.url)}</a></dd>
</dl>"""
        caveat = f'Results reflect only the version tested. Later updates to {e(name)} are not covered; if you think a verdict is wrong, please report it in <a href="{REPO}/issues">GitHub Issues</a>.'
        toc = '<nav class="toc"><a href="#display">Display deductions</a><a href="#edit">Editing deductions</a><a href="#rt">Round-trip deductions</a></nav>'
        cmp_head = "Compare with another editor"
        desc = (f"{name} {tr(product.version)} on 121 Word feature probes: total {num(s.get('总分'))}, display {num(s.get('显示'))}, "
                f"editing {num(s.get('编辑'))}, round trip {num(s.get('往返'))}, with every deduction and its reason.")
        title = f"{name} DOCX compatibility: scores, deductions and reasons"
    else:
        top = f"""<p class="eyebrow">{e(product.kind)} · 总分第 {rank} 名</p>
<h1>{e(name)} 的 DOCX 兼容性测评结果</h1>
<dl class="meta">
<dt>测试版本</dt><dd>{e(product.version)}（2026-12-05 至 2026-12-06 测试）</dd>
<dt>测试入口</dt><dd>{e(product.entry)}</dd>
<dt>DOCX 读写</dt><dd>{e(product.engine)}</dd>
<dt>项目地址</dt><dd><a href="{e(product.url)}" rel="nofollow noopener">{e(product.url)}</a></dd>
</dl>"""
        caveat = f'结果只代表测试时的版本。{e(name)} 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 <a href="{REPO}/issues">GitHub Issues</a> 反馈。'
        toc = '<nav class="toc"><a href="#display">显示扣分</a><a href="#edit">编辑扣分</a><a href="#rt">往返扣分</a></nav>'
        cmp_head = "与其他产品逐项对比"
        desc = (f"{name} {product.version} 在 121 个 Word 特性探针上的 DOCX 兼容性测评：总分 {num(s.get('总分'))}，"
                f"显示 {num(s.get('显示'))}、编辑 {num(s.get('编辑'))}、往返 {num(s.get('往返'))}，列出每一项扣分与原因。")
        title = f"{name} DOCX 兼容性测评：总分、扣分项与原因"
    body = f"""{top}
{score_table(rnd, [product])}
{f'<p>{e(note)}</p>' if note else ''}
{progress_link() if product.id == "classic" else ""}
<p class="note">{caveat}</p>
{toc}
{deductions(rnd, product, shots)}
<h2>{cmp_head}</h2>
<p class="pills">{others}</p>"""
    return page(f"products/{product.id}/", title, desc, body,
                [("products/", L("产品", "Products")), (f"products/{product.id}/", name)],
                [{"@type": "Review", "itemReviewed": {"@type": "SoftwareApplication", "name": name,
                                                      "softwareVersion": product.version,
                                                      "applicationCategory": L("文档编辑器", "Document editor")},
                  "author": {"@type": "Organization", "name": "QuireKit"}, "datePublished": "2026-12-07",
                  "inLanguage": L("zh-CN", "en"), "reviewBody": desc}])


def compare_index(rnd: Round) -> str:
    """Pair picker.

    @param rnd Round.
    @returns Document.
    """
    order = [p.id for p in PRODUCTS]
    options = "".join(f'<option value="{p.id}">{e(nm(p))}</option>' for p in ranked(rnd))
    links = []
    for p in ranked(rnd):
        items = "".join(f'<a href="{url(pair_path(p.id, o.id))}">{e(nm(o))}</a>' for o in ranked(rnd) if o.id != p.id)
        links.append(f"<h3>{e(L(f'{nm(p)} 对比', f'{nm(p)} vs'))}</h3><p class='pills'>{items}</p>")
    body = f"""<h1>{L("两两对比", "Head-to-head")}</h1>
<p>{L("任选两款产品，逐项看两者判定不同的探针，以及各自的截图与原因。", "Pick any two editors to see the probes where their verdicts differ, with screenshots and reasons for each.")}</p>
<form class="picker" data-order="{",".join(order)}" data-base="{url("compare/")}">
<select name="a">{options}</select><span>{L("对比", "vs")}</span><select name="b">{options.replace('value="kdocs"', 'value="kdocs" selected')}</select>
<button type="submit">{L("查看", "Compare")}</button></form>
{"".join(links)}"""
    return page("compare/", L("DOCX 编辑器两两对比：WPS、LibreOffice、ONLYOFFICE 等逐项差异",
                              "Compare DOCX editors head to head: WPS, LibreOffice, ONLYOFFICE and more"),
                L("任选两款文档编辑器，逐项对比 121 个 Word 特性的显示、编辑与往返判定差异。",
                  "Pick any two document editors and compare their display, editing and round-trip verdicts on 121 Word features."),
                body, [("compare/", L("对比", "Compare"))])


def compare_figure(shots: dict, probe: Probe, a: Product, b: Product, dims: list[int]) -> str:
    """Both products' screenshots on one probe where their verdicts differ.

    Display differences show Word beside both pages; editing differences add both edits' after shots; round-trip
    differences add Word reopening each export.

    @param shots Screenshots from build.images.
    @param probe Probe.
    @param a First product.
    @param b Second product.
    @param dims Indexes of the differing dimensions: 0 display, 1 editing, 2 round trip.
    @returns HTML.
    """
    head = f"{probe.id} {pn(probe)}"
    ref = shots["word"].get(probe.id, [])[:1]
    own = [(x, f"{nm(p)} {x[3]}") for p in (a, b) for x in shots["pages"].get((p.id, probe.id), [])[:1]]
    parts = [figure(ref + [x for x, _ in own], head + L("：显示，左为 Word 参考（点图放大）", ": display, Word's reference on the left (click to zoom)"),
                    "pair", [L("Word 参考", "Word reference")] * len(ref) + [t for _, t in own])]
    if 1 in dims:
        after = [(x, f"{nm(p)} {L('编辑后', 'after editing')}") for p in (a, b)
                 for x in shots["edit"].get((p.id, probe.id), []) if x[3] == "after"]
        parts.append(figure([x for x, _ in after], head + L("：编辑后（点图放大）", ": after editing (click to zoom)"), "edit",
                            [t for _, t in after]))
    if 2 in dims:
        parts += [reopen_figure(shots, probe, p) for p in (a, b)]
    return f'<div class="cmp-shots">{"".join(x for x in parts if x)}</div>'


def compare_pair(rnd: Round, a: Product, b: Product, shots: dict) -> str:
    """Pairwise comparison page.

    @param rnd Round.
    @param a First product.
    @param b Second product.
    @param shots Screenshots from build.images.
    @returns Document.
    """
    credit = [DISPLAY_CREDIT, EDIT_CREDIT, RT_CREDIT]
    rows, figs, wins = [], [], {a.id: 0, b.id: 0}
    same = L("同", "same")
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
            cells = "".join(f'<td>{chip(ga[i]) if i in diff else f"<span class=muted>{same}</span>"}</td>'
                            f'<td>{chip(gb[i]) if i in diff else ""}</td>' for i in range(3))
            rows.append(f'<tr><td>{plink(probe)}</td><td>{tier_chip(probe)}</td>{cells}</tr>')
            figs.append(compare_figure(shots, probe, a, b, diff))
    s = rnd.scores["products"]
    na, nb = nm(a), nm(b)
    head = (f'<tr><th rowspan="2">{L("探针", "Probe")}</th><th rowspan="2">{L("层级", "Tier")}</th><th colspan="2">{L("显示", "Display")}</th>'
            f'<th colspan="2">{L("编辑", "Editing")}</th><th colspan="2">{L("往返", "Round trip")}</th></tr>'
            f'<tr>{"".join(f"<th>{e(na)}</th><th>{e(nb)}</th>" for _ in range(3))}</tr>')
    if en():
        title_h = f"{e(na)} vs {e(nb)}: DOCX compatibility compared"
        text = (f"The table lists only the {len(rows)} probes where their verdicts differ, with each side's grade per dimension; matching dimensions say “same”. "
                f"Weighted, {e(na)} leads by {wins[a.id]} weight points and {e(nb)} by {wins[b.id]}. Screenshots of both sides follow the table; click a probe for the reasons. Tested 2026-12-05 to 2026-12-06.")
        pills = (f'<a href="{url(f"products/{a.id}/")}">All deductions of {e(na)}</a><a href="{url(f"products/{b.id}/")}">All deductions of {e(nb)}</a>'
                 f'<a href="{url("compare/")}">Pick another pair</a>')
        desc = (f"{na} and {nb} opening the same Word documents, probe by probe: total {num(s.get(a.id, {}).get('总分'))} vs "
                f"{num(s.get(b.id, {}).get('总分'))}, verdicts differ on {len(rows)} features, with screenshots and reasons.")
        title = f"{na} vs {nb}: DOCX compatibility probe by probe"
    else:
        title_h = f"{e(na)} 与 {e(nb)} 的 DOCX 兼容性对比"
        text = (f"下表只列两者判定不同的探针（{len(rows)} 个），按维度标出各自的等级；相同的维度标“同”。"
                f"加权计，{e(na)} 领先 {wins[a.id]} 分权重，{e(nb)} 领先 {wins[b.id]} 分权重。表格下方是两者的逐项截图，点探针名看原因。测试时间 2026-12-05 至 2026-12-06。")
        pills = (f'<a href="{url(f"products/{a.id}/")}">{e(na)} 全部扣分项</a><a href="{url(f"products/{b.id}/")}">{e(nb)} 全部扣分项</a>'
                 f'<a href="{url("compare/")}">换一组对比</a>')
        desc = (f"{na} 和 {nb} 打开同一批 Word 文档的逐项对比：总分 {num(s.get(a.id, {}).get('总分'))} 对 "
                f"{num(s.get(b.id, {}).get('总分'))}，{len(rows)} 个特性判定不同，附截图与原因。")
        title = f"{na} vs {nb}：DOCX 兼容性逐项对比"
    body = f"""<h1>{title_h}</h1>
{score_table(rnd, [a, b])}
<p>{text}</p>
<div class="scroll"><table class="cmp">{head}{"".join(rows)}</table></div>
<h2>{L("逐项截图", "Screenshots, probe by probe")}</h2>
{gallery(figs, 4, 6)}
<p class="pills">{pills}</p>"""
    return page(f"compare/{a.id}-vs-{b.id}/", title, desc, body,
                [("compare/", L("对比", "Compare")), (f"compare/{a.id}-vs-{b.id}/", f"{na} vs {nb}")])


def data_page(rnd: Round) -> str:
    """Downloads.

    @param rnd Round.
    @returns Document.
    """
    base = asset(f"data/{rnd.date}/")
    tree = f"{REPO}/tree/main"
    if en():
        body = f"""<h1>Data and reproduction</h1>
<p>Every verdict, score and test file is public, so you can recompute with your own weights or re-test with the same files.</p>
<ul>
<li><a href="{base}all.csv">all.csv</a> / <a href="{base}all.json">all.json</a>: one row per probe × editor with the display, editing, round-trip and export-check grades and notes (notes in Chinese).</li>
<li><a href="{base}scores.json">scores.json</a>: totals and scores by dimension and tier.</li>
<li><a href="{base}catalog.yaml">catalog.yaml</a>: the probe list with weights, display checks and edit operations.</li>
<li>Raw sheets: <code>verdicts/</code> (display and round trip), <code>edit/</code> (editing), <code>edit-check/</code> (export check), <code>kernel-check/</code> (engine sampling), in the <a href="{tree}/results/{rnd.date}">repository</a>.</li>
<li>Test files: <a href="{tree}/documents/probes/docx">documents/probes/docx</a>, 17 category documents, one probe per page, all saved by Word.</li>
<li>Scripts: <a href="{tree}/tools">tools/</a>, covering rendering, edit operations, export-check assertions, scoring and this site.</li>
<li>English translations of the notes: <a href="{tree}/i18n/en">i18n/en</a>.</li>
</ul>
<p>License: text and data under CC BY 4.0; please cite “QuireKit DOCX Compatibility Benchmark 2026-12” with a link. Code under MIT.</p>"""
    else:
        body = f"""<h1>数据下载与复现</h1>
<p>所有判定、分数与测试文件都公开，可以按自己的口径重算，或用同一批文件复测。</p>
<ul>
<li><a href="{base}all.csv">all.csv</a> / <a href="{base}all.json">all.json</a>：每个探针 × 每个产品一行，含显示、编辑、往返、导出核对的等级与说明。</li>
<li><a href="{base}scores.json">scores.json</a>：总分与分维度、分层级得分。</li>
<li><a href="{base}catalog.yaml">catalog.yaml</a>：探针清单，含权重、显示要点与编辑操作。</li>
<li>原始判定表：<code>verdicts/</code>（显示与往返）、<code>edit/</code>（编辑）、<code>edit-check/</code>（导出核对）、<code>kernel-check/</code>（内核抽样），见<a href="{tree}/results/{rnd.date}">仓库</a>。</li>
<li>测试文件：<a href="{tree}/documents/probes/docx">documents/probes/docx</a>，17 份分类文档，每个探针独占一页，均由 Word 保存。</li>
<li>脚本：<a href="{tree}/tools">tools/</a>，包括出图、编辑操作、导出核对断言、计分与本站生成。</li>
</ul>
<p>许可：文字与数据 CC BY 4.0，引用请注明“QuireKit DOCX 兼容性测评 2026-12”并附链接；代码 MIT。</p>"""
    return page("data/", L("数据下载：DOCX 兼容性测评逐项判定与测试文件", "Data: every verdict and test file of the DOCX compatibility benchmark"),
                L("下载 DOCX 兼容性测评的全部逐项判定（CSV/JSON）、分数、探针清单与测试文件，自行复算或复测。",
                  "Download every verdict (CSV/JSON), the scores, the probe list and the test files of the DOCX compatibility benchmark to recompute or re-test."),
                body, [("data/", L("数据下载", "Data"))])
