# C04-07 编号后的制表符与空格

> HTML: https://quirekit.github.io/docx-bench/probes/C04-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md

C04 编号与列表 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 把编号后的制表符改为空格，修改制表位位置
- **测试文件**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C04-07.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | — | 保留 | 保留 |
| [Univer](#univer) | 正确 | — | 保留 | 保留 |
| [JitWord](#jitword) | 错误 | — | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四种分隔方式与折行对齐一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C04/p07.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：默认制表符、单独 42 磅制表位（首行 42 磅、折行 63 磅）、编号后为空格、无分隔字符四组均与 Word 一致

**编辑操作**（界面判定 部分）：自定义编号 → 缩进 → 编号之后可把制表符改为空格；但对话框没有编号制表位位置，段落“制表位…”里也看不到该制表位，制表位位置改不了

*QuireKit Classic 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C04/p07.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WPS 网页版 p08](https://quirekit.github.io/docx-bench/img/kdocs/C04/p08.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：单独设置 42 磅制表位的一组首行文字落在 63 磅（忽略自定义制表位）；默认制表符、空格与无分隔字符三组正确

*MROffice 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：四种分隔方式一致；往返后正文折行位置略变（标点压缩），制表与缩进位置不变

*LibreOffice 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p07.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*WordCraft 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p07.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四种分隔方式与折行对齐一致；各行比 Word 早一字折行；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C04/p07.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：四种分隔方式与折行对齐一致

*Euro-Office 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C04/p07.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四种分隔方式与折行对齐一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p07.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：没有设置编号后字符（制表符/空格）的入口；段落对话框可改制表位，但不涉及编号后的分隔符；旁边可以输入

*docx-editor 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p07.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编号位置与悬挂缩进均不对：制表符组编号右移、折行未与文字对齐，“无分隔字符”一组编号远离左边距

*OfficeCLI 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C04/p07.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四种分隔方式正确；正文未折行，折行对齐无法核对（字宽差异）

*Univer 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C04/p07.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：默认制表符与无分隔字符两组正确；单独设置 42 磅制表位的一组首行文字落在 63 磅，“编号后为空格”一组仍按制表符与悬挂缩进显示；往返后 42 磅自定义制表位丢失，首行文字落在约 60 磅

*JitWord 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C04/p03.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

[← C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) · [C05-01 纸张与方向混排 →](https://quirekit.github.io/docx-bench/probes/C05-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
