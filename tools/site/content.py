"""Written text of the site: summary, tier meanings, grades, scoring, fairness and llms.txt.

Findings and product notes come from the round's report.zh-CN.md so the site and the report never disagree.
"""
from __future__ import annotations

import re

import markdown

from .data import PRODUCTS, Round
from .html import REPO, SITE_URL, num, url
from .i18n import L, en, tr as translate

SITE = SITE_URL
EN_NAMES = {"wps": "WPS Office (desktop)", "kdocs": "WPS Office (web)"}
SUMMARY_EN = ("The same 121 Word feature probes, opened in 13 document editors including WPS, LibreOffice, ONLYOFFICE and "
              "QuireKit Classic, and judged against Microsoft Word for display after opening, editing in the UI, and whether "
              "the saved file is intact in Word. Every verdict comes with screenshots and a reason.")
SUMMARY = ("同一批 121 个 Word 特性探针，交给 WPS、LibreOffice、ONLYOFFICE、QuireKit Classic 等 13 款文档编辑器，"
           "以 Microsoft Word 为参照，逐项判定打开后的显示、界面里的编辑、保存后在 Word 里是否完好，每一项都附截图与原因。")
TIER_MEANING = {
    3: "日常公文、合同、论文、报告里几乎都会出现的格式，例如中西文字体、行距、缩进、编号、表格合并、页眉页码、脚注、修订。",
    2: "部分文档会用到的格式，例如首字下沉、文字效果、链接文本框、SmartArt、旧式域。",
    1: "很少遇到但出现时不能错的特性，例如绘图画布、从右到左文字、复杂文字、嵌入字体。",
}
GRADES_HTML = """<div class="scroll"><table>
<tr><th>维度</th><th>满分</th><th>半分</th><th>零分</th><th>不计分</th></tr>
<tr><td>显示：打开后的样子与 Word 是否一致</td><td><span class="chip good">正确</span></td><td><span class="chip mid">偏差</span> 看得出不同但不影响理解</td><td><span class="chip bad">错误</span> <span class="chip bad">缺失</span></td><td>待复核（探针本身未做好）</td></tr>
<tr><td>编辑：能否在界面里完成该探针的编辑操作</td><td><span class="chip good">可编辑</span></td><td><span class="chip mid">部分</span> 只完成一部分，或导出丢了改动</td><td><span class="chip weak">仅保留</span> 能显示不能改 <span class="chip bad">受损</span> <span class="chip bad">不可用</span></td><td>—</td></tr>
<tr><td>往返：保存后用 Word 打开是否完好</td><td><span class="chip good">保留</span></td><td><span class="chip mid">部分</span></td><td><span class="chip bad">丢失</span> <span class="chip bad">损坏</span> <span class="chip bad">无法导出</span></td><td>—</td></tr>
</table></div>
<p>页数不同、分页位置前后移动只记录不扣分；字体缺失造成的字形替换单独注明，不算排版错误。往返分“原样”（打开后直接保存）和“编辑后”（改过再保存）两次，各占该探针往返权重的一半。</p>"""
FORMULA_HTML = """<ol>
<li>每个探针的权重：常用 3、一般 2、冷门 1。</li>
<li>维度得分 = Σ(权重 × 等级分) ÷ Σ(权重) × 100，等级分为满分 1、半分 0.5、零分 0；不计分的探针不进分子也不进分母。</li>
<li>编辑只比较所有产品都测过的 {shared} 个常用探针，保证各家分母一致。界面判“可编辑”、但导出的 DOCX 里改动只带出一部分或没有的，按“部分”计。</li>
<li>总分 = 显示 × 0.5 + 编辑 × 0.3 + 往返 × 0.2。显示最重，因为打开就错的文件后面都无从谈起。</li>
</ol>
<p>权重与 5:3:2 是本测评自定的口径。我们同时公开不加权的原始计数和逐项数据，读者可以按自己的口径重算。</p>"""
TIER_MEANING_EN = {
    3: "Formatting found in almost every official document, contract, thesis or report: East Asian and Latin fonts, line spacing, indents, numbering, merged cells, headers and page numbers, footnotes, tracked changes.",
    2: "Formatting some documents use: drop caps, text effects, linked text boxes, SmartArt, legacy fields.",
    1: "Features rarely met but that must not break when they appear: drawing canvases, right-to-left text, complex scripts, embedded fonts.",
}
GRADES_HTML_EN = """<div class="scroll"><table>
<tr><th>Dimension</th><th>Full credit</th><th>Half credit</th><th>No credit</th><th>Not scored</th></tr>
<tr><td>Display: does it look the same as in Word after opening</td><td><span class="chip good">Correct</span></td><td><span class="chip mid">Deviation</span> visibly different but still readable as intended</td><td><span class="chip bad">Wrong</span> <span class="chip bad">Missing</span></td><td>Pending review (the probe itself was faulty)</td></tr>
<tr><td>Editing: can the probe's edit be done in the UI</td><td><span class="chip good">Editable</span></td><td><span class="chip mid">Partial</span> only part done, or the export lost the change</td><td><span class="chip weak">Preserved only</span> shown but not editable <span class="chip bad">Damaged</span> <span class="chip bad">Unavailable</span></td><td>—</td></tr>
<tr><td>Round trip: is the saved file intact in Word</td><td><span class="chip good">Preserved</span></td><td><span class="chip mid">Partial</span></td><td><span class="chip bad">Lost</span> <span class="chip bad">Corrupted</span> <span class="chip bad">Cannot export</span></td><td>—</td></tr>
</table></div>
<p>A different page count or page breaks moving are recorded but not penalised; glyph substitution caused by missing fonts is noted separately and not counted as a layout error. Round trip is checked twice, “as opened” (saved right after opening) and “after editing” (saved after the edit), each worth half of the probe's round-trip weight.</p>"""
FORMULA_HTML_EN = """<ol>
<li>Probe weight: common 3, ordinary 2, rare 1.</li>
<li>Dimension score = Σ(weight × grade credit) ÷ Σ(weight) × 100, with full credit 1, half 0.5 and none 0; probes not scored count in neither numerator nor denominator.</li>
<li>Editing compares only the {shared} common probes every product was tested on, so every product has the same denominator. An edit judged Editable in the UI but only partly or not at all present in the exported DOCX counts as Partial.</li>
<li>Total = display × 0.5 + editing × 0.3 + round trip × 0.2. Display weighs most because nothing else matters for a file that is wrong as soon as it opens.</li>
</ol>
<p>The weights and the 5:3:2 split are this benchmark's own choice. The unweighted raw counts and every verdict are public, so readers can recompute with their own weights.</p>"""
FAIRNESS_DESC = "QuireKit 自己做文档编辑器，需要一把客观的尺子衡量自己和同行。本页说明测试时间点、利益关系、保证客观的做法与盲评复核结果。"


