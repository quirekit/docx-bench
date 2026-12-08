# C03-02 文档默认格式与正文样式

> HTML: https://quirekit.github.io/docx-bench/probes/C03-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C03-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md

C03 样式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改正文样式的字号与段后间距
- **测试文件**: [documents/probes/docx/C03-样式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C03-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 仅保留 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C03/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：正文文字为 #111827 深灰而非纯黑

**编辑操作**（界面判定 部分）：样式管理修改“正文”字号为 12 磅后全文随之变化；但样式表单只有字体、字号、颜色、对齐与行距，没有段前段后，段后间距改不了

**导出核对**（部分）：正文样式字号 21→24，段后 无→无；示例段实际字号 24，段后 None（只改了一项）

*QuireKit Classic 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C03/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：样式管理 → 正文的编辑按钮，字号改为 12 磅（小四）、段后改为 1 行，无样式段落随之变化，导出 Normal 样式正确

**导出核对**（保留）：正文样式字号 21→24，段后 无→313；示例段实际字号 24，段后 313

*WPS 网页版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C03/p03.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 部分）：样式窗格“全部”页修改 Normal 把字号改为 12 磅生效（导出 sz 24），但修改对话框里段前段后与“段落…”按钮灰显，提示 DOCX 样式图保真保留，无法改正文样式的段落间距

**导出核对**（部分）：正文样式字号 21→24，段后 无→无；示例段实际字号 24，段后 None（只改了一项）

*MROffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C03/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：显示正确；往返后“无基准样式段落”的字距与断行变为普通正文的样子

**编辑操作**（界面判定 可编辑）：Styles → Edit Style 修改正文样式（Default Paragraph Style）字号为 12 pt、段后 10 pt，正文段落随之变化

**导出核对**（保留）：正文样式字号 21→24，段后 无→200；示例段实际字号 24，段后 200

*LibreOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p02.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C03/reopen/export/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：无基准样式段落断行与 Word 略有不同（标点未压缩）

**编辑操作**（界面判定 可编辑）：样式库右键“正文”→ 修改：字号改为 14、段后改为 12 磅，使用正文样式的段落随之变化，不基于样式的段落不变

**导出核对**（保留）：正文样式字号 21→28，段后 无→240；示例段实际字号 28，段后 240

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：样式窗格 → 修改…：正文（Normal）样式字号设为 14、段后 12 磅，无样式段与显式正文段随之变化，无基准样式段不受影响

**导出核对**（保留）：正文样式字号 21→28，段后 无→240；示例段实际字号 28，段后 240

*GenOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C03/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C03/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：选中无样式段落改为小四、段后 12 磅，右键 → 格式化为样式 → 更新“正文”样式；显式正文段落随之变化。没有修改样式对话框，只能按所选内容更新

**导出核对**（保留）：正文样式字号 21→24，段后 无→240；示例段实际字号 24，段后 240

*ONLYOFFICE 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：没有修改“正文/Normal”样式的入口（样式列表只能套用：Normal、Heading 1、Heading 2、Probe Title…），只能对段落直接改字号与段后，不会改样式本身

**导出核对**（未体现）：正文样式字号 21→21，段后 无→无；示例段实际字号 21，段后 None

*docx-editor 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：单倍行距偏紧（文档网格，见 C02-03）

**编辑操作**（界面判定 可编辑）：set /styles/a（正文）size=12pt、spaceAfter=6pt，无样式段与显式正文段一起变化

**导出核对**（保留）：正文样式字号 21→24，段后 无→120；示例段实际字号 24，段后 120

*OfficeCLI 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C03/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：样式可显示并能套用，但没有修改样式（字体、段落、基于）的对话框，样式定义无法编辑

**导出核对**（未体现）：正文样式字号 21→21，段后 无→0；示例段实际字号 21，段后 0

*Univer 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C03/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：正文与默认格式显示正确；没有样式管理或修改正文样式的入口，无法改正文样式字号与段后

**导出核对**（未体现）：正文样式字号 21→21，段后 无→无；示例段实际字号 21，段后 None

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C03/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-02-after.webp)

[← C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md) · [C03-03 字符样式与链接样式 →](https://quirekit.github.io/docx-bench/probes/C03-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
