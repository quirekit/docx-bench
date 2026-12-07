# C07-04 嵌套表格

> HTML: https://quirekit.github.io/docx-bench/probes/C07-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md

C07 表格 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改嵌套表格的单元格文字，在嵌套表格中插入一行
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [MROffice](#mroffice) | 正确 | — | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | — | 保留 | 保留 |
| [Univer](#univer) | 正确 | — | 保留 | 部分 |
| [JitWord](#jitword) | 偏差 | — | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C07/p08.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两处嵌套表格与 Word 一致

**编辑操作**（界面判定 可编辑）：在嵌套表格单元格中输入文字，并用右键“在下方插入行”给嵌套表格加行，外层表格不受影响。

*QuireKit Classic 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C07/p07.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C07/p07.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致

*LibreOffice 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p07.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两处嵌套表格与 Word 一致

*MROffice 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C07/p07.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：嵌套表格与 Word 一致

*WordCraft 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p07.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两处嵌套表格与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C07/p07.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：嵌套表格与 Word 一致

*Euro-Office 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C07/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p07.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两处嵌套表格与 Word 一致

**编辑操作**（界面判定 可编辑）：修改嵌套表格单元格“内 5”的文字，并在嵌套表格中右键“Insert row below”插入一行

*docx-editor 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p07.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两处嵌套表格与 Word 一致

*OfficeCLI 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C07/p09.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 部分

**显示与往返**：两处嵌套表格与 Word 一致；编辑导出中“3 × 3”的“×”字体被改变

*Univer 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C07/p07.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p07.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两处嵌套表格正确，但外层两列等宽表格左列明显偏宽；往返保留

*JitWord 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C07/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

[← C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md) · [C07-05 斜线表头 →](https://quirekit.github.io/docx-bench/probes/C07-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
