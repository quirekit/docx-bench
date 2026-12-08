# C09-02 折线图与组合图

> HTML: https://quirekit.github.io/docx-bench/probes/C09-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C09-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md

C09 图表 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改折线系列颜色与数据标记
- **测试文件**: [documents/probes/docx/C09-图表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C09-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 仅保留 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 错误 | 仅保留 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 仅保留 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 部分 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 部分 | 部分 | 部分 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C09/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：折线标记与虚线、组合图橙色折线与次坐标轴百分比均与 Word 一致；标题字体为字体替换

**编辑操作**（界面判定 仅保留）：“编辑图表数据”只能改分类、数值与系列名称，没有修改折线系列颜色与数据标记的入口。

**导出核对**（未体现）：改色的折线 无，改标记的折线 无

*QuireKit Classic 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C09/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：图表被当作图片处理，工具栏、双击和右键都没有修改图表标题或坐标轴的入口，导出图表保留

**导出核对**（未体现）：改色的折线 无，改标记的折线 无

*WPS 网页版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C09/p02.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：折线标记与虚线、组合图次坐标轴与 Word 一致

**编辑操作**（界面判定 部分）：格式 → 格式窗格 → 填充与线条可把“访问量”系列线条改为红色，导出 ln 为 FF0000；同一窗格把数据标记类型从圆形改为菱形后，导出仍为 circle，标记修改未生效

**导出核对**（部分）：改色的折线 ['访问量']，改标记的折线 无

*MROffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C09/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：图表编辑模式下用元素下拉选中“访问量”系列 → 设置所选格式：线条改红色，标记改为方块 0.35 cm

**导出核对**（保留）：改色的折线 ['访问量']，改标记的折线 ['访问量']

*LibreOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：组合图缺少同比增长率折线和右侧次坐标轴，只剩柱形；折线图注册量画成实线（应为虚线），图例标记为方块

**编辑操作**（界面判定 仅保留）：折线图可显示，但没有图表编辑入口，改不了系列颜色与数据标记（注册量系列也未按虚线方块显示）

**导出核对**（未体现）：改色的折线 无，改标记的折线 无

*WordCraft 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：组合图只剩销售额柱形，增长率折线与右侧百分比次坐标轴都没有显示；折线图注册量虚线变成实线，访问量为深青色小菱形标记（应为蓝色圆点），纵轴最大值 800（Word 为 700）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 仅保留）：折线图与组合图同样无图表工具、无数据表编辑入口，右键无图表项；只能整体保留，导出图表部件与原文件一致

**导出核对**（未体现）：改色的折线 无，改标记的折线 无

*GenOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C09/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：选中折线图后单击“访问量”折线，右侧形状设置把线条改为绿色；再单击该系列的数据标记，把标记填充和边框也改为绿色。图表高级设置只有显示/隐藏标记，没有标记形状和大小选项

**导出核对**（部分）：改色的折线 ['访问量']，改标记的折线 无

*ONLYOFFICE 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：组合图左轴刻度为 0~200、间隔 50（Word 为 0~180、间隔 20），其余正确

**编辑操作**（界面判定 部分）：图表面板“Colors”可把注册量系列改为 #00B050；没有数据标记样式与大小设置，只能在图表类型中整体切换“带/不带数据标记”

**导出核对**（部分）：改色的折线 ['注册量']，改标记的折线 无

*docx-editor 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：组合图次坐标轴显示 0.1、0.2 等小数而非百分比且标签被裁掉，折线数据点落在类别边界而非柱子中央，图例折线显示为色块，无图表外框

**编辑操作**（界面判定 可编辑）：set /chart[3]/series[1] color=C00000、marker=diamond、markerColor、markerSize=8 修改折线颜色与数据标记

**导出核对**（保留）：改色的折线 ['访问量']，改标记的折线 ['访问量']

*OfficeCLI 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C09/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：注册量虚线显示为实线，组合图左轴刻度间隔变为 10、标签挤成一团，无图表外框；往返后注册量虚线变实线、组合图坐标轴标题与刻度重叠

**编辑操作**（界面判定 部分）：图表编辑器 Customize → Series 可改颜色和标记，界面上折线变红、标记变三角，但无法选择要改的系列；导出后颜色和标记都恢复原值

**导出核对**（未体现）：改色的折线 无，改标记的折线 无

*Univer 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C09/p02.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：折线图与组合图都不显示，只剩说明文字；导出不含图表，Word 中图表丢失

**编辑操作**（界面判定 不可用）：折线图与组合图都不显示，只剩说明文字，无法修改系列颜色或数据标记

**导出核对**（未体现）：导出里没有图表部件（原 2 个）

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-02-after.webp)

[← C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) · [C09-03 饼图与圆环图 →](https://quirekit.github.io/docx-bench/probes/C09-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
