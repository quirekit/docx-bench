# C07-01 横向与纵向合并

> HTML: https://quirekit.github.io/docx-bench/probes/C07-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md

C07 表格 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 拆分一个合并单元格，再合并两个横向单元格
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 部分 |
| [JitWord](#jitword) | 偏差 | 可编辑 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：合并正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C07/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：横纵合并与 Word 一致

**编辑操作**（界面判定 可编辑）：右键“取消合并单元格”拆开横向合并格，再拖选两格后用表格工具条“合并单元格”合并，结构正确。

**导出核对**（保留）：横向合并 4→4 处，纵向合并格 5→5；拆开 1 处，新合并 [(4, 1, 2)]

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C07/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：右键“取消合并”拆开 2×2 合并格；拖选 B5、C5 后右键“合并单元格”，内容按行叠放

**导出核对**（保留）：横向合并 4→3 处，纵向合并格 5→3；拆开 4 处，新合并 [(4, 1, 2)]

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C07/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：横纵合并与 Word 一致

**编辑操作**（界面判定 可编辑）：Table → Split Cells 把 2×2 合并单元格纵向拆为两列；选中 A5、B5 后 Table → Merge Cells 合并

**导出核对**（保留）：横向合并 4→3 处，纵向合并格 5→7；拆开 2 处，新合并 [(4, 0, 2)]

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：横纵合并与 Word 一致；原样导出与原文件逐字节相同；编辑导出“【已编辑】”只出现在首段标题末尾，其余部件未变

**编辑操作**（界面判定 可编辑）：点进纵向合并单元格后用表格布局 → 拆分 → 拆分已合并单元格拆成 3 行，再按住 Shift 选中 D2、E2 点表格布局 → 合并，导出 gridSpan 2 且原有其他合并保留

**导出核对**（保留）：横向合并 4→5 处，纵向合并格 5→2；拆开 3 处，新合并 [(1, 3, 2)]

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C07/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：横纵合并与 Word 一致（行高受文档网格影响偏大，不降级）

**编辑操作**（界面判定 可编辑）：右键 → 拆分单元格把“横向合并 2 列”拆成两列；拖选 D5、E5 右键 → 合并单元格

**导出核对**（保留）：横向合并 4→4 处，纵向合并格 5→5；拆开 1 处，新合并 [(4, 3, 2)]

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：横纵合并与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：表格布局 → 拆分单元格可把 2×2 合并格拆成 4 格；合并只在整行/整列选中时可用，拖选或 Shift 点选 B5、C5 都只选中文字，合并单元格保持灰色

**导出核对**（部分）：横向合并 4→2 处，纵向合并格 5→3；拆开 4 处，新合并 []；已体现 拆分合并格，缺 合并两个横向单元格

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：横纵合并与 Word 一致

**内核抽样·edit**：与 ONLYOFFICE 一致：右键 → 拆分单元格把“横向合并 2 列”拆回两格；选中 B3、C3 后右键 → 合并单元格

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C07/p01.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/euro-office/C07/edit/C07-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：横纵合并与 Word 一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键 → 拆分单元格把“横向合并 2 列”拆回两格；选中 B3、C3 两格后右键 → 合并单元格合并为一格

**导出核对**（保留）：横向合并 4→4 处，纵向合并格 5→5；拆开 1 处，新合并 [(2, 1, 2)]

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：横纵合并与 Word 一致；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：右键“Split cell”把“横向合并 2 列”拆为 2 列；拖选 B3、C3 后右键“Merge cells”合并（合并后单元格宽 240px）

**导出核对**（保留）：横向合并 4→4 处，纵向合并格 5→5；拆开 1 处，新合并 [(2, 1, 2)]

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：横纵合并与 Word 一致（行高偏大）；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 部分）：set 单元格 colspan=1 拆分“横向合并 2 列”（补出空单元格），set colspan=2 合并 B5 与 C5；合并时直接丢弃被并单元格的文字“C5”，Word 会保留

**导出核对**（保留）：横向合并 4→4 处，纵向合并格 5→5；拆开 1 处，新合并 [(4, 1, 2)]

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C07/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 部分

**显示与往返**：横纵合并与 Word 一致；编辑导出“【已编辑】”只出现在首段标题末尾，但表格中“2 × 2”的“×”字体被改变

**编辑操作**（界面判定 部分）：表格选项卡 Merge cells 合并 B5、C5 成功，但对 2×2 合并格点 Unmerge cells 无效，合并格仍保留

**导出核对**（部分）：横向合并 4→5 处，纵向合并格 5→5；拆开 0 处，新合并 [(4, 1, 2)]；已体现 合并两个横向单元格，缺 拆分合并格

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C07/p01.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：横纵合并正确，但五列等宽的表格 A 列显示为其他列的约两倍宽；往返合并与列宽保留（导出丢失全部段前分页，各探针不再另起一页，Word 中由 14 页变为 7 页）；编辑导出“【已编辑】”只出现在首段标题末尾，其余内容与原样导出一致

**编辑操作**（界面判定 可编辑）：表格浮动工具条“拆分单元格”拆开 2×2 合并格，框选 D2、E2 后“合并单元格”；导出 gridSpan/vMerge 正确

**导出核对**（保留）：横向合并 4→3 处，纵向合并格 5→3；拆开 4 处，新合并 [(1, 3, 2)]

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C07/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-01-after.webp)

[← C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) · [C07-02 跨页重复标题行 →](https://quirekit.github.io/docx-bench/probes/C07-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