def summary() -> str:
    """One-paragraph summary in the current language.

    @returns Text.
    """
    return L(SUMMARY, SUMMARY_EN)


def tier_meaning(weight: int) -> str:
    """What a tier covers.

    @param weight 3, 2 or 1.
    @returns Text.
    """
    return L(TIER_MEANING[weight], TIER_MEANING_EN[weight])


def grades_html() -> str:
    """The grade table.

    @returns HTML.
    """
    return L(GRADES_HTML, GRADES_HTML_EN)


def formula_html(shared: int) -> str:
    """The scoring formula.

    @param shared Number of common probes every product was tested on.
    @returns HTML.
    """
    return L(FORMULA_HTML, FORMULA_HTML_EN).format(shared=shared)


def report_text(rnd: Round, lang: str = "") -> str:
    """The round report in a language, falling back to Chinese.

    @param rnd Round.
    @param lang zh or en; the current language by default.
    @returns Markdown.
    """
    translated = rnd.results.parents[1] / "i18n/en" / f"round-{rnd.date}.md"
    if (lang == "en" or (not lang and en())) and translated.exists():
        return translated.read_text(encoding="utf-8")
    return (rnd.results / "report.zh-CN.md").read_text(encoding="utf-8")


def section(rnd: Round, number: int, lang: str = "") -> str:
    """Markdown of the numbered ## section of the round report.

    @param rnd Round.
    @param number 1-based section number; the translation keeps the Chinese section order.
    @param lang zh or en; the current language by default.
    @returns Section body.
    """
    parts = re.split(r"^## .*\n", report_text(rnd, lang), flags=re.M)
    return parts[number].strip() if len(parts) > number else ""


def findings_html(rnd: Round) -> str:
    """Main findings from the report.

    @param rnd Round.
    @returns HTML.
    """
    return markdown.markdown(section(rnd, 1))


def product_notes(rnd: Round, lang: str) -> dict[str, str]:
    """One summary line per product from the report's product section.

    @param rnd Round.
    @param lang zh or en.
    @returns Plain text by product id.
    """
    out = {}
    for line in section(rnd, 4, lang).splitlines():
        m = re.match(r"- \*\*(.+?)\*\*\s*[：:]\s*(.*)", line)
        if not m:
            continue
        names = m.group(1)
        for p in PRODUCTS:
            hit = p.name in names.split(" / ") or (p.id == "onlyoffice" and "ONLYOFFICE" in names) \
                or (p.id == "euro-office" and "Euro-Office" in names) \
                or (p.id == "wps" and "desktop" in names and "WPS" in names) or (p.id == "kdocs" and "web" in names and "WPS" in names) \
                or (lang == "en" and p.name.lower() == names.strip().lower())
            if hit:
                out[p.id] = re.sub(r"`([^`]*)`", r"\1", m.group(2))
    return out


PRODUCT_NOTES: dict[str, dict[str, str]] = {"zh": {}, "en": {}}


