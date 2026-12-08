# DOCX 兼容性测评（docx-bench）：13 款文档编辑器的 Word 兼容性对比 · 2026-12

**在线报告：[https://quirekit.github.io/docx-bench/](https://quirekit.github.io/docx-bench/)**　|　[全部探针](https://quirekit.github.io/docx-bench/probes/) · [两两对比](https://quirekit.github.io/docx-bench/compare/) · [方法与计分](https://quirekit.github.io/docx-bench/method/) · [为什么做](https://quirekit.github.io/docx-bench/why/) · [公正性说明](https://quirekit.github.io/docx-bench/fairness/) · [数据下载](https://quirekit.github.io/docx-bench/data/)

**English: [below](#english) · [README.en.md](README.en.md) · [https://quirekit.github.io/docx-bench/en/](https://quirekit.github.io/docx-bench/en/)**

同一批 121 个 Word 特性探针，交给 WPS、LibreOffice、ONLYOFFICE、QuireKit Classic 等 13 款文档编辑器，以 Microsoft Word 为参照，逐项判定打开后的显示、界面里的编辑、保存后在 Word 里是否完好，每一项都附截图与原因。

> **测试时间点**：2026-12-05 至 2026-12-06。各产品都在持续更新，结果只代表测试时的版本，不代表之后的表现。版本号见下表。
>
> **探针范围有限**：121 个探针由 AI 按我们给定的范围设计和执行，选的是市面上最常用的功能，以及多数人碰到过的冷门操作；无法还原 Word 的全部边缘情况，探针也可能不完整。得分只代表产品在这些探针上的表现，不等于完整的 DOCX 兼容性。

## 总分

满分 100。总分 = 显示 × 0.5 + 编辑 × 0.3 + 往返 × 0.2；探针按常用 3、一般 2、冷门 1 加权。点产品名可以看到它的每一项扣分、原因和截图。

| # | 产品 | 测试版本 | 总分 | 显示 | 编辑 | 往返 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/) | 12.1.29182 | **96.8** | 94.1 | 100.0 | 98.5 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/) | main 0402ffd43f | **84.6** | 83.8 | 76.0 | 99.7 |
| 3 | [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/) | 2026-12 | **82.5** | 85.6 | 67.1 | 97.7 |
| 4 | [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/) | 0.1.10 | **78.8** | 70.4 | 78.8 | 100.0 |
| 5 | [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/) | 26.8.3 | **78.6** | 73.9 | 86.3 | 78.7 |
| 6 | [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/) | 0.20.1 | **77.6** | 71.3 | 77.4 | 93.8 |
| 7 | [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/) | 0.14.96 | **76.9** | 68.7 | 75.3 | 100.0 |
| 8 | [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/) | 9.3.8 | **75.0*** | 66.4 | 80.1* | 88.6 |
| 9 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/) | Docs 社区版 / Desktop 10.0.0 | **74.7** | 68.0 | 80.1 | 83.1 |
| 10 | [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/) | 2.43.0 | **72.6** | 76.9 | 47.3 | 100.0 |
| 11 | [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/) | 1.0.163 | **68.6** | 47.0 | 83.6 | 100.0 |
| 12 | [Univer](https://quirekit.github.io/docx-bench/products/univer/) | 1.6.3 | **53.0** | 53.7 | 38.4 | 73.1 |
| 13 | [JitWord](https://quirekit.github.io/docx-bench/products/jitword/) | 4.4 | **38.9** | 37.1 | 34.2 | 50.5 |

\* Euro-Office 是 ONLYOFFICE 的分支，编辑抽样 9 项全部与 ONLYOFFICE 一致，编辑分沿用 ONLYOFFICE。WPS 桌面版作为成熟办公软件的对照线，编辑按约定记满分。OfficeCLI 没有编辑界面，编辑用命令行。参考软件为 Microsoft Word for Mac 16.115.2。

## 主要发现

- **WPS 桌面版是唯一接近 Word 的产品**：显示 94.1 分，局部编辑后在 Word 中逐页一致。WPS 网页版显示 85.6，排第二，但编辑入口比桌面版少一截（67.1）。
- **成熟内核里，LibreOffice 编辑最强、ONLYOFFICE 往返偏弱**：LibreOffice 编辑 86.3，常用探针几乎都有入口；ONLYOFFICE 显示 68.0，下划线线型、分散对齐、着重号、拼音、文档网格这类中文常用格式缺得多，往返也常把它们一起丢掉。
- **新一批开源与 AI 编辑器差距很大**：QuireKit Classic、WordCraft、MROffice、GenOffice 显示在 68～84 分，常用格式大体可用，问题集中在图表、浮动对象、公式和中文版式；docx-editor 显示 76.9，但编辑多为“仅保留”；Univer、OfficeCLI、JitWord 显示低于 56 分。
- **往返普遍比显示好**：多数产品保存时不重写没改过的部分，Word 重开基本完好。例外是 JitWord、Univer 与 LibreOffice（往返 50.5、73.1、78.7）。
- **复用内核的产品与原内核基本一致**：Euro-Office 9 项编辑抽样与 ONLYOFFICE 全部一致；ElyDoc 显示与往返抽样多数与 LibreOffice 一致，编辑因自制界面入口更少。

## 测了什么

- **121 个特性探针**，分 17 类：字符格式、段落、样式、编号与列表、页面与分节、页眉页脚与页码、表格、图片与绘图、图表、域与引用、脚注与尾注、审阅、公式、中文特殊排版、控件与对象、国际化、文档级设置。每个探针在测试文档里独占一页，由 Word 保存。
- **按常用程度分三档**：常用 73 个（权重 3）、一般 44 个（权重 2）、冷门 4 个（权重 1）。每一档包含哪些探针见[方法与计分](https://quirekit.github.io/docx-bench/method/#tiers)。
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
- **回归语料**：3,923 份真实 DOCX，2026-11-19 基线中 3,841 份完成导入、导出与重新打开全流程。本测评发现的短板正在逐项补齐，进度见 [Classic 短板补齐进度](https://quirekit.github.io/docx-bench/classic-progress/)，修好一项打一个钩，下一轮复测。

详见[为什么做这套测评](https://quirekit.github.io/docx-bench/why/)。

测评方开发参评产品，判定难免受质疑，所以下面这些做法让结果经得起核对：

- 以 Microsoft Word 为参照，所有产品用同一批文件、同一份编辑操作规程。
- 每一格判定都附截图和原因；逐项数据、测试文件和脚本全部开源，可以复测。
- 显示判定做过盲评复核：产品名换成字母，由两名独立判卷人重判。结果没有发现偏袒 Classic，原判对多数竞品偏严，按盲评重算后排名不变。详见[盲评试判记录](results/2026-12-05/blind-pilot.zh-CN.md)。
- Classic 的扣分项和其他产品一样逐条公开，另有[待改进清单](results/2026-12-05/classic-backlog.zh-CN.md)。

完整说明见[公正性说明](https://quirekit.github.io/docx-bench/fairness/)。认为某项判定有误，请在 [Issues](https://github.com/quirekit/docx-bench/issues) 里附截图或版本信息反馈，核实后更正并重新发布。

## 仓库内容

```
documents/probes/   17 份探针文档（docx）与清单 catalog.yaml
documents/reference/ Word 导出的参考 PDF
results/2026-12-05/  逐项判定：verdicts/（显示与往返）、edit/（编辑）、edit-check/（导出核对）、kernel-check/（内核抽样），报告与盲评记录
tools/              出图、编辑操作、Word 复核、导出核对断言、计分与网站生成脚本
site/               生成好的报告网站（GitHub Pages）
METHODOLOGY.zh-CN.md 测评方法；JUDGING.zh-CN.md 判定细则；products/ 产品清单与测试入口
```

截图原件体积较大（约 14 GB），不放在仓库里；网站上的截图是压缩后的副本。出图、编辑与 Word 复核的命令见 [tools/README.zh-CN.md](tools/README.zh-CN.md)。

```bash
python3 tools/report/score.py results/2026-12-05            # 重算分数
python3 -m tools.edit.check.run results/2026-12-05          # 重跑编辑导出核对
python3 -m tools.site.build results/2026-12-05              # 重新生成网站与本 README
```

## 引用与许可

引用请注明“QuireKit DOCX 兼容性测评 2026-12”并附链接 https://quirekit.github.io/docx-bench/。
脚本采用 MIT；测试文档、判定数据与报告文字采用 CC BY 4.0。

## English

**Report site: [https://quirekit.github.io/docx-bench/en/](https://quirekit.github.io/docx-bench/en/)**　|　[All probes](https://quirekit.github.io/docx-bench/en/probes/) · [Head-to-head](https://quirekit.github.io/docx-bench/en/compare/) · [Method](https://quirekit.github.io/docx-bench/en/method/) · [Why we built this](https://quirekit.github.io/docx-bench/en/why/) · [Fairness](https://quirekit.github.io/docx-bench/en/fairness/) · [Data](https://quirekit.github.io/docx-bench/en/data/)

The same 121 Word feature probes, opened in 13 document editors including WPS, LibreOffice, ONLYOFFICE and QuireKit Classic, and judged against Microsoft Word for display after opening, editing in the UI, and whether the saved file is intact in Word. Every verdict comes with screenshots and a reason.

> **Point in time**: tested 2026-12-05 to 2026-12-06. Every product keeps changing; results reflect the versions below only, not later ones.
>
> **Limited probe coverage**: the 121 probes were designed and run by AI within the scope we set, covering the most common features plus the less common operations most people have run into. They cannot reproduce every edge case in Word and may be incomplete. Scores describe these probes only, not full DOCX compatibility.

### Total scores

Out of 100. Total = display × 0.5 + editing × 0.3 + round trip × 0.2; probes weighted common 3, ordinary 2, rare 1. Click an editor to see every deduction, its reason and screenshots.

| # | Editor | Version tested | Total | Display | Editing | Round trip |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/) | 12.1.29182 | **96.8** | 94.1 | 100.0 | 98.5 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/) | main 0402ffd43f | **84.6** | 83.8 | 76.0 | 99.7 |
| 3 | [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/) | 2026-12 | **82.5** | 85.6 | 67.1 | 97.7 |
| 4 | [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/) | 0.1.10 | **78.8** | 70.4 | 78.8 | 100.0 |
| 5 | [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/) | 26.8.3 | **78.6** | 73.9 | 86.3 | 78.7 |
| 6 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/) | 0.20.1 | **77.6** | 71.3 | 77.4 | 93.8 |
| 7 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/) | 0.14.96 | **76.9** | 68.7 | 75.3 | 100.0 |
| 8 | [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/) | 9.3.8 | **75.0*** | 66.4 | 80.1* | 88.6 |
| 9 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/) | Docs 社区版 / Desktop 10.0.0 | **74.7** | 68.0 | 80.1 | 83.1 |
| 10 | [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/) | 2.43.0 | **72.6** | 76.9 | 47.3 | 100.0 |
| 11 | [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/) | 1.0.163 | **68.6** | 47.0 | 83.6 | 100.0 |
| 12 | [Univer](https://quirekit.github.io/docx-bench/en/products/univer/) | 1.6.3 | **53.0** | 53.7 | 38.4 | 73.1 |
| 13 | [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/) | 4.4 | **38.9** | 37.1 | 34.2 | 50.5 |

\* Euro-Office is an ONLYOFFICE fork; its editing sample of 9 probes all matched ONLYOFFICE, so it inherits ONLYOFFICE's editing score. WPS Office (desktop) is the reference line of a mature office suite and is credited full editing by convention. OfficeCLI has no editing UI; its edits were made on the command line. Reference: Microsoft Word for Mac 16.115.2.

### Key findings

- **WPS Office (desktop) is the only product close to Word**: display 94.1, and after local edits it matches Word page by page. WPS Office (web) is second on display at 85.6, but offers noticeably fewer editing entry points than the desktop version (67.1).
- **Among mature engines, LibreOffice edits best and ONLYOFFICE is weaker on round trip**: LibreOffice scores 86.3 on editing, with an entry point for almost every common probe. ONLYOFFICE scores 68.0 on display; it lacks many formats common in Chinese documents, such as underline styles, distributed alignment, emphasis marks, phonetic guides and the document grid, and round trips often drop them as well.
- **The new wave of open-source and AI editors varies widely**: QuireKit Classic, WordCraft, MROffice and GenOffice score 68–84 on display; common formatting mostly works, and the problems concentrate in charts, floating objects, equations and Asian typography. docx-editor scores 76.9 on display, but most of its editing is "Preserved only". Univer, OfficeCLI and JitWord score below 56 on display.
- **Round trip is generally better than display**: most products do not rewrite unchanged parts when saving, so Word reopens the files essentially intact. The exceptions are JitWord, Univer and LibreOffice (round trip 50.5, 73.1 and 78.7).
- **Products that reuse an engine mostly match it**: all 9 sampled edits in Euro-Office matched ONLYOFFICE. Most display and round-trip samples of ElyDoc matched LibreOffice; its editing has fewer entry points because of its own interface.

### What was tested

- **121 feature probes** in 17 categories, each on its own page of a test document saved by Word.
- **Three tiers by how common the feature is**: 73 common (weight 3), 44 ordinary (weight 2), 4 rare (weight 1). See [which probes are in each tier](https://quirekit.github.io/docx-bench/en/method/#tiers).
- **Three dimensions**:
  - Display: does it look the same as in Word after opening.
  - Editing: can the probe's edit be done in the UI, and does the exported DOCX really contain the change.
  - Round trip: is the saved file intact when reopened in Word, checked both as opened and after editing.
- A different page count, page breaks moving and glyph substitution from missing fonts are recorded but not penalised.

### Why we built this

QuireKit builds document editors (QuireKit Classic, one of the tested products, is ours), so we need an objective yardstick for how far we and our peers are from Word. We publish the whole yardstick: test files, grading rules, the screenshots and reason behind every cell, and every script. Anyone can re-test, or use it to measure their own product.

New editors are hard to trust: nobody can predict whether a client's Word file will open correctly or still work after it is edited and saved. Rather than claim compatibility, we measured it in public. About Classic:

- **Not a wrapper**: the first line of its DOCX conversion was written in March 2026; it has its own document syntax tree (LitAST) and two-way editor ⇄ DOCX conversion, so the whole pipeline is our own code.
- **Open-source foundation**: the pagination and layout engine, canvas rendering and IME composition are open source under MIT at [quirekit/quirekit](https://github.com/quirekit/quirekit), and Classic is built on that framework.
- **Goals**: AI-native; opening, editing, displaying, converting and downloading all happen in the browser, and files never need to leave it.
- **Regression corpus**: 3,923 real DOCX files; in the 2026-11-19 baseline, 3,841 completed the full import, export and reopen cycle. The shortcomings found here are being fixed, ticked one by one on the [Classic progress checklist](https://quirekit.github.io/docx-bench/en/classic-progress/), and re-tested in the next round.

Because the tester also builds a tested product:

- Microsoft Word is the reference; every product opens the same files and follows the same edit protocol.
- Every verdict has screenshots and a reason; all data, test files and scripts are open, so anyone can re-test.
- Display verdicts were blind-reviewed: product names replaced by letters and re-judged by two independent judges. No bias in Classic's favour was found; the original verdicts were stricter on most competitors, and the ranking did not change.
- Classic's deductions are public like every other product's.

More: [why we built this](https://quirekit.github.io/docx-bench/en/why/) and [fairness](https://quirekit.github.io/docx-bench/en/fairness/). If a verdict looks wrong, open an [issue](https://github.com/quirekit/docx-bench/issues) with a screenshot or version details.

### Repository

```
documents/probes/    17 probe documents (docx) and catalog.yaml
documents/reference/ reference PDFs exported by Word
results/2026-12-05/   verdict sheets: verdicts/, edit/, edit-check/, kernel-check/, report and blind-review records (Chinese)
i18n/en/             English translations of the notes, method and report
tools/               rendering, edit operations, Word checks, export assertions, scoring and site generation
site/                the generated report site (GitHub Pages)
```

```bash
python3 tools/report/score.py results/2026-12-05            # recompute scores
python3 -m tools.edit.check.run results/2026-12-05          # re-run the export check of edits
python3 -m tools.site.build results/2026-12-05              # rebuild the site and both READMEs
```

### Citation and licence

Please cite “QuireKit DOCX Compatibility Benchmark 2026-12” with a link to https://quirekit.github.io/docx-bench/en/.
Scripts under MIT; test documents, verdict data and report text under CC BY 4.0.
