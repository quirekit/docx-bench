"""Written text of the site: summary, tier meanings, grades, scoring, fairness and llms.txt.

Findings and product notes come from the round's report.zh-CN.md so the site and the report never disagree.
"""
from __future__ import annotations

import re

import markdown

from .data import PRODUCTS, Round
from .html import REPO, SITE_URL, num, url

SITE = SITE_URL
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
FAIRNESS_DESC = "QuireKit 自己做文档编辑器，需要一把客观的尺子衡量自己和同行。本页说明测试时间点、利益关系、保证客观的做法与盲评复核结果。"


def section(rnd: Round, heading: str) -> str:
    """Markdown of one ## section of the round report.

    @param rnd Round.
    @param heading Heading prefix such as 一、.
    @returns Section body.
    """
    text = (rnd.results / "report.zh-CN.md").read_text(encoding="utf-8")
    m = re.search(rf"^## {re.escape(heading)}.*?\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1).strip() if m else ""


def findings_html(rnd: Round) -> str:
    """Main findings from the report.

    @param rnd Round.
    @returns HTML.
    """
    return markdown.markdown(section(rnd, "一、"))


def product_notes(rnd: Round) -> dict[str, str]:
    """One summary line per product from the report's product section.

    @param rnd Round.
    @returns Plain text by product id.
    """
    out = {}
    for line in section(rnd, "四、").splitlines():
        m = re.match(r"- \*\*(.+?)\*\*：(.*)", line)
        if not m:
            continue
        for p in PRODUCTS:
            if p.name in m.group(1).split(" / ") or (p.id == "onlyoffice" and "ONLYOFFICE" in m.group(1)) \
                    or (p.id == "euro-office" and "Euro-Office" in m.group(1)):
                out[p.id] = re.sub(r"`([^`]*)`", r"\1", m.group(2))
    return out


PRODUCT_NOTES: dict[str, str] = {}


def fairness(rnd: Round) -> str:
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
我们把这把尺子整套公开：测试文件、判定标准、每一格的截图和原因、全部脚本，任何人都可以复测，也可以用它衡量自己的产品。</p>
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
<h2>判定是怎么做的</h2>
<p>显示与往返的逐项判定由 AI 判卷人（Claude）对照 Word 参考截图完成；编辑操作在各产品界面里逐项执行并截图，往返用 Word 打开导出文件核对。
盲评就是为了检验这种方式会不会偏向测评方。判定标准见<a href="{url("method/")}">方法与计分</a>。</p>
<h2>纠错</h2>
<p>如果你是某个产品的开发者或用户，认为某项判定有误，请到 <a href="{REPO}/issues">GitHub Issues</a> 提出，附上截图或版本信息。
核实后我们会更正数据并重新生成本站，修改记录保留在仓库历史里。产品更新后希望复测，也可以在 Issues 里告诉我们。</p>
<h2>未覆盖的产品</h2>
<p>永中 Office 没有 macOS 桌面版，本轮未测。有的产品许可禁止用于基准测试，本测评不包含这类产品。</p>"""


def llms(rnd: Round) -> str:
    """llms.txt: a plain summary for language models with links to every key page.

    @param rnd Round.
    @returns Text.
    """
    s = rnd.scores["products"]
    ranked = sorted((p for p in PRODUCTS if s.get(p.id, {}).get("总分") is not None), key=lambda p: -s[p.id]["总分"])
    lines = [f"# DOCX 兼容性测评 2026-12（QuireKit docx-bench）", "",
             f"> {SUMMARY} 测试时间 2026-12-05 至 2026-12-06，结果只代表当时的版本。", "",
             "QuireKit 自己做文档编辑器（参评的 QuireKit Classic），这套测评是衡量自己和同行的公开尺子；盲评复核未发现偏袒，详见公正性说明。", "",
             "## 总分（满分 100；显示:编辑:往返 = 5:3:2）", ""]
    for i, p in enumerate(ranked, 1):
        v = s[p.id]
        lines.append(f"{i}. {p.name} {p.version}：总分 {num(v['总分'])}，显示 {num(v['显示'])}，编辑 {num(v['编辑'])}，往返 {num(v['往返'])}")
    lines += ["", "Euro-Office（ONLYOFFICE 分支）编辑沿用 ONLYOFFICE 抽样结果；WPS 桌面版编辑按约定记满分。", "",
              "## 页面", "",
              f"- [总览]({SITE_URL})", f"- [完整报告]({SITE_URL}report/)", f"- [方法与计分，常用/一般/冷门探针清单]({SITE_URL}method/)",
              f"- [公正性说明]({SITE_URL}fairness/)", f"- [全部探针判定矩阵]({SITE_URL}probes/)", f"- [两两对比]({SITE_URL}compare/)",
              f"- [数据下载 CSV/JSON]({SITE_URL}data/)", f"- [源码与测试文件]({REPO})", "", "## 产品页", ""]
    lines += [f"- [{p.name}]({SITE_URL}products/{p.id}/)" for p in PRODUCTS]
    lines += ["", "## English summary", "",
              "An open DOCX compatibility benchmark (December 2026): 121 Word feature probes opened in 13 document editors "
              "(WPS, LibreOffice, ONLYOFFICE, QuireKit Classic, WordCraft, MROffice, GenOffice, docx-editor, OfficeCLI, Univer, "
              "JitWord, Euro-Office), judged against Microsoft Word for display, editing and round trip, with screenshots and "
              "reasons for every verdict. Results reflect the versions tested on 2026-12-05/06 only.", ""]
    return "\n".join(lines) + "\n"