def product_note(pid: str) -> str:
    """The report's summary line of a product in the current language.

    @param pid Product id.
    @returns Text, empty when the report has none.
    """
    return PRODUCT_NOTES["en" if en() else "zh"].get(pid, "")


def fairness_zh(rnd: Round) -> str:
    """The fairness and disclosure page body.

    @param rnd Round.
    @returns HTML.
    """
    s = rnd.scores["products"]
    return f"""<h1>公正性说明</h1>
<h2>测试时间点</h2>
<p>全部测试在 <b>2026 年 12 月 5 日至 6 日</b>完成，每个产品的版本写在<a href="{url("products/")}">产品页</a>和各探针页上。
各产品都在持续更新，本测评只说明这一时间点的表现，不代表它们之后的版本。我们会按轮次重测，每一轮单独发布，旧轮次保留可查。</p>
<h2>为什么做这套测评</h2>
<p>QuireKit 自己做文档编辑器（参评产品之一 QuireKit Classic 就是我们开发的），所以需要一把客观的尺子，衡量自己和同行离 Word 还有多远。
我们把这把尺子整套公开：测试文件、判定标准、每一格的截图和原因、全部脚本，任何人都可以复测，也可以用它衡量自己的产品。完整缘由见<a href="{url("why/")}">为什么做这套测评</a>。</p>
<p>测评方开发参评产品，判定难免受质疑，所以下面这些做法让结果经得起核对。</p>
<h2>我们怎样保证客观</h2>
<ol>
<li><b>参照是 Word，不是我们。</b>“正确”指与 Microsoft Word 打开后的样子一致。即便某个产品更贴合 OOXML 规范，只要与 Word 不同也记为差异，Classic 同样适用。</li>
<li><b>同一批文件、同一套操作。</b>所有产品打开同样的 17 份探针文档，编辑按同一份<a href="{REPO}/blob/main/tools/edit/PROTOCOL.zh-CN.md">操作规程</a>执行，导出后都用同一版 Word 打开核对。</li>
<li><b>每一格判定都有证据。</b>每个探针页都放了 Word 参考截图、各产品的截图、编辑前后截图和文字原因。逐项数据、测试文件和全部脚本都在 <a href="{REPO}">GitHub</a> 上，任何人都能复测。</li>
<li><b>盲评复核。</b>显示判定做过一轮盲评：截图打乱、产品名换成字母，由两名独立判卷人重判，分歧再交第三方裁定。结果是没有发现偏袒 Classic，Classic 原判比盲评还低 0.3 分；原判对多数竞品偏严而不是偏宽，按盲评重算后排名不变。完整过程见<a href="{REPO}/blob/main/results/{rnd.date}/blind-pilot.zh-CN.md">盲评试判记录</a>。</li>
<li><b>编辑导出由程序核对。</b>界面里改成了还不够，我们用 73 条 XML 断言检查导出的 DOCX 里改动是否真的存在。这一步对所有产品一视同仁，Classic 因此被扣的分（编辑 79.5 → 76.0）是各产品里最多的之一。</li>
<li><b>Classic 不豁免。</b>Classic 的每个扣分项与其他产品一样公开在<a href="{url("products/classic/")}">产品页</a>，问题另记入<a href="{REPO}/blob/main/results/{rnd.date}/classic-backlog.zh-CN.md">待改进清单</a>。Classic 总分 {num(s.get("classic", {}).get("总分"))}，排在 WPS 桌面版（{num(s.get("wps", {}).get("总分"))}）之后，显示分低于 WPS 网页版。</li>
<li><b>不因格式差异扣分。</b>页数不同、分页前后移动、字体缺失造成的字形替换只记录不扣分，避免因测试机字体环境吃亏。</li>
<li><b>复用内核的产品单独处理。</b>Euro-Office、ElyDoc 这类复用成熟内核的产品，只抽样核对是否与原内核一致，结论写成“与某内核一致 / 不一致”，不重复计分。</li>
<li><b>口径可替换。</b>权重和 5:3:2 是我们自定的口径，所以同时公开不加权的原始计数和逐项数据，读者可以用自己的口径重算。</li>
</ol>
<h2>探针范围与局限</h2>
<p>探针范围有限：121 个探针由 AI 按我们给定的范围设计和执行，选的是市面上最常用的功能，以及多数人碰到过的冷门操作；无法还原 Word 的全部边缘情况，探针也可能不完整。得分只代表产品在这些探针上的表现，不等于完整的 DOCX 兼容性。</p>
<p>往返只在第一段末尾做一处小改，测的是“小改之后其余内容会不会丢”；保留原始文件包、只重写被改部分的产品在这一维容易拿满分。大范围编辑后改动是否写进文件，由编辑维度的 73 条 XML 断言核对。</p>
<h2>判定是怎么做的</h2>
<p>显示与往返的逐项判定由 AI 判卷人（Claude）对照 Word 参考截图完成；编辑操作在各产品界面里逐项执行并截图，往返用 Word 打开导出文件核对。
盲评就是为了检验这种方式会不会偏向测评方。判定标准见<a href="{url("method/")}">方法与计分</a>。</p>
<h2>纠错</h2>
<p>如果你是某个产品的开发者或用户，认为某项判定有误，请到 <a href="{REPO}/issues">GitHub Issues</a> 提出，附上截图或版本信息。
核实后我们会更正数据并重新生成本站，修改记录保留在仓库历史里。产品更新后希望复测，也可以在 Issues 里告诉我们。</p>
<p>更正记录：</p>
<ul>
<li>2026-12-07，MROffice：审阅类 6 个探针的显示原先缺截图未计分，补测后按新截图判定（2 正确、3 偏差、1 待复核）。中文特殊排版与文档级设置两份文件的编辑导出没有包含改动（前者页面视图下无法输入，后者文件本身为只读保护），往返的编辑一半由“保留”改为“待复核”。审阅类导出在已登录状态下仍跳转到登录页，无法判断原因，往返暂记待复核；若按无法导出计，MROffice 总分约 78.0，排名不变。更正后总分 79.1 → 79.0。</li>
<li>2026-12-09，WPS 桌面版：C13 公式 5 项探针（C13-01 至 C13-05）原因测试机缺数学字体回退被判“偏差”，且网站与总图误取了存在导出乱码的 PDF 渲染图而非编辑界面截图。按“字体缺失造成的字形替换只记录不扣分”规则并与 WPS 网页版保持一致，这 5 项改判为“正确”，网站与总图切换为对应的界面截图。更正后显示分 91.4 → 93.9，总分 95.4 → 96.7，排名不变。</li>
<li>2026-12-09，全部产品的显示：显示改为一律按编辑界面判定。Word 参考由导出 PDF 改为页面视图的界面截图；LibreOffice、Euro-Office 由各自导出 PDF 的渲染改为界面截图，WordCraft 改为编辑器画布的页面渲染；OfficeCLI 没有编辑界面，仍用 HTML 预览。PDF 只用于单列的“PDF 导出”核对，不计入总分。按新口径对全部产品逐项重判显示，55 项改判，主要原因是 LibreOffice 界面不显示中文加粗（其 PDF 中有）、原先 Word PDF 参考缺失的 SmartArt 与审阅类探针得以判定。显示分与总分变化：WPS 桌面版 93.9 → 94.1、96.7 → 96.8；QuireKit Classic 84.3 → 83.8、84.9 → 84.6；WPS 网页版 85.0 → 85.6、82.2 → 82.5；MROffice 70.8 → 70.4、79.0 → 78.8；LibreOffice 76.9 → 73.9、80.1 → 78.6；WordCraft 72.9 → 71.3、78.4 → 77.6；GenOffice 69.1 → 68.7、77.2 → 76.9；Euro-Office 66.7 → 66.4、75.1 → 75.0；ONLYOFFICE 67.8 → 68.0、74.6 → 74.7；docx-editor 77.2 → 76.9、72.8 → 72.6；OfficeCLI 47.3 → 47.0、68.7 → 68.6；Univer 55.7 → 53.7、54.0 → 53.0；JitWord 36.3 → 37.1、38.5 → 38.9。MROffice 升至第四，LibreOffice 降至第五，其余排名不变。逐项改动见 <a href="{REPO}/blob/main/results/{rnd.date}/rejudge/diff.csv">rejudge/diff.csv</a>。</li>
</ul>
<h2>未覆盖的产品</h2>
<p>永中 Office 没有 macOS 桌面版，本轮未测。有的产品许可禁止用于基准测试，本测评不包含这类产品。</p>"""


