# C02-10 大纲级别

> HTML: https://quirekit.github.io/docx-bench/probes/C02-10/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-10/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md

C02 段落 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 把一段大纲级别从 2 级改为 1 级，导航窗格随之变化
- **测试文件**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C02-10.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 部分 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导航窗格层级无法从页面核对；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WPS 桌面版 p14](https://quirekit.github.io/docx-bench/img/wps/C02/p14.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：大纲级别段落缩进与加粗（中文描边加粗）正确；导航窗格层级无法从页面核对

**编辑操作**（界面判定 可编辑）：格式设置 → 段落 → 大纲级别把 2 级改为 1 级，左侧大纲随之更新

**导出核对**（保留）：“大纲2级：适用范”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*QuireKit Classic 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C02/p14.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-10-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：缩进与层级正确；大纲段落 Word 中整行加粗，界面中只有数字加粗、中文未加粗；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：右侧段落面板把大纲级别 2 改为 1，导航窗格同步，导出 outlineLvl=0

**导出核对**（保留）：“大纲2级：适用范”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*WPS 网页版 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WPS 网页版 p14](https://quirekit.github.io/docx-bench/img/kdocs/C02/p14.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-10-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：大纲级别段落缩进正确，但段落中文未显示加粗（仅数字加粗）；导航窗格层级无法从页面核对

**编辑操作**（界面判定 可编辑）：段落对话框大纲级别改为“级别 1”，导航窗格随之把该段列为一级，导出 outlineLvl 0

**导出核对**（保留）：“大纲2级：适用范”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*MROffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-10-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：缩进与层级正确；界面中大纲段落只有数字加粗，“大纲”“级：总体说明”等中文未加粗（Word 整行加粗）；导航窗格层级无法从界面截图核对

**编辑操作**（界面判定 可编辑）：Format → Paragraph → Outline & List 把“实施步骤”段从 Level 2 改为 Level 1，导航窗格层级随之变化

**导出核对**（保留）：“大纲2级：实施步”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*LibreOffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p14.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-10-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：导航窗格层级无法从界面截图核对

**编辑操作**（界面判定 部分）：视图 → 大纲 → 级别下拉把“大纲 2 级”段改为 1 级，导航窗格层级随之更新；但段落被套成标题 1 样式、字号颜色都变了，段落对话框也没有大纲级别项

**导出核对**（保留）：“大纲2级：适用范”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*WordCraft 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p14.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导航窗格层级无法从页面核对；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：右键 → 段落… → 大纲级别下拉把“大纲 2 级：适用范围”改为 1 级，视图 → 导航窗格中该条目升为一级，原下级随之归入其下，导出为 outlineLvl 0

**导出核对**（保留）：“大纲2级：适用范”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*GenOffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C02/p14.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-10-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：各级大纲段落的加粗与缩进与 Word 一致；导航窗格层级无法从界面截图核对

*Euro-Office 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C02/p14.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网页界面：各级大纲段落的加粗与缩进与 Word 一致；截图不含导航窗格，层级未核对。；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键 → 段落高级设置 → 缩进和间距 → 大纲级别由“级别 2”改为“级别 1”，左侧导航中该段升为一级

**导出核对**（保留）：“大纲2级：适用范”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*ONLYOFFICE 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p14.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-10-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导航窗格层级无法从页面核对

**编辑操作**（界面判定 仅保留）：段落对话框没有大纲级别项，只能改段落样式；导航窗格可打开，无法把 2 级改为 1 级

**导出核对**（未体现）：原 2 级段落的大纲级别仍为 [1, 1]

*docx-editor 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p14.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：缩进正确，中文加粗正确，但各级段落间多出不等的段间距；导航窗格层级无法从页面核对

**编辑操作**（界面判定 可编辑）：set 段落 outlineLvl=0 把“适用范围”从大纲 2 级改为 1 级（自家预览没有导航窗格，已在导出 XML 核对 w:outlineLvl=0）

**导出核对**（保留）：“大纲2级：适用范”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*OfficeCLI 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C02/p14.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-10-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：大纲级别段落缩进正确，但段落中文未显示加粗（仅数字加粗）；导航窗格层级无法从页面核对

**编辑操作**（界面判定 仅保留）：大纲级别能保留，但段落设置无大纲级别，Heading 下拉只能套用标题样式，界面无导航窗格

**导出核对**（未体现）：原 2 级段落的大纲级别仍为 [1, 1]

*Univer 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C02/p14.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 部分 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：缩进与加粗显示正确，导航层级无法从页面核对；导出丢失大纲级别，Word 中外观不变但不再进入导航窗格

**编辑操作**（界面判定 部分）：导入的大纲级别段落成为标题节点，“开始 → 段落类型”把“大纲 2 级”段改为一级标题后外观不变、左侧“大纲”导航随之升级；但导出写成“标题 1”样式而非大纲级别

**导出核对**（保留）：“大纲2级：适用范”的大纲级别由 2 级变为 1 级（导航窗格实际显示需另看界面）

*JitWord 显示 (p06-p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)
- ![JitWord p07](https://quirekit.github.io/docx-bench/img/jitword/C02/p07.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p08.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p08.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-10-after.webp)

[← C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) · [C03-01 样式继承链 →](https://quirekit.github.io/docx-bench/probes/C03-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
