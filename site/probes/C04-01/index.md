# C04-01 多级列表

> HTML: https://quirekit.github.io/docx-bench/probes/C04-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md

C04 编号与列表 · 常用

- **显示看什么**: 1 / 1.1 / 1.1.1
- **编辑操作**: 在多级列表中插入一项并降级，后续编号更新
- **测试文件**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C04-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 可编辑 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编号与缩进一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C04/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：1 / 1.1 / 1.1.1 编号与缩进与 Word 一致；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：在“适用范围”后回车、按 Tab 降级并输入，新项显示 1.1.1，后续“术语”“缩略语”顺延为 1.1.2、1.1.3

**导出核对**（保留）：新增“新增条款”层级 2，前一项层级 1；原有项所在列表 ['1']

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C04/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：在 1.1 项末回车新建一项并按 Tab 降级为 1.1.1，原 1.1.1、1.1.2 自动更新为 1.1.2、1.1.3，导出 ilvl=2 同一列表

**导出核对**（保留）：新增“新增项”层级 2，前一项层级 1；原有项所在列表 ['2']

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C04/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：编号与缩进一致

**编辑操作**（界面判定 可编辑）：在 1.1 后回车插入新项，Tab 降级为 1.1.1，原 1.1.1/1.1.2 顺延为 1.1.2/1.1.3

**导出核对**（保留）：新增“新增条款”层级 2，前一项层级 1；原有项所在列表 ['1']

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编号与缩进与 Word 一致；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 部分）：在二级条目行尾回车输入新条目、按 Tab 降为三级，页面显示 1.1.1 且后续编号顺延；但导出把新条目及其后的条目移到新的 numId 15 与单独的抽象编号，Word 中编号可能断开重排

**导出核对**（保留）：新增“新增条目”层级 2，前一项层级 1；原有项所在列表 ['1', '15']

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C04/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：在 1.1 后回车插入新项，用“增加缩进量”（⌘M）降为 1.1.1，后续 1.1.2、1.1.3 与 1.2 自动更新；在文字后按 Tab 不会降级

**导出核对**（保留）：新增“新增项”层级 2，前一项层级 1；原有项所在列表 ['1']

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：1 / 1.1 / 1.1.1 编号与缩进与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：在 1.1 后回车新增一项，开始 → 增加缩进降为 1.1.1，后续 1.1.2/1.1.3/1.2 自动更新；Tab 键不能降级

**导出核对**（保留）：新增“新增项”层级 2，前一项层级 1；原有项所在列表 ['1']

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C04/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：编号与缩进一致；行距比 Word 紧（文档网格），不计入本项

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C04/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编号与缩进一致；行距比 Word 紧（未按文档网格行距排版，见 C05-05），不计入本项；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：在“1.1 适用范围”后回车新增一项，按 Tab 降为第 3 级显示 1.1.1，其后“术语、缩略语”顺延为 1.1.2、1.1.3

**导出核对**（保留）：新增“新增条目”层级 2，前一项层级 1；原有项所在列表 ['1']

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编号与缩进一致（截图页面偏移，内容完整）；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：在“1.1 适用范围”后回车新增一项并按 Tab 降为第 3 级，新项编号为 1.1.1，原“术语”“缩略语”顺延为 1.1.2、1.1.3（截图核对）

**导出核对**（保留）：新增“新增条目”层级 2，前一项层级 1；原有项所在列表 ['1']

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：1 / 1.1 / 1.1.1 编号正确，但各级缩进比 Word 小，编号后制表符显示为窄空格，文字未对齐；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：add paragraph --after 1.1 并带 numId=1 numLevel=1 插入一项（成为 1.2），再 set numLevel=2 降级为 1.1.1，后续编号顺延

**导出核对**（保留）：新增“新插入的条目”层级 2，前一项层级 1；原有项所在列表 ['1']

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C04/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编号与缩进与 Word 一致；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：在“1.1 适用范围”后回车，空项按 Tab 降级后输入“新增条目”，编号自动成为 1.1.1 并把后续条目顺延为 1.1.2、1.1.3

**导出核对**（保留）：新增“新增条目”层级 2，前一项层级 1；原有项所在列表 ['1']

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C04/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：1 / 1.1 / 1.1.1 编号与缩进与 Word 一致；Word 视图不分页，导出丢失段前分页；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：在“适用范围”末尾回车新增一项并按 Tab 降级，新项编号 1.1.1，后续“术语、缩略语”自动顺延为 1.1.2、1.1.3，导出层级正确

**导出核对**（保留）：新增“新增条目”层级 2，前一项层级 1；原有项所在列表 ['2', '3', '4', '5', '6']

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-01-after.webp)

[← C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) · [C04-02 中文编号 →](https://quirekit.github.io/docx-bench/probes/C04-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
