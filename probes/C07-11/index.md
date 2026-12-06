# C07-11 不规则表格

> HTML: https://quirekit.github.io/docx-bench/probes/C07-11/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-11/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md

C07 表格 · 常用

- **显示看什么**: 各行列数不同、gridBefore 与 gridAfter
- **编辑操作**: 在不规则表格中插入一列并删除一个单元格
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-11.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 部分 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 部分 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p15)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WPS 桌面版 p15](https://quirekit.github.io/docx-bench/img/wps/C07/p15.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各行列数、gridBefore/gridAfter 与 Word 一致

**编辑操作**（界面判定 部分）：右键“在右侧插入列”可在不规则表格中插列，但没有删除单个单元格的入口（只能删行、列或整表）。

**导出核对**（部分）：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格

*QuireKit Classic 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C07/p14.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：右键→插入行列→右侧插入 1 列成功（导出 7 列网格，gridBefore/gridAfter 保留），但右键与浮动工具栏删除只有删除行/列/表格，无删除单元格

**导出核对**（部分）：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格

*WPS 网页版 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WPS 网页版 p14](https://quirekit.github.io/docx-bench/img/kdocs/C07/p14.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致

**编辑操作**（界面判定 部分）：表格 → 插入 → 在之后插入列可行，但各行新单元格位置不齐；表格菜单与右键“删除”只有行、列、表格，没有删除单元格

**导出核对**（部分）：网格列数 6→8；消失的单元格 无；已体现 插入一列，缺 删除一个单元格

*LibreOffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p14.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各行列数、gridBefore/gridAfter 与 Word 一致

**编辑操作**（界面判定 部分）：表格布局 → 插入 → 在右侧插入列可用，但不规则行的跨列被改宽（3-2、4-1 跨 3 列，5-2 跨 4 列）；删除单元格对话框提示“表格中有合并的单元格，无法移动单元格”，右侧左移和下方上移都不可选，只能删整行或整列，无法删除单个单元格

**导出核对**（部分）：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格

*MROffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C07/p14.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：各行列数、gridBefore/gridAfter 结构正确，但 6 列不等分（首末列偏宽、中间列偏窄）

**编辑操作**（界面判定 部分）：右键 → 插入 → 在右侧插入列、删除 → 删除单元格都能执行，但插入的列在有前空格的第 2 行错位一格，删除 2-4 后第 1 行 1-5 列宽也随之改变

**导出核对**（保留）：网格列数 6→7；消失的单元格 ['2-4']

*WordCraft 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p14.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各行列数、gridBefore/gridAfter 与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：表格布局 → 右侧插入 在不规则表格中插入一列（各行 gridBefore/gridAfter 与跨列随之调整）；表格布局 → 删除 → 删除单元格… 选“右侧单元格左移”删除 1-6，导出为 gridAfter=1，均正确

**导出核对**（保留）：网格列数 6→7；消失的单元格 ['1-6']

*GenOffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：各行列数不同、gridBefore 与 gridAfter 与 Word 一致

*Euro-Office 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C07/p13.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 部分）：右键“1-3” → 插入 → 右栏，各行增加一列；右键“2-3” → 删除 → 单元格（向左移动）删掉该格。插入列时第 3、5 行在跨列单元格前多出空格，3-2、5-2 的跨列位置右移一格，与上方各列错位

**导出核对**（保留）：网格列数 6→9；消失的单元格 ['2-3']

*ONLYOFFICE 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p14.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各行列数与 gridBefore/gridAfter 位置正确，但 3-1、3-3 在空网格上方的上边框缺失

**编辑操作**（界面判定 仅保留）：不规则表格中右键菜单的“Insert column left/right”为灰色不可用，无法插入列；右键菜单只有Delete row/Delete column/Delete table，没有删除单个单元格

**导出核对**（未体现）：网格列数 6→6；消失的单元格 无

*docx-editor 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p14.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：gridBefore 被忽略：第 2、4 行左对齐到第一列，单元格整体错位

**编辑操作**（界面判定 部分）：remove tc 删除第 2 行一个单元格可用；add --type column 只能在末尾追加列（中间插入因跨列单元格被拒），带 gridAfter 的第 2、5 行新单元格放在后空格之前，列位置错乱且宽度不一

**导出核对**（保留）：网格列数 6→7；消失的单元格 ['2-2']

*OfficeCLI 显示 (p16)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C07/p16.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-11-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各行列数、gridBefore/gridAfter 与 Word 一致

**编辑操作**（界面判定 部分）：表格选项卡 Insert column right 插入一列，导出 7 列；Delete 菜单只有删行、删列、删表，无删除单元格

**导出核对**（部分）：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格

*Univer 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C07/p14.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-11-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各行列数、gridBefore/gridAfter 与 Word 一致

**编辑操作**（界面判定 部分）：选中 1-3、2-2 两格后用表格浮动工具条“在右侧添加列”，跨列与 gridBefore/After 正确调整；没有删除单个单元格的入口，且导出后该表列宽全部丢失（gridCol 均为 100）

**导出核对**（部分）：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格

*JitWord 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C07/p06.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-11-after.webp)

[← C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md) · [C08-01 嵌入型图片 →](https://quirekit.github.io/docx-bench/probes/C08-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
