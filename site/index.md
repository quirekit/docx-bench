# 13 款编辑器打开同一批 Word 文档， 显示、编辑、保存后谁还完好？

> HTML: https://quirekit.github.io/docx-bench/ · zh-CN: https://quirekit.github.io/docx-bench/index.md · en: https://quirekit.github.io/docx-bench/en/index.md

第一轮 · 测试时间 2026-12-05 至 2026-12-06

同一批 121 个 Word 特性探针，交给 WPS、LibreOffice、ONLYOFFICE、QuireKit Classic 等 13 款文档编辑器，以 Microsoft Word 为参照，逐项判定打开后的显示、界面里的编辑、保存后在 Word 里是否完好，每一项都附截图与原因。

结果只代表测试当时各产品的版本。各产品之后的更新不在本次结果内，以后各轮测评会重新测。探针范围有限：121 个探针由 AI 按我们给定的范围设计和执行，选的是市面上最常用的功能，以及多数人碰到过的冷门操作；无法还原 Word 的全部边缘情况，探针也可能不完整。得分只代表产品在这些探针上的表现，不等于完整的 DOCX 兼容性。

- **121** 个特性探针
- **13** 款产品
- **73 / 44 / 4** 常用 / 一般 / 冷门
- **5 : 3 : 2** 显示 : 编辑 : 往返

## 总分

每个维度满分 100。探针按常用 3、一般 2、冷门 1 加权；正确、可编辑、保留记满分，偏差、部分记一半。编辑只比较每个产品都测过的 73 个常用探针。 点产品名看它的每一项扣分和原因。计分口径见[方法与计分](https://quirekit.github.io/docx-bench/method/index.md)。

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) | **95.4** | 91.4 | 100.0 | 98.5 | 91.0 | 92.9 | 83.3 | 12.1.29182 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) | **84.9** | 84.3 | 76.0 | 99.7 | 88.7 | 73.8 | 66.7 | main 0402ffd43f |
| 3 | [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) | **82.2** | 85.0 | 67.1 | 97.7 | 87.5 | 78.6 | 83.3 | 2026-12 |
| 4 | [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) | **80.1** | 76.9 | 86.3 | 78.7 | 76.4 | 77.4 | 100.0 | 26.8.3 |
| 5 | [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) | **79.0** | 70.8 | 78.8 | 100.0 | 74.6 | 60.7 | 83.3 | 0.1.10 |
| 6 | [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) | **78.4** | 72.9 | 77.4 | 93.8 | 75.0 | 67.9 | 66.7 | 0.20.1 |
| 7 | [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) | **77.2** | 69.1 | 75.3 | 100.0 | 71.5 | 63.1 | 66.7 | 0.14.96 |
| 8 | [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) | **75.1*** | 66.7 | 80.1* | 88.6 | 68.8 | 61.9 | 50.0 | 9.3.8 |
| 9 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) | **74.6** | 67.8 | 80.1 | 83.1 | 69.4 | 64.3 | 50.0 | Docs 社区版 / Desktop 10.0.0 |
| 10 | [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) | **72.8** | 77.2 | 47.3 | 100.0 | 81.6 | 67.5 | 33.3 | 2.43.0 |
| 11 | [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) | **68.7** | 47.3 | 83.6 | 100.0 | 47.9 | 46.4 | 33.3 | 1.0.163 |
| 12 | [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) | **54.0** | 55.7 | 38.4 | 73.1 | 58.1 | 51.4 | 16.7 | 1.6.3 |
| 13 | [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) | **38.5** | 36.3 | 34.2 | 50.5 | 39.1 | 28.0 | 66.7 | 4.4 |

* Euro-Office 是 ONLYOFFICE 的分支，编辑只抽样 9 项，全部与 ONLYOFFICE 一致，编辑分沿用 ONLYOFFICE。WPS 桌面版作为成熟办公软件的对照线，编辑按约定记满分，不逐项操作。 OfficeCLI 没有编辑界面，编辑用的是命令行。

## 主要发现

- **WPS 桌面版是唯一接近 Word 的产品**：显示 91.4 分，局部编辑后在 Word 中逐页一致。WPS 网页版显示 85.0，排第二，但编辑入口比桌面版少一截（67.1）。
- **成熟内核里，LibreOffice 编辑最强、ONLYOFFICE 往返偏弱**：LibreOffice 编辑 86.3，常用探针几乎都有入口；ONLYOFFICE 显示 67.8，下划线线型、分散对齐、着重号、拼音、文档网格这类中文常用格式缺得多，往返也常把它们一起丢掉。
- **新一批开源与 AI 编辑器差距很大**：QuireKit Classic、WordCraft、MROffice、GenOffice 显示在 69～84 分，常用格式大体可用，问题集中在图表、浮动对象、公式和中文版式；docx-editor 显示 77.2，但编辑多为“仅保留”；Univer、OfficeCLI、JitWord 显示低于 56 分。
- **往返普遍比显示好**：多数产品保存时不重写没改过的部分，Word 重开基本完好。例外是 JitWord、Univer 与 LibreOffice（往返 50.5、73.1、78.7）。
- **复用内核的产品与原内核基本一致**：Euro-Office 9 项编辑抽样与 ONLYOFFICE 全部一致；ElyDoc 显示与往返抽样多数与 LibreOffice 一致，编辑因自制界面入口更少。

## 怎么读这份测评

- [**全部探针**](https://quirekit.github.io/docx-bench/probes/index.md): 121 个探针 × 13 款产品的判定矩阵，点任意格子看截图与原因。
- [**两两对比**](https://quirekit.github.io/docx-bench/compare/index.md): 任选两款产品，逐项看谁对谁错、差在哪里。
- [**方法与计分**](https://quirekit.github.io/docx-bench/method/index.md): 常用、一般、冷门分别包含哪些探针，判定标准与计分公式。
- [**为什么做这套测评**](https://quirekit.github.io/docx-bench/why/index.md): QuireKit 开发参评产品 Classic，为什么把它放在公开的尺子下衡量。
- [**公正性说明**](https://quirekit.github.io/docx-bench/fairness/index.md): 怎样保证结果客观，以及盲评复核结果。
- [**完整报告**](https://quirekit.github.io/docx-bench/report/index.md): 结论、典型差异对比图、各产品要点与内核溯源。
- [**数据下载**](https://quirekit.github.io/docx-bench/data/index.md): 逐项判定 CSV / JSON、测试文件与全部脚本，可自行复算。

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
