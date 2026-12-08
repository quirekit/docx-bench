# C09-03 饼图与圆环图

> HTML: https://quirekit.github.io/docx-bench/probes/C09-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C09-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md

C09 图表 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改饼图一个扇区的值与数据标签
- **测试文件**: [documents/probes/docx/C09-图表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C09-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 仅保留 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 偏差 | 仅保留 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 仅保留 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 部分 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 可编辑 | 部分 | 部分 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：饼图乙、丙、丁标签移到扇区外并带引导线；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C09/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：扇区颜色与“类别：百分比”标签正确，但标签位置与 Word 不同，饼图中部分标签相互重叠

**编辑操作**（界面判定 部分）：“编辑图表数据”可修改饼图扇区的值，但没有数据标签设置入口。

**导出核对**（部分）：值变化的系列 ['占比']，数据标签变化的系列 无

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C09/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；饼图“产品丁”“产品乙”标签移到扇区外并加引导线（Word 在扇区内）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：图表被当作图片处理，工具栏、双击和右键都没有修改系列颜色或扇区的入口，导出图表保留

**导出核对**（部分）：值变化的系列 无，数据标签变化的系列 ['占比']

*WPS 网页版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C09/p03.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：扇区、起始角与圆环内孔正确，但饼图与圆环图都缺少“类别：百分比”数据标签

**编辑操作**（界面判定 可编辑）：编辑数据把饼图第一扇区 42 改为 60，添加图表元素 → 数据标签 → 数据点外侧末端改了标签位置，导出值为 60、dLblPos outEnd；选位置后标签内容由“类别：百分比”变为数值（showVal=1）

**导出核对**（部分）：值变化的系列 ['占比']，数据标签变化的系列 无

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C09/p03.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：饼图“产品丁：14%”标签放到扇区外上方（Word 在扇区内），其余扇区标签在扇区内换行显示；字体替换

**编辑操作**（界面判定 可编辑）：视图 → 数据表把产品丁由 14 改为 30，扇区随之变化；选中数据标签 → 设置所选格式勾选“以数字显示值”（标签自动换行后数字被拆开显示）

**导出核对**（保留）：值变化的系列 ['占比']，数据标签变化的系列 ['占比', '占比']

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p03.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：饼图与圆环图扇区正确，但“类别：百分比”数据标签全部未显示

**编辑操作**（界面判定 仅保留）：饼图可显示（数据标签未显示），没有图表编辑入口，改不了扇区值与数据标签

**导出核对**（未体现）：值变化的系列 无，数据标签变化的系列 无

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：饼图与圆环图扇区、颜色、起始角度和扇区内标签位置正确；数据标签分隔符为逗号“产品甲，42%”（Word 为冒号“产品甲：42%”）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 仅保留）：饼图与圆环图无法编辑标签、扇区或内孔大小，双击只选中标题文字但不可改；导出图表部件原样保留

**导出核对**（未体现）：值变化的系列 无，数据标签变化的系列 无

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：饼图丙、丁的数据标签放到扇区外侧（Word 在扇区内）；圆环图标签位置正确

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C09/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：饼图丙、丁的数据标签放到扇区外侧（Word 在扇区内）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 部分）：选中饼图，图表设计 → 编辑数据把产品丁由 14 改为 30，各扇区比例正确重算；图表元素 → 数据标签 → 居中 可移动标签，但标签随即多出“3000%”式的值，图表高级设置的数据标签只有系列名称、分类名称、值，没有百分比选项，无法保持原“类别：百分比”标签

**导出核对**（保留）：值变化的系列 ['占比']，数据标签变化的系列 ['占比']

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p03.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：饼图“产品丁：14%”标签放到扇区外上方（Word 在扇区内），其余正确

**编辑操作**（界面判定 部分）：图表面板把产品甲的值改为 80，扇区占比 42% → 58%；数据标签只能整体开关（关闭后带“类别：百分比”标签的图 1 个，再打开后 1 个，标签变成纯数值，原“类别：百分比”格式丢失），没有标签内容、位置与格式设置

**导出核对**（部分）：值变化的系列 ['占比']，数据标签变化的系列 无

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：饼图与圆环图都没有“类别：百分比”数据标签，图例文字逐字竖排换行，无图表外框

**编辑操作**（界面判定 部分）：set series values= 修改扇区值（工作簿同步）；set /chart[5] labelPos=inEnd、labelfont=12:C00000 能改标签位置与字体，但 set dataLabels=category,value 只写到图表组级，被系列自带的“类别：百分比”覆盖，标签内容改不了，系列级 dataLabels 不支持

**导出核对**（保留）：值变化的系列 ['占比']，数据标签变化的系列 ['占比']

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C09/p03.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：数据标签变为“产品甲：(42%)”带括号的彩色文字并全部放到扇区外，无图表外框；往返后标签变为两行“类别/百分比”并移到扇区外、字号变大

**编辑操作**（界面判定 可编辑）：图表编辑器 Customize → Pie 把标签位置改 Inside，Data 把 42 改 50；显示与导出均生效（导出 c:v=50、dLblPos=ctr）

**导出核对**（保留）：值变化的系列 ['占比']，数据标签变化的系列 ['占比']

*Univer 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C09/p03.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p03.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：饼图与圆环图都不显示，只剩说明文字；导出不含图表，Word 中图表丢失

**编辑操作**（界面判定 不可用）：饼图与圆环图都不显示，只剩说明文字，无法修改扇区值或数据标签

**导出核对**（未体现）：导出里没有图表部件（原 2 个）

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-03-after.webp)

[← C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) · [C09-04 散点图 →](https://quirekit.github.io/docx-bench/probes/C09-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