def fairness_en(rnd: Round) -> str:
    """The fairness and disclosure page body in English.

    @param rnd Round.
    @returns HTML.
    """
    s = rnd.scores["products"]
    return f"""<h1>Fairness</h1>
<h2>Point in time</h2>
<p>All testing was done on <b>5–6 December 2026</b>. Each product's version is on the <a href="{url("products/")}">products page</a> and on every probe page.
Every product keeps changing; this benchmark describes that point in time only, not later versions. We re-test in rounds, publish each round separately and keep earlier rounds available.</p>
<h2>Why we built this</h2>
<p>QuireKit builds document editors (QuireKit Classic, one of the tested products, is ours), so we need an objective yardstick for how far we and our peers are from Word.
We publish the whole yardstick: test files, grading rules, the screenshots and reason behind every cell, and every script. Anyone can re-test, or use it to measure their own product. The full story is on <a href="{url("why/")}">why we built this</a>.</p>
<p>When the tester also builds a tested product, its verdicts invite doubt, so the practices below make the results checkable.</p>
<h2>How we keep it objective</h2>
<ol>
<li><b>Word is the reference, not us.</b> “Correct” means it looks the same as Microsoft Word after opening. Even if a product follows the OOXML specification more closely, a difference from Word is recorded as a difference. This applies to Classic too.</li>
<li><b>Same files, same operations.</b> Every product opens the same 17 probe documents, edits follow the same <a href="{REPO}/blob/main/tools/edit/PROTOCOL.zh-CN.md">protocol</a> (Chinese), and every export is checked in the same version of Word.</li>
<li><b>Evidence for every verdict.</b> Each probe page has Word's reference screenshot, each product's screenshot, before/after edit screenshots and a written reason. All verdicts, test files and scripts are on <a href="{REPO}">GitHub</a>, so anyone can re-test.</li>
<li><b>Blind review.</b> Display verdicts went through a blind round: screenshots shuffled, product names replaced by letters, re-judged by two independent judges, with disagreements settled by a third. No bias in Classic's favour was found; Classic's original score was 0.3 points lower than the blind one. The original verdicts were stricter, not looser, on most competitors, and the ranking did not change after re-scoring. See the <a href="{REPO}/blob/main/results/{rnd.date}/blind-pilot.zh-CN.md">blind pilot record</a> (Chinese).</li>
<li><b>Exported edits are checked by program.</b> Making a change in the UI is not enough: 73 XML assertions check whether the change actually exists in the exported DOCX. This applies to every product alike, and Classic lost among the most points from it (editing 79.5 → 76.0).</li>
<li><b>No exemption for Classic.</b> Every Classic deduction is public on its <a href="{url("products/classic/")}">product page</a> like any other, and its issues are tracked in a <a href="{REPO}/blob/main/results/{rnd.date}/classic-backlog.zh-CN.md">backlog</a> (Chinese). Classic scores {num(s.get("classic", {}).get("总分"))}, behind WPS Office (desktop) at {num(s.get("wps", {}).get("总分"))}, and its display score is below WPS Office (web).</li>
<li><b>No penalty for incidental differences.</b> Page count, page breaks moving and glyph substitution from missing fonts are recorded but not penalised, so no product loses points to the test machine's fonts.</li>
<li><b>Products reusing an engine are handled separately.</b> Products such as Euro-Office and ElyDoc that reuse a mature engine are only sampled to confirm whether they match that engine, and are not scored twice.</li>
<li><b>Replaceable weights.</b> The weights and the 5:3:2 split are our choice, so the unweighted raw counts and every verdict are published for anyone to recompute.</li>
</ol>
<h2>Probe scope and limits</h2>
<p>Probe coverage is limited: the 121 probes were designed and run by AI within the scope we set, covering the most common features plus the less common operations most people have run into. They cannot reproduce every edge case in Word and may be incomplete. Scores describe these probes only, not full DOCX compatibility.</p>
<p>The round trip makes one small edit at the end of the first paragraph, so it tests whether the rest survives a small change; products that keep the original package and rewrite only the edited parts score full marks here easily. Whether larger edits reach the file is checked by the 73 XML assertions of the editing dimension.</p>
<h2>How verdicts were made</h2>
<p>Display and round-trip verdicts were made by an AI judge (Claude) against Word's reference screenshots; edits were performed in each product's UI and screenshotted, and round trips were checked by opening the exported files in Word.
The blind review exists to test whether this approach favours the tester. The grading rules are on the <a href="{url("method/")}">method page</a>.</p>
<h2>Corrections</h2>
<p>If you build or use one of these products and think a verdict is wrong, please open a <a href="{REPO}/issues">GitHub issue</a> with a screenshot or version details.
Once verified we correct the data and rebuild the site; the change history stays in the repository. If a product has been updated and you would like a re-test, tell us in Issues too.</p>
<p>Correction log:</p>
<ul>
<li>2026-12-07, MROffice: the display of the 6 review probes had no screenshots and was not scored; it was re-tested and judged from new screenshots (2 correct, 3 deviated, 1 pending review). For the Chinese typography and document settings files the edited export did not contain the edit (the first cannot take input in page view, the second is read-only protected by the file itself), so the edited half of the round trip changed from preserved to pending review. The review file's export still redirects to a sign-in page while signed in and the cause is unclear, so its round trip stays pending review; counted as export failed, MROffice would total about 78.0 with the same rank. After the correction its total moves from 79.1 to 79.0.</li>
<li>2026-12-09, WPS Office (desktop): the 5 equation probes (C13-01 to C13-05) had been marked “Deviation” due to math-font fallback on the test machine, and the site and overview figures picked the PDF-export renders (which had missing-font mojibake) instead of the UI screenshots. Under the rule that glyph substitution from missing fonts is not penalised—matching how WPS Office (web) was judged—all 5 items are corrected to “Correct” and switched to the UI screenshots. Display moves from 91.4 to 93.9 and total from 95.4 to 96.7 with the same rank.</li>
<li>2026-12-09, display for all products: display is now judged on the editing interface only. Word's reference changed from its exported PDF to page-view interface screenshots; LibreOffice and Euro-Office changed from renders of their own PDF exports to interface screenshots, and WordCraft to its editor canvas's page rendering; OfficeCLI has no editing interface and still uses its HTML preview. PDF is used only for the separate “PDF export” check, which does not count toward the total. Display was re-judged item by item for every product on this basis, changing 55 verdicts, mainly because LibreOffice's interface does not show Chinese bold (its PDF does) and because SmartArt and review probes whose Word PDF reference was empty could now be judged. Display and total changes: WPS Office (desktop) 93.9 → 94.1, 96.7 → 96.8; QuireKit Classic 84.3 → 83.8, 84.9 → 84.6; WPS Office (web) 85.0 → 85.6, 82.2 → 82.5; MROffice 70.8 → 70.4, 79.0 → 78.8; LibreOffice 76.9 → 73.9, 80.1 → 78.6; WordCraft 72.9 → 71.3, 78.4 → 77.6; GenOffice 69.1 → 68.7, 77.2 → 76.9; Euro-Office 66.7 → 66.4, 75.1 → 75.0; ONLYOFFICE 67.8 → 68.0, 74.6 → 74.7; docx-editor 77.2 → 76.9, 72.8 → 72.6; OfficeCLI 47.3 → 47.0, 68.7 → 68.6; Univer 55.7 → 53.7, 54.0 → 53.0; JitWord 36.3 → 37.1, 38.5 → 38.9. MROffice moves up to fourth and LibreOffice down to fifth; other ranks are unchanged. Item-level changes are in <a href="{REPO}/blob/main/results/{rnd.date}/rejudge/diff.csv">rejudge/diff.csv</a>.</li>
</ul>
<h2>Products not covered</h2>
<p>Yozo Office has no macOS desktop version and was not tested this round. Products whose licence forbids benchmarking are not included.</p>"""


