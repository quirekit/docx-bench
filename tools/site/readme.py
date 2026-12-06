"""Write the repository README from the same round data as the site.

The README is often the first thing search engines and language models read about the benchmark, so it leads with
what was tested, when, and the results, then links every product to its page with the reasons for each deduction.
"""
from __future__ import annotations

from .content import SUMMARY, section
from .data import PRODUCTS, TIERS, Round
from .html import REPO, SITE_URL, num


def readme(rnd: Round) -> str:
    """The README text.

    @param rnd Round.
    @returns Markdown.
    """
    s = rnd.scores["products"]
    ranked = sorted((p for p in PRODUCTS if s.get(p.id, {}).get("总分") is not None), key=lambda p: -s[p.id]["总分"])
    rows = []
    for i, p in enumerate(ranked, 1):
        v = s[p.id]
        star = "*" if v.get("inherited") else ""
        rows.append(f"| {i} | [{p.name}]({SITE_URL}products/{p.id}/) | {p.version} | **{num(v['总分'])}**{star} | "
                    f"{num(v['显示'])} | {num(v['编辑'])}{star} | {num(v['往返'])} |")
    en_rows = [f"| {i} | [{p.name}]({SITE_URL}products/{p.id}/) | {p.version} | {num(s[p.id]['总分'])} | "
               f"{num(s[p.id]['显示'])} | {num(s[p.id]['编辑'])} | {num(s[p.id]['往返'])} |" for i, p in enumerate(ranked, 1)]
    counts = {t: sum(p.weight == t for p in rnd.probes) for t in TIERS}
    cats = "、".join(f"{c['name']}" for c in rnd.categories)
    return f"""# DOCX 兼容性测评（docx-bench）：13 款文档编辑器的 Word 兼容性对比 · 2026-12

**在线报告：[{SITE_URL}]({SITE_URL})**　|　[全部探针]({SITE_URL}probes/) · [两两对比]({SITE_URL}compare/) · [方法与计分]({SITE_URL}method/) · [公正性说明]({SITE_URL}fairness/) · [数据下载]({SITE_URL}data/)

{SUMMARY}

> **测试时间点**：2026-12-05 至 2026-12-06。各产品都在持续更新，结果只代表测试时的版本，不代表之后的表现。版本号见下表。

## 总分

满分 100。总分 = 显示 × 0.5 + 编辑 × 0.3 + 往返 × 0.2；探针按常用 3、一般 2、冷门 1 加权。点产品名可以看到它的每一项扣分、原因和截图。

| # | 产品 | 测试版本 | 总分 | 显示 | 编辑 | 往返 |
| --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(rows)}

\\* Euro-Office 是 ONLYOFFICE 的分支，编辑抽样 9 项全部与 ONLYOFFICE 一致，编辑分沿用 ONLYOFFICE。WPS 桌面版作为成熟办公软件的对照线，编辑按约定记满分。OfficeCLI 没有编辑界面，编辑用命令行。参考软件为 Microsoft Word for Mac 16.115.2。

## 主要发现

{section(rnd, "一、")}

## 测了什么

- **{len(rnd.probes)} 个特性探针**，分 {len(rnd.categories)} 类：{cats}。每个探针在测试文档里独占一页，由 Word 保存。
- **按常用程度分三档**：常用 {counts[3]} 个（权重 3）、一般 {counts[2]} 个（权重 2）、冷门 {counts[1]} 个（权重 1）。每一档包含哪些探针见[方法与计分]({SITE_URL}method/#tiers)。
- **三个维度**：
  - 显示：打开后与 Word 的样子是否一致。
  - 编辑：能否在界面里完成该探针的修改，且导出的 DOCX 里真的带上了改动。
  - 往返：保存后用 Word 打开是否完好，分“原样保存”和“编辑后保存”两次。
- 页数不同、分页位置移动、字体缺失造成的字形替换只记录、不扣分。

## 为什么做这套测评

QuireKit 自己做文档编辑器（参评产品之一 QuireKit Classic 就是我们开发的），所以需要一把客观的尺子，衡量自己和同行离 Word 还有多远。我们把这把尺子整套公开：测试文件、判定标准、每一格的截图和原因、全部脚本，任何人都可以复测，也可以用它衡量自己的产品。

测评方开发参评产品，判定难免受质疑，所以下面这些做法让结果经得起核对：

- 以 Microsoft Word 为参照，所有产品用同一批文件、同一份编辑操作规程。
- 每一格判定都附截图和原因；逐项数据、测试文件和脚本全部开源，可以复测。
- 显示判定做过盲评复核：产品名换成字母，由两名独立判卷人重判。结果没有发现偏袒 Classic，原判对多数竞品偏严，按盲评重算后排名不变。详见[盲评试判记录](results/{rnd.date}/blind-pilot.zh-CN.md)。
- Classic 的扣分项和其他产品一样逐条公开，另有[待改进清单](results/{rnd.date}/classic-backlog.zh-CN.md)。

完整说明见[公正性说明]({SITE_URL}fairness/)。认为某项判定有误，请在 [Issues]({REPO}/issues) 里附截图或版本信息反馈，核实后更正并重新发布。

## 仓库内容

```
documents/probes/   17 份探针文档（docx）与清单 catalog.yaml
documents/reference/ Word 导出的参考 PDF
results/{rnd.date}/  逐项判定：verdicts/（显示与往返）、edit/（编辑）、edit-check/（导出核对）、kernel-check/（内核抽样），报告与盲评记录
tools/              出图、编辑操作、Word 复核、导出核对断言、计分与网站生成脚本
site/               生成好的报告网站（GitHub Pages）
METHODOLOGY.zh-CN.md 测评方法；JUDGING.zh-CN.md 判定细则；products/ 产品清单与测试入口
```

截图原件体积较大（约 14 GB），不放在仓库里；网站上的截图是压缩后的副本。出图、编辑与 Word 复核的命令见 [tools/README.zh-CN.md](tools/README.zh-CN.md)。

```bash
python3 tools/report/score.py results/{rnd.date}            # 重算分数
python3 -m tools.edit.check.run results/{rnd.date}          # 重跑编辑导出核对
python3 -m tools.site.build results/{rnd.date}              # 重新生成网站与本 README
```

## 引用与许可

引用请注明“QuireKit DOCX 兼容性测评 2026-12”并附链接 {SITE_URL}。
脚本采用 MIT；测试文档、判定数据与报告文字采用 CC BY 4.0。

## English summary

**docx-bench** is an open DOCX compatibility benchmark for document editors, December 2026. {len(rnd.probes)} Word feature
probes ({counts[3]} common, {counts[2]} ordinary, {counts[1]} rare) were opened in 13 editors and judged against Microsoft Word
for **display**, **editing** and **round trip** (save, then reopen in Word), weighted 5 : 3 : 2. Every verdict comes with
screenshots and a written reason. Tested 2026-12-05/06; results reflect those versions only. QuireKit builds document
editors (QuireKit Classic is one of the tested products), so it built this open yardstick to measure itself and its peers;
a blind re-judging found no bias in Classic's favour.

| # | Editor | Version | Total | Display | Editing | Round trip |
| --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(en_rows)}

Full report with per-feature screenshots: {SITE_URL}
"""
