# C07-09 边框冲突与单元格底纹

> HTML: https://quirekit.github.io/docx-bench/probes/C07-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md

C07 表格 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改单元格边框与底纹
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-09.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 受损 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 部分 | 部分 |
| [docx-editor](#docx-editor) | 偏差 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 部分 | 部分 | 部分 |
| [JitWord](#jitword) | 偏差 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：A2/A3 边框冲突显示为蓝色细线（Word 为红色双线），绿色 3 磅边框显示偏细；底纹显示正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C07/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：A2/A3 边框冲突显示为蓝色（Word 为红色双线胜出）；横条纹底纹显示为纯色

**编辑操作**（界面判定 可编辑）：选中单元格后经“选择边框位置”改边框颜色并应用全部边框，“单元格底色”改为黄色，结果正确。

**导出核对**（保留）：边框变化的单元格 4 个，底纹变化 1 个；表格级边框无变化

*QuireKit Classic 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C07/p12.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-09-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；边框冲突处显示蓝色单线，Word 为红色双线胜出；底纹正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：选中单元格后浮动工具栏“边框”可选线宽 3 磅并加四边框，“填充色”改成绿色底纹，导出 tcBorders 与 shd 正确

**导出核对**（保留）：边框变化的单元格 5 个，底纹变化 2 个；表格级边框无变化

*WPS 网页版 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS 网页版 p12](https://quirekit.github.io/docx-bench/img/kdocs/C07/p12.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-09-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：边框冲突正确，横条纹底纹显示为纯色

**编辑操作**（界面判定 可编辑）：表格 → 选择 → 单元格后，表格 → 属性 → 边框设红色 1.5 磅外框、背景设浅黄；不先选单元格时边框作用于整表

**导出核对**（保留）：边框变化的单元格 12 个，底纹变化 1 个；表格级边框有变化

*LibreOffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p12.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-09-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：红色双线胜出、横条纹与图案底纹正确，但“四边无边框”单元格与相邻格共用的上边线和左边线被一并去掉（Word 保留相邻格的线）

**编辑操作**（界面判定 可编辑）：表设计 → 表格边框 → 外侧框线给“四边无边框”单元格加上四边框，单元格底纹选标准色黄色，导出 tcBorders 与 shd FFFF00

**导出核对**（保留）：边框变化的单元格 4 个，底纹变化 1 个；表格级边框无变化

*MROffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C07/p12.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-09-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：A2/A3 边框冲突显示为蓝色线（Word 为红色双线），25% 图案底纹缺失为白底，横条纹底纹显示为纯色

**编辑操作**（界面判定 受损）：表设计 → 底纹可给单元格改色；表设计 → 边框即使先“选择单元格”也作用于整张表，原有红色双线、绿色 3 磅、蓝色虚线等单元格边框全部被统一成细黑线（已撤销边框改动）

**导出核对**（部分）：边框变化的单元格 0 个，底纹变化 1 个；表格级边框无变化；已体现 单元格底纹，缺 单元格边框

*WordCraft 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p12.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：A2/A3 冲突取红色边框正确，但显示为细单线（Word 为粗红双线）；1.5 磅外框偏细；横条纹底纹显示为纯色；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：表格设计 → 底纹、线宽、颜色、边框可给单元格加浅绿底纹和 3 磅红色外框（要先 表格布局 → 选择 → 选择单元格，否则外框加到整张表）；撤销一次整表外框后，原 1.5 磅表格外框变细

**导出核对**（保留）：边框变化的单元格 10 个，底纹变化 3 个；表格级边框无变化

*GenOffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：A2/A3 边框冲突显示为蓝色线（Word 为红色双线）；横条纹底纹显示为纯色

*Euro-Office 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C07/p11.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：A2/A3 边框冲突显示为蓝色（Word 为红色双线）；横条纹底纹显示为纯色；往返：红色双线下边框丢失，绿线和底纹保留

**编辑操作**（界面判定 可编辑）：右侧表格设置：给“四边无边框”单元格加 1.5 磅红色外框，底纹设为黄色

**导出核对**（保留）：边框变化的单元格 5 个，底纹变化 1 个；表格级边框无变化

*ONLYOFFICE 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p12.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p12.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p12.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-09-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边框冲突红色双线胜出正确，但横条纹底纹显示为纯色

**编辑操作**（界面判定 可编辑）：在“更多”的表格项中给“四边无边框”单元格设 All borders、Double 线型、红色边框，并用 Cell Fill Color 改为黄色底纹（边框成功、线型成功、颜色成功、底纹成功）

**导出核对**（保留）：边框变化的单元格 1 个，底纹变化 1 个；表格级边框无变化

*docx-editor 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p12.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：A2/A3 冲突处红色双线显示为细单线，25% 图案底纹未显示，横条纹显示为纯色

**编辑操作**（界面判定 可编辑）：set 单元格 border.all=double;12;C00000 与 fill=C6E0B4，改单元格边框与底纹

**导出核对**（保留）：边框变化的单元格 1 个，底纹变化 1 个；表格级边框无变化

*OfficeCLI 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C07/p14.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-09-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：A2/A3 冲突处红色双线显示为细单线，25% 图案底纹未显示，横条纹显示为纯色；导出后冲突处变为蓝线、图案底纹与条纹丢失

**编辑操作**（界面判定 部分）：表格选项卡底纹把“纯色底纹”格改成蓝色生效，但边框颜色、Dashed 1.5pt 与外框设置未作用到表格，导出边框未变

**导出核对**（保留）：边框变化的单元格 4 个，底纹变化 1 个；表格级边框无变化

*Univer 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C07/p12.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p12.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p12.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：A2/A3 冲突处显示为蓝色单线而非红色双线，横条纹底纹显示为纯色；导出冲突处红色双线保留，但 25% 图案底纹与横条纹丢失为纯色

**编辑操作**（界面判定 部分）：单元格边框可选线宽与线型、边框位置，单元格背景色可改（导出 shd 8CE99A）；无边框颜色选项，选“所有边框”后线宽回到默认 1px，导出边框为 0.75 磅

**导出核对**（保留）：边框变化的单元格 12 个，底纹变化 3 个；表格级边框无变化

*JitWord 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p06.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p06.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-09-after.webp)

[← C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md) · [C07-10 表格对齐与缩进 →](https://quirekit.github.io/docx-bench/probes/C07-10/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