def fairness(rnd: Round) -> str:
    """The fairness page body in the current language.

    @param rnd Round.
    @returns HTML.
    """
    return fairness_en(rnd) if en() else fairness_zh(rnd)


WHY_DESC_ZH = ("为什么 QuireKit 要做这套公开测评：让大家看清 QuireKit Classic 真实做到了什么程度。Classic 不是套壳，"
               "自研 DOCX 转换与分页排版引擎，底层开源；目标是 AI 原生、全部在浏览器里完成。")
WHY_DESC_EN = ("Why QuireKit runs this public benchmark: to show exactly how far QuireKit Classic has come. Classic is not a "
               "wrapper; it has its own DOCX conversion and pagination engine, with an open-source foundation, and aims to be "
               "AI-native and run entirely in the browser.")


def why() -> str:
    """The page on why the benchmark exists and how Classic is built.

    @returns HTML.
    """
    if en():
        return f"""<h1>Why we built this benchmark</h1>
<p class="lead">QuireKit builds document editors, and QuireKit Classic is one of the 13 editors tested here. This page explains why we chose to measure it in public, alongside mature office suites and this year's open-source and AI editors.</p>
<h2>New editors are hard to trust</h2>
<p>People hesitate to adopt a new editor less because it lacks features than because they cannot predict how stable it is: will a Word file from a client open correctly, and will the client still be able to open it after it is edited and saved?
Rather than tell you Classic is compatible, we measured it with a public yardstick. You can see where Classic stands today and where it still falls short, probe by probe, with screenshots and reasons, next to every other editor.</p>
<h2>How Classic is built</h2>
<ul class="why-points">
<li><b>Not a wrapper.</b> Classic does not put a new interface on top of an existing office suite or conversion service. The first line of its DOCX conversion was written in March 2026. We built our own document syntax tree (LitAST) and the two-way conversion between the editor and DOCX, so every step from reading to editing to writing DOCX back is our own code, and when something breaks we can trace it to the root and fix it.</li>
<li><b>An open-source foundation.</b> The pagination and layout engine, canvas rendering and input method (IME) composition are our own work, open source under the MIT licence at <a href="https://github.com/quirekit/quirekit">github.com/quirekit/quirekit</a>. Classic is built on that open framework: we use it ourselves first.</li>
<li><b>Standard first, checked against Word.</b> Development implements the OOXML standard first; where the standard leaves room, Word's actual behaviour decides.</li>
</ul>
<h2>What we are aiming for</h2>
<ul class="why-points">
<li><b>AI-native.</b> Every product is designed from the start so AI can read and edit documents through it.</li>
<li><b>Everything in the browser.</b> Opening, editing, displaying, converting and downloading all happen in the browser, and files do not need to leave it. In this benchmark Classic opened, edited and exported DOCX locally in the browser.</li>
<li><b>Browser first, server optional.</b> We may later offer server-side parsing for faster integration, but the first goal is a complete editor suite that runs purely in the browser.</li>
</ul>
<h2>How we keep it stable</h2>
<ul class="why-points">
<li><b>Thousands of real documents.</b> Our internal regression corpus holds 3,923 distinct real-world DOCX files. In the 2026-11-19 baseline, 3,841 of them completed the full import, export and reopen cycle.</li>
<li><b>Problems found here get fixed.</b> We are closing the shortcomings this benchmark found in Classic, common and ordinary features first, and tick each one on the public <a href="{url("classic-progress/")}">progress checklist</a> as its fix lands; fixes are re-tested in the next round.</li>
</ul>
<h2>This page and the results</h2>
<p>This page is about our motives. The benchmark itself applies the same rules to every product and does not exempt Classic; see the <a href="{url("fairness/")}">fairness note</a> for how verdicts were made and blind-reviewed, and Classic's <a href="{url("products/classic/")}">product page</a> for every one of its deductions.</p>"""
    return f"""<h1>为什么做这套测评</h1>
<p class="lead">QuireKit 做文档编辑器，QuireKit Classic 是本次 13 款参评产品之一。这一页说明我们为什么把它放到公开的尺子下，和成熟办公软件、今年新出现的开源与 AI 编辑器一起衡量。</p>
<h2>新编辑器难在让人放心</h2>
<p>很多人不敢用新出现的编辑器，往往不是嫌功能少，而是没法预判它稳不稳：客户发来的 Word 打开会不会乱，改完存回去，对方还能不能正常打开。
与其由我们自己说“兼容性很好”，不如用一把公开的尺子量出来：Classic 现在做到哪一步、哪里还不行，和其他产品放在一起，逐项给出截图和原因。</p>
<h2>Classic 是怎么做出来的</h2>
<ul class="why-points">
<li><b>不是套壳。</b>Classic 没有在现成的办公套件或文档转换服务外面包一层界面。2026 年 3 月写下 DOCX 转换的第一行代码，之后自研了文档语法树（LitAST）和编辑器与 DOCX 之间的双向转换。从读取、编辑到写回 DOCX，每一步都是我们自己的代码，出了问题能追到根上去修。</li>
<li><b>底层自研并开源。</b>分页与排版引擎、Canvas 渲染、输入法（IME）组合输入等底层能力都是自己写的，以 MIT 许可开源在 <a href="https://github.com/quirekit/quirekit">github.com/quirekit/quirekit</a>。Classic 就构建在这套开源框架上，我们自己先用。</li>
<li><b>先按标准实现，再对照 Word 核对。</b>开发优先实现 OOXML 标准；标准留有余地的地方，以 Word 的实际表现为准。</li>
</ul>
<h2>我们的目标</h2>
<ul class="why-points">
<li><b>AI 原生。</b>每个产品从设计起就让 AI 能读懂、能修改文档。</li>
<li><b>全部在浏览器里完成。</b>打开、编辑、显示、转换、下载都在浏览器端完成，文件不用离开浏览器。本次测评中，Classic 的打开、编辑和导出 DOCX 都在浏览器本地完成。</li>
<li><b>浏览器优先，服务端可选。</b>以后可能提供服务端解析，方便更快地接入，但第一目标是纯浏览器端的完整编辑器套件。</li>
</ul>
<h2>稳定性怎么保证</h2>
<ul class="why-points">
<li><b>几千份真实文档回归。</b>内部回归语料有 3,923 份不同的真实 DOCX。2026-11-19 的基线中，其中 3,841 份完成了导入、导出与重新打开的全流程。</li>
<li><b>发现的问题近期补齐。</b>本次测评在 Classic 上发现的短板，我们正按常用、一般功能优先的顺序逐项补齐，进度公开在<a href="{url("classic-progress/")}">短板补齐进度</a>里，修好一项打一个钩，下一轮测评复测。</li>
</ul>
<h2>这一页和测评结果的关系</h2>
<p>这一页讲的是我们的动机。测评本身对所有产品用同一套规则，Classic 不豁免：判定方法与盲评复核见<a href="{url("fairness/")}">公正性说明</a>，Classic 的每一项扣分见它的<a href="{url("products/classic/")}">产品页</a>。</p>"""


