"""Write the repository README from the same round data as the site.

The README is often the first thing search engines and language models read about the benchmark, so it leads with
what was tested, when, and the results, then links every product to its page with the reasons for each deduction.
"""
from __future__ import annotations

import re

from .content import SUMMARY, SUMMARY_EN, section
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

**在线报告：[{SITE_URL}]({SITE_URL})**　|　[全部探针]({SITE_URL}probes/) · [两两对比]({SITE_URL}compare/) · [方法与计分]({SITE_URL}method/) · [为什么做]({SITE_URL}why/) · [公正性说明]({SITE_URL}fairness/) · [数据下载]({SITE_URL}data/)

**English: [below](#english) · [README.en.md](README.en.md) · [{SITE_URL}en/]({SITE_URL}en/)**

{SUMMARY}

> **测试时间点**：2026-12-05 至 2026-12-06。各产品都在持续更新，结果只代表测试时的版本，不代表之后的表现。版本号见下表。
>
> **探针范围有限**：121 个探针由 AI 按我们给定的范围设计和执行，选的是市面上最常用的功能，以及多数人碰到过的冷门操作；无法还原 Word 的全部边缘情况，探针也可能不完整。得分只代表产品在这些探针上的表现，不等于完整的 DOCX 兼容性。

## 总分

满分 100。总分 = 显示 × 0.5 + 编辑 × 0.3 + 往返 × 0.2；探针按常用 3、一般 2、冷门 1 加权。点产品名可以看到它的每一项扣分、原因和截图。

| # | 产品 | 测试版本 | 总分 | 显示 | 编辑 | 往返 |
| --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(rows)}

\\* Euro-Office 是 ONLYOFFICE 的分支，编辑抽样 9 项全部与 ONLYOFFICE 一致，编辑分沿用 ONLYOFFICE。WPS 桌面版作为成熟办公软件的对照线，编辑按约定记满分。OfficeCLI 没有编辑界面，编辑用命令行。参考软件为 Microsoft Word for Mac 16.115.2。

## 主要发现

{section(rnd, 1, "zh")}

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

新编辑器难在让人放心：没人能预判它打开客户的 Word 会不会乱、改完存回去还能不能用。与其自己说兼容性好，不如公开量给大家看。关于 Classic：

