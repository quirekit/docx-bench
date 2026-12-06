# DOCX 兼容性测评（docx-bench）：13 款文档编辑器的 Word 兼容性对比 · 2026-12

**在线报告：[https://quirekit.github.io/docx-bench/](https://quirekit.github.io/docx-bench/)**　|　[全部探针](https://quirekit.github.io/docx-bench/probes/) · [两两对比](https://quirekit.github.io/docx-bench/compare/) · [方法与计分](https://quirekit.github.io/docx-bench/method/) · [公正性说明](https://quirekit.github.io/docx-bench/fairness/) · [数据下载](https://quirekit.github.io/docx-bench/data/)

同一批 121 个 Word 特性探针，交给 WPS、LibreOffice、ONLYOFFICE、QuireKit Classic 等 13 款文档编辑器，以 Microsoft Word 为参照，逐项判定打开后的显示、界面里的编辑、保存后在 Word 里是否完好，每一项都附截图与原因。

> **测试时间点**：2026-12-05 至 2026-12-06。各产品都在持续更新，结果只代表测试时的版本，不代表之后的表现。版本号见下表。

## 总分

满分 100。总分 = 显示 × 0.5 + 编辑 × 0.3 + 往返 × 0.2；探针按常用 3、一般 2、冷门 1 加权。点产品名可以看到它的每一项扣分、原因和截图。

| # | 产品 | 测试版本 | 总分 | 显示 | 编辑 | 往返 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/) | 12.1.29182 | **95.4** | 91.4 | 100.0 | 98.5 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/) | main 0402ffd43f | **84.9** | 84.3 | 76.0 | 99.7 |
| 3 | [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/) | 2026-12 | **82.2** | 85.0 | 67.1 | 97.7 |
| 4 | [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/) | 26.8.3 | **80.1** | 76.9 | 86.3 | 78.7 |
| 5 | [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/) | 0.1.10 | **79.1** | 70.9 | 78.8 | 100.0 |
| 6 | [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/) | 0.20.1 | **78.4** | 72.9 | 77.4 | 93.8 |
| 7 | [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/) | 0.14.96 | **77.2** | 69.1 | 75.3 | 100.0 |
| 8 | [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/) | 9.3.8 | **75.1*** | 66.7 | 80.1* | 88.6 |
| 9 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/) | Docs 社区版 / Desktop 10.0.0 | **74.6** | 67.8 | 80.1 | 83.1 |
| 10 | [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/) | 2.43.0 | **72.8** | 77.2 | 47.3 | 100.0 |
| 11 | [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/) | 1.0.163 | **68.7** | 47.3 | 83.6 | 100.0 |
| 12 | [Univer](https://quirekit.github.io/docx-bench/products/univer/) | 1.6.3 | **54.0** | 55.7 | 38.4 | 73.1 |
| 13 | [JitWord](https://quirekit.github.io/docx-bench/products/jitword/) | 4.4 | **38.5** | 36.3 | 34.2 | 50.5 |

\* Euro-Office 是 ONLYOFFICE 的分支，编辑抽样 9 项全部与 ONLYOFFICE 一致，编辑分沿用 ONLYOFFICE。WPS 桌面版作为成熟办公软件的对照线，编辑按约定记满分。OfficeCLI 没有编辑界面，编辑用命令行。参考软件为 Microsoft Word for Mac 16.115.2。

## 主要发现

- **WPS 桌面版是唯一接近 Word 的产品**：显示 91.4 分，局部编辑后在 Word 中逐页一致。WPS 网页版显示 85.0，排第二，但编辑入口比桌面版少一截（67.1）。
- **成熟内核里，LibreOffice 编辑最强、ONLYOFFICE 往返偏弱**：LibreOffice 编辑 86.3，常用探针几乎都有入口；ONLYOFFICE 显示 67.8，下划线线型、分散对齐、着重号、拼音、文档网格这类中文常用格式缺得多，往返也常把它们一起丢掉。
- **新一批开源与 AI 编辑器差距很大**：QuireKit Classic、WordCraft、MROffice、GenOffice 显示在 69～84 分，常用格式大体可用，问题集中在图表、浮动对象、公式和中文版式；docx-editor 显示 77.2，但编辑多为“仅保留”；Univer、OfficeCLI、JitWord 显示低于 56 分。
- **往返普遍比显示好**：多数产品保存时不重写没改过的部分，Word 重开基本完好。例外是 JitWord（导出重新生成，大量丢失，公式文档无法打开）、Univer 与 LibreOffice。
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

## English summary

**docx-bench** is an open DOCX compatibility benchmark for document editors, December 2026. 121 Word feature
probes (73 common, 44 ordinary, 4 rare) were opened in 13 editors and judged against Microsoft Word
for **display**, **editing** and **round trip** (save, then reopen in Word), weighted 5 : 3 : 2. Every verdict comes with
screenshots and a written reason. Tested 2026-12-05/06; results reflect those versions only. QuireKit builds document
editors (QuireKit Classic is one of the tested products), so it built this open yardstick to measure itself and its peers;
a blind re-judging found no bias in Classic's favour.

| # | Editor | Version | Total | Display | Editing | Round trip |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/) | 12.1.29182 | 95.4 | 91.4 | 100.0 | 98.5 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/) | main 0402ffd43f | 84.9 | 84.3 | 76.0 | 99.7 |
| 3 | [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/) | 2026-12 | 82.2 | 85.0 | 67.1 | 97.7 |
| 4 | [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/) | 26.8.3 | 80.1 | 76.9 | 86.3 | 78.7 |
| 5 | [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/) | 0.1.10 | 79.1 | 70.9 | 78.8 | 100.0 |
| 6 | [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/) | 0.20.1 | 78.4 | 72.9 | 77.4 | 93.8 |
| 7 | [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/) | 0.14.96 | 77.2 | 69.1 | 75.3 | 100.0 |
| 8 | [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/) | 9.3.8 | 75.1 | 66.7 | 80.1 | 88.6 |
| 9 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/) | Docs 社区版 / Desktop 10.0.0 | 74.6 | 67.8 | 80.1 | 83.1 |
| 10 | [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/) | 2.43.0 | 72.8 | 77.2 | 47.3 | 100.0 |
| 11 | [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/) | 1.0.163 | 68.7 | 47.3 | 83.6 | 100.0 |
| 12 | [Univer](https://quirekit.github.io/docx-bench/products/univer/) | 1.6.3 | 54.0 | 55.7 | 38.4 | 73.1 |
| 13 | [JitWord](https://quirekit.github.io/docx-bench/products/jitword/) | 4.4 | 38.5 | 36.3 | 34.2 | 50.5 |

Full report with per-feature screenshots: https://quirekit.github.io/docx-bench/