FAIRNESS_DESC_EN = ("QuireKit builds document editors and needs an objective yardstick for itself and its peers. This page covers "
                    "the point in time, our interest, how we keep the results objective, and the blind-review results.")


def llms(rnd: Round, lang: str) -> str:
    """llms.txt of one language: a summary and an index of every page's Markdown version.

    @param rnd Round.
    @param lang zh or en.
    @returns Text.
    """
    zh = lang == "zh"
    site = SITE_URL + ("" if zh else "en/")
    s = rnd.scores["products"]
    ranked = sorted((p for p in PRODUCTS if s.get(p.id, {}).get("总分") is not None), key=lambda p: -s[p.id]["总分"])
    name = (lambda p: p.name) if zh else (lambda p: EN_NAMES.get(p.id, p.name))
    md = lambda path: f"{site}{path}index.md"
    if zh:
        lines = ["# DOCX 兼容性测评 2026-12（QuireKit docx-bench）", "",
                 f"> {SUMMARY} 测试时间 2026-12-05 至 2026-12-06，结果只代表当时的版本。", "",
                 "QuireKit 自己做文档编辑器（参评的 QuireKit Classic），这套测评是衡量自己和同行的公开尺子；盲评复核未发现偏袒，详见公正性说明。"
                 "每个页面都有 Markdown 版（页面地址后加 index.md），下面的链接都指向 Markdown 版。全部核心内容合在一个文件里："
                 f"{SITE_URL}llms-full.txt 。English: {SITE_URL}en/llms.txt", "",
                 "## 总分（满分 100；显示:编辑:往返 = 5:3:2）", ""]
        lines += [f"{i}. {name(p)} {p.version}：总分 {num(s[p.id]['总分'])}，显示 {num(s[p.id]['显示'])}，"
                  f"编辑 {num(s[p.id]['编辑'])}，往返 {num(s[p.id]['往返'])}" for i, p in enumerate(ranked, 1)]
        lines += ["", "Euro-Office（ONLYOFFICE 分支）编辑沿用 ONLYOFFICE 抽样结果；WPS 桌面版编辑按约定记满分。", "", "## 页面", ""]
        pages = [("", "总览"), ("report/", "完整报告"), ("method/", "方法与计分，常用/一般/冷门探针清单"),
                 ("why/", "为什么做这套测评"), ("fairness/", "公正性说明"), ("classic-progress/", "Classic 短板补齐进度"),
                 ("probes/", "全部探针判定矩阵"), ("products/", "参评产品与版本"), ("compare/", "两两对比（任选两款产品）"),
                 ("data/", "数据下载 CSV/JSON")]
        heads = ("## 产品（每项扣分与原因）", "## 探针（每个产品的截图与判定原因）", "## 可选", "源码与测试文件")
    else:
        lines = ["# DOCX Compatibility Benchmark 2026-12 (QuireKit docx-bench)", "",
                 f"> {SUMMARY_EN} Tested 2026-12-05 to 2026-12-06; results reflect those versions only.", "",
                 "QuireKit builds document editors (QuireKit Classic is one of the tested products); this benchmark is its public "
                 "yardstick for itself and its peers. A blind re-judging found no bias in Classic's favour. Every page has a Markdown "
                 "version (append index.md to its URL), and the links below point to it. All core content in one file: "
                 f"{SITE_URL}en/llms-full.txt. 中文：{SITE_URL}llms.txt", "",
                 "## Total scores (out of 100; display : editing : round trip = 5 : 3 : 2)", ""]
        lines += [f"{i}. {name(p)} {p.version}: total {num(s[p.id]['总分'])}, display {num(s[p.id]['显示'])}, "
                  f"editing {num(s[p.id]['编辑'])}, round trip {num(s[p.id]['往返'])}" for i, p in enumerate(ranked, 1)]
        lines += ["", "Euro-Office (an ONLYOFFICE fork) inherits ONLYOFFICE's sampled editing score; WPS Office (desktop) is credited full editing by convention.",
                  "", "## Pages", ""]
        pages = [("", "Overview"), ("report/", "Full report"), ("method/", "Method, scoring and the common/ordinary/rare probe lists"),
                 ("why/", "Why we built this"), ("fairness/", "Fairness"), ("classic-progress/", "QuireKit Classic progress on the shortcomings found"),
                 ("probes/", "Verdict matrix of all probes"), ("products/", "Tested editors and versions"),
                 ("compare/", "Head-to-head (pick any two editors)"), ("data/", "Data CSV/JSON")]
        heads = ("## Editors (every deduction and its reason)", "## Probes (screenshots and verdict reasons for every editor)",
                 "## Optional", "Source code and test files")
    lines += [f"- [{t}]({md(p)})" for p, t in pages]
    lines += ["", heads[0], ""] + [f"- [{name(p)}]({md(f'products/{p.id}/')})" for p in ranked]
    tr = translate
    lines += ["", heads[1], ""] + [f"- [{p.id} {tr(p.name)}]({md(f'probes/{p.id}/')}): {tr(p.category_name)}, {tr(p.tier)}"
                                   for p in rnd.probes]
    lines += ["", heads[2], "", f"- [{heads[3]}]({REPO})", ""]
    return "\n".join(lines) + "\n"


def llms_full(rnd: Round, root) -> str:
    """llms-full.txt of one language: the core pages' Markdown in one file.

    @param rnd Round.
    @param root Language root of the built site.
    @returns Text.
    """
    order = ["", "why/", "fairness/", "method/", "report/", "classic-progress/", "products/"]
    order += [f"products/{p.id}/" for p in PRODUCTS]
    parts = [(root / path / "index.md").read_text(encoding="utf-8") for path in order if (root / path / "index.md").exists()]
    return "\n\n".join(parts)
