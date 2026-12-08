# C09-01 柱形图与条形图

> HTML: https://quirekit.github.io/docx-bench/probes/C09-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C09-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md

C09 图表 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改图表数据，图形随之更新；修改图表标题
- **测试文件**: [documents/probes/docx/C09-图表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C09-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 偏差 | 仅保留 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 仅保留 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C09/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第三系列显示为绿色（应为灰色），坐标轴刻度间隔与 Word 不同（30/100 对 20/50），图表无外框；往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 部分）：选中图表后“编辑图表数据”可修改数值且图形随之更新，但原生柱形图的编辑框没有图表标题入口。

**导出核对**（部分）：数据变化的图表 [1]，标题变化的图表 无（只看缓存值，嵌入工作簿未核对）

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：图表被当作图片处理，工具栏只有“更多图片功能”，双击无反应，右键无编辑数据入口，导出图表保留

**导出核对**（未体现）：数据变化的图表 无，标题变化的图表 无（只看缓存值，嵌入工作簿未核对）

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C09/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：簇状柱形图与堆积条形图的系列颜色、顺序与坐标轴与 Word 一致；原样导出与原文件逐字节相同；编辑导出“【已编辑】”只出现在首段标题末尾，其余部件未变

**编辑操作**（界面判定 可编辑）：选中图表后图表设计 → 编辑数据，在表格里把华东第一季度 120 改为 200、在同一对话框把标题改为“各地区季度销售额（已改）”，柱形与纵轴随之更新，导出 chart1 的值与标题均已更新

**导出核对**（保留）：数据变化的图表 [1]，标题变化的图表 [1]（只看缓存值，嵌入工作簿未核对）

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C09/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：双击图表进入编辑，视图 → 数据表把华东第一季度改为 60，柱形随之更新；双击标题追加“（已改）”

**导出核对**（保留）：数据变化的图表 [1]，标题变化的图表 [1]（只看缓存值，嵌入工作簿未核对）

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：两图数据、颜色正确，但坐标轴刻度不同：柱形图纵轴最大 175、步长 25（Word 为 180、步长 20），条形图横轴到 500、步长 100（Word 为 450、步长 50）

**编辑操作**（界面判定 仅保留）：图表显示正确；选中、双击、右键都没有编辑数据或标题的入口（右键只有通用文字项和环绕文字）

**导出核对**（未体现）：数据变化的图表 无，标题变化的图表 无（只看缓存值，嵌入工作簿未核对）

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：柱形图与条形图类型、颜色、堆积方向正确；坐标轴刻度与 Word 不同（柱形图最大值 200、间隔 50，Word 为 180/20；条形图最大值 400、间隔 100，Word 为 450/50），条形更粗；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 仅保留）：图表是只读对象：单击、双击都不出现图表工具或数据编辑，右键菜单只有通用文字项，无法改数据、类型或格式；导出 chart1–7 原样保留

**导出核对**（未体现）：数据变化的图表 无，标题变化的图表 无（只看缓存值，嵌入工作簿未核对）

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C09/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：选中柱形图，图表设计 → 编辑数据，在图表编辑器中把华东第一季度由 120 改为 60，柱子随之变矮；再单击图表标题进入文字编辑，在末尾加“（修订）”

**导出核对**（保留）：数据变化的图表 [1]，标题变化的图表 [1]（只看缓存值，嵌入工作簿未核对）

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：簇状柱形图纵轴刻度为 0~200、间隔 50（Word 为 0~180、间隔 20），其余正确；往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：选中柱形图经“更多 → Edit chart…”打开图表面板，把华东第一季度改为 190、标题改为“各地区季度销售额（已改）”，柱形与标题随之更新

**导出核对**（保留）：数据变化的图表 [1]，标题变化的图表 [1]（只看缓存值，嵌入工作簿未核对）

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两张图都没有图表外框，坐标轴文字明显偏小，条形图纵轴类别名被截断（“1季度”）且图例顺序反为华北、华南、华东；往返原样保存，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：set /chart[1]/series[1] values= 修改数据，缓存与内嵌工作簿一起更新、柱形随之变化；set /chart[1] title= 改标题，但会把标题改成加粗，需同时 title.bold=false 才保持原样

**导出核对**（保留）：数据变化的图表 [1]，标题变化的图表 [1]（只看缓存值，嵌入工作簿未核对）

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C09/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：柱形图与条形图数据、颜色、坐标轴均正确，但两张图都没有图表外框，图例字号偏大；往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：双击图表打开图表编辑器，Customize 改标题、Data 把 120 改 200，显示与导出（图表标题与 c:v=200）均生效

**导出核对**（保留）：数据变化的图表 [1]，标题变化的图表 [1]（只看缓存值，嵌入工作簿未核对）

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C09/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：Word 视图为一整张连续纸不分页（不降级）；柱形图与条形图都不显示，只剩说明文字；导出 DOCX 不含任何图表部件，Word 打开后图表丢失；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致

**编辑操作**（界面判定 不可用）：柱形图与条形图都不显示，只剩说明文字，无法修改图表数据或标题

**导出核对**（未体现）：导出里没有图表部件（原 2 个），图表可能被转成图片或丢失

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-01-after.webp)

[← C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) · [C09-02 折线图与组合图 →](https://quirekit.github.io/docx-bench/probes/C09-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
