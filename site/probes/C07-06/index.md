# C07-06 单元格边距、垂直对齐与文字方向

> HTML: https://quirekit.github.io/docx-bench/probes/C07-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md

C07 表格 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改单元格边距、垂直对齐与文字方向
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C07/p09.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边距、垂直对齐与三种文字方向与 Word 一致

**编辑操作**（界面判定 可编辑）：“表格设置 → 单元格”改左边距为 1 cm，“单元格垂直对齐”菜单改为底端对齐与竖排，结果正确。

**导出核对**（保留）：变化的单元格数：边距 1，垂直对齐 1，文字方向 1

*QuireKit Classic 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C07/p09.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-06-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：单元格浮动工具栏垂直对齐改为底端对齐（导出 vAlign=bottom），但手柄菜单、右键与文字排版均无单元格边距和文字方向入口

**导出核对**（部分）：变化的单元格数：边距 0，垂直对齐 1，文字方向 0；已体现 垂直对齐，缺 边距、文字方向

*WPS 网页版 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WPS 网页版 p09](https://quirekit.github.io/docx-bench/img/kdocs/C07/p09.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边距、垂直对齐与旋转 90°/270° 生效，但“竖排文字”单元格按横排显示，“旋转 90 度”折成两列

**编辑操作**（界面判定 可编辑）：表格布局选项卡对齐按钮改为底端对齐、文字方向下拉选“旋转 90°”，表格属性 → 单元格 → 选项…把单独设置的左边距改为 0.5 厘米，导出 vAlign bottom、textDirection tbRl、tcMar left 283

**导出核对**（保留）：变化的单元格数：边距 1，垂直对齐 1，文字方向 2

*MROffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：“旋转 90 度”中文字符直立堆叠而非侧躺，数字“90”方向颠倒；往返后“竖排文字”变为整体旋转

**编辑操作**（界面判定 可编辑）：Table → Properties：Borders 页把单元格内边距改为 0.5 cm，Text Flow 页设垂直居中、文字方向改为竖排（从上到下）

**导出核对**（保留）：变化的单元格数：边距 6，垂直对齐 1，文字方向 2

*LibreOffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p09.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p09.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：单元格边距与垂直对齐正确，“旋转 90 度”中文字符直立堆叠而非侧躺，数字“90”方向颠倒显示为“06”

**编辑操作**（界面判定 可编辑）：表布局：对齐方式改为垂直居中、文字方向改为竖排、单元格边距左边距改为 0.5 cm（作用于整表）

**导出核对**（保留）：变化的单元格数：边距 6，垂直对齐 1，文字方向 2

*WordCraft 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p09.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边距、垂直对齐与三种文字方向与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：表格 → 表格属性… → 单元格：把“顶端对齐”格改为底端对齐；表格布局 → 文字方向 把竖排文字格改为水平；表格布局 → 单元格边距 把该表默认边距改为上 0.2、左 0.5 厘米，均生效并保留

**导出核对**（保留）：变化的单元格数：边距 6，垂直对齐 1，文字方向 1

*GenOffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C07/p09.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：“竖排文字”单元格按横排显示；单元格边距、垂直对齐与两种旋转方向正确

*Euro-Office 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C07/p08.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“竖排文字”单元格按横排显示，其余方向与对齐正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键单元格 → 表格高级设置 → 单元格：取消使用默认页边距，左边距设为 1 cm；右键 → 文字对齐 把一格改为垂直居中、“顶端对齐”格改为底端；右键 → 文字方向 把竖排文字格改为向上旋转，均即时生效

**导出核对**（保留）：变化的单元格数：边距 1，垂直对齐 2，文字方向 1

*ONLYOFFICE 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p09.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边距与垂直对齐正确、旋转 270° 正确，但竖排文字与旋转 90° 两格按横排显示

**编辑操作**（界面判定 部分）：右键菜单“Vertical alignment”可把单元格改为底端对齐；没有单元格边距与文字方向设置

**导出核对**（部分）：变化的单元格数：边距 0，垂直对齐 1，文字方向 0；已体现 垂直对齐，缺 边距、文字方向

*docx-editor 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p09.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边距与垂直对齐正确，但竖排文字按横排显示，旋转 270° 与 90° 方向相同，列宽也与 Word 不同

**编辑操作**（界面判定 可编辑）：set 单元格 padding.top=200、padding.left=400 改边距，valign=bottom 改垂直对齐，textDirection=tbrl 改文字方向

**导出核对**（保留）：变化的单元格数：边距 1，垂直对齐 1，文字方向 1

*OfficeCLI 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C07/p11.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边距与垂直对齐正确、竖排文字正确，但旋转 90°、270° 两格按横排显示

**编辑操作**（界面判定 仅保留）：单元格边距、垂直对齐与文字方向能保留，但表格选项卡只有底纹、边框、插删、合并、分布、表格对齐、排序等，无对应入口

**导出核对**（未体现）：变化的单元格数：边距 0，垂直对齐 0，文字方向 0

*Univer 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C07/p09.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：单元格边距、行高与垂直对齐正确，但竖排文字、旋转 90°、旋转 270° 三格按横排显示；导出文字方向丢失，Word 中三格变为横排

**编辑操作**（界面判定 部分）：表格浮动工具条“垂直对齐”可把“顶端对齐”格改为底端，导出 vAlign=bottom；单元格边距与文字方向没有入口（三种文字方向也按横排显示）

**导出核对**（部分）：变化的单元格数：边距 0，垂直对齐 1，文字方向 3；已体现 垂直对齐、文字方向，缺 边距

*JitWord 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p05.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p05.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-06-after.webp)

[← C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md) · [C07-07 固定列宽与根据内容调整 →](https://quirekit.github.io/docx-bench/probes/C07-07/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