- **不是套壳**：2026 年 3 月写下 DOCX 转换的第一行代码，自研文档语法树（LitAST）与编辑器⇄DOCX 双向转换，整条链路都是自己的代码。
- **底层开源**：分页排版引擎、Canvas 渲染、输入法组合输入以 MIT 开源在 [quirekit/quirekit](https://github.com/quirekit/quirekit)，Classic 构建在这套框架上。
- **目标**：AI 原生；打开、编辑、显示、转换、下载全部在浏览器里完成，文件不离开浏览器。
- **回归语料**：3,923 份真实 DOCX，2026-11-19 基线中 3,841 份完成导入、导出与重新打开全流程。本测评发现的短板正在逐项补齐，进度见 [Classic 短板补齐进度]({SITE_URL}classic-progress/)，修好一项打一个钩，下一轮复测。

详见[为什么做这套测评]({SITE_URL}why/)。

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

{english(rnd)}"""


def english(rnd: Round) -> str:
    """The English README as a section of the Chinese one, so the repository page carries both languages.

    @param rnd Round.
    @returns Markdown.
    """
    text = readme_en(rnd)
    text = re.sub(r"\A# .*\n", "", text)
    text = re.sub(r"^\*\*中文：.*\n\n", "", text, flags=re.M)
    text = re.sub(r"^## ", "### ", text, flags=re.M)
    return "## English\n\n" + text.lstrip()


def readme_en(rnd: Round) -> str:
    """The English README text.

    @param rnd Round.
    @returns Markdown.
    """
    s = rnd.scores["products"]
    ranked = sorted((p for p in PRODUCTS if s.get(p.id, {}).get("总分") is not None), key=lambda p: -s[p.id]["总分"])
    names = {"wps": "WPS Office (desktop)", "kdocs": "WPS Office (web)"}
    site = SITE_URL + "en/"
    rows = []
    for i, p in enumerate(ranked, 1):
        v = s[p.id]
        star = "*" if v.get("inherited") else ""
        rows.append(f"| {i} | [{names.get(p.id, p.name)}]({site}products/{p.id}/) | {p.version} | **{num(v['总分'])}**{star} | "
                    f"{num(v['显示'])} | {num(v['编辑'])}{star} | {num(v['往返'])} |")
    counts = {t: sum(p.weight == t for p in rnd.probes) for t in TIERS}
    return f"""# DOCX Compatibility Benchmark (docx-bench): Word compatibility of 13 document editors · 2026-12

**Report site: [{site}]({site})**　|　[All probes]({site}probes/) · [Head-to-head]({site}compare/) · [Method]({site}method/) · [Why we built this]({site}why/) · [Fairness]({site}fairness/) · [Data]({site}data/)

**中文：[README.md](README.md) · [{SITE_URL}]({SITE_URL})**

{SUMMARY_EN}

> **Point in time**: tested 2026-12-05 to 2026-12-06. Every product keeps changing; results reflect the versions below only, not later ones.
>
> **Limited probe coverage**: the 121 probes were designed and run by AI within the scope we set, covering the most common features plus the less common operations most people have run into. They cannot reproduce every edge case in Word and may be incomplete. Scores describe these probes only, not full DOCX compatibility.

## Total scores

Out of 100. Total = display × 0.5 + editing × 0.3 + round trip × 0.2; probes weighted common 3, ordinary 2, rare 1. Click an editor to see every deduction, its reason and screenshots.

| # | Editor | Version tested | Total | Display | Editing | Round trip |
| --- | --- | --- | --- | --- | --- | --- |
{chr(10).join(rows)}

\\* Euro-Office is an ONLYOFFICE fork; its editing sample of 9 probes all matched ONLYOFFICE, so it inherits ONLYOFFICE's editing score. WPS Office (desktop) is the reference line of a mature office suite and is credited full editing by convention. OfficeCLI has no editing UI; its edits were made on the command line. Reference: Microsoft Word for Mac 16.115.2.

## Key findings

{section(rnd, 1, "en")}

## What was tested

- **{len(rnd.probes)} feature probes** in {len(rnd.categories)} categories, each on its own page of a test document saved by Word.
- **Three tiers by how common the feature is**: {counts[3]} common (weight 3), {counts[2]} ordinary (weight 2), {counts[1]} rare (weight 1). See [which probes are in each tier]({site}method/#tiers).
- **Three dimensions**:
  - Display: does it look the same as in Word after opening.
  - Editing: can the probe's edit be done in the UI, and does the exported DOCX really contain the change.
  - Round trip: is the saved file intact when reopened in Word, checked both as opened and after editing.
- A different page count, page breaks moving and glyph substitution from missing fonts are recorded but not penalised.

## Why we built this

QuireKit builds document editors (QuireKit Classic, one of the tested products, is ours), so we need an objective yardstick for how far we and our peers are from Word. We publish the whole yardstick: test files, grading rules, the screenshots and reason behind every cell, and every script. Anyone can re-test, or use it to measure their own product.

New editors are hard to trust: nobody can predict whether a client's Word file will open correctly or still work after it is edited and saved. Rather than claim compatibility, we measured it in public. About Classic:

- **Not a wrapper**: the first line of its DOCX conversion was written in March 2026; it has its own document syntax tree (LitAST) and two-way editor ⇄ DOCX conversion, so the whole pipeline is our own code.
- **Open-source foundation**: the pagination and layout engine, canvas rendering and IME composition are open source under MIT at [quirekit/quirekit](https://github.com/quirekit/quirekit), and Classic is built on that framework.
- **Goals**: AI-native; opening, editing, displaying, converting and downloading all happen in the browser, and files never need to leave it.
- **Regression corpus**: 3,923 real DOCX files; in the 2026-11-19 baseline, 3,841 completed the full import, export and reopen cycle. The shortcomings found here are being fixed, ticked one by one on the [Classic progress checklist]({site}classic-progress/), and re-tested in the next round.

Because the tester also builds a tested product:

- Microsoft Word is the reference; every product opens the same files and follows the same edit protocol.
- Every verdict has screenshots and a reason; all data, test files and scripts are open, so anyone can re-test.
- Display verdicts were blind-reviewed: product names replaced by letters and re-judged by two independent judges. No bias in Classic's favour was found; the original verdicts were stricter on most competitors, and the ranking did not change.
- Classic's deductions are public like every other product's.

More: [why we built this]({site}why/) and [fairness]({site}fairness/). If a verdict looks wrong, open an [issue]({REPO}/issues) with a screenshot or version details.

## Repository

```
documents/probes/    17 probe documents (docx) and catalog.yaml
documents/reference/ reference PDFs exported by Word
results/{rnd.date}/   verdict sheets: verdicts/, edit/, edit-check/, kernel-check/, report and blind-review records (Chinese)
i18n/en/             English translations of the notes, method and report
tools/               rendering, edit operations, Word checks, export assertions, scoring and site generation
site/                the generated report site (GitHub Pages)
```

```bash
python3 tools/report/score.py results/{rnd.date}            # recompute scores
python3 -m tools.edit.check.run results/{rnd.date}          # re-run the export check of edits
python3 -m tools.site.build results/{rnd.date}              # rebuild the site and both READMEs
```

## Citation and licence

Please cite “QuireKit DOCX Compatibility Benchmark 2026-12” with a link to {site}.
Scripts under MIT; test documents, verdict data and report text under CC BY 4.0.
"""
