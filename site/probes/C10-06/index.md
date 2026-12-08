# C10-06 计算域与 IF 域

> HTML: https://quirekit.github.io/docx-bench/probes/C10-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md

C10 域与引用 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改计算域引用的数值后更新域
- **测试文件**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C10-06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 丢失 | — |
| [WordCraft](#wordcraft) | 正确 | — | 部分 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | — | 保留 | 保留 |
| [Univer](#univer) | 正确 | — | 保留 | 保留 |
| [JitWord](#jitword) | 错误 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C10/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：计算结果与 IF 域正确

**编辑操作**（界面判定 可编辑）：把表中 1200 改为 2200 后 SUM 与 AVERAGE 计算域自动更新（2350 → 3350）。

*QuireKit Classic 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C10/p06.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-06-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：算式、SUM/AVERAGE 与嵌套 IF 结果正确；表头与“域代码示例：”加粗未显示（非检查点）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：算式域、SUM/AVERAGE 与嵌套 IF 结果正确；表头与“域代码示例：”加粗未显示（非检查点）

*MROffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C10/p06.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：计算结果与 IF 域正确；表头与“域代码示例：”加粗未显示（非检查点）；往返后嵌套 IF 域结果变为“3”和“FORMULA”

*LibreOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p06.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p06.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：计算结果与 IF 域正确；表头加粗未显示（非检查点）；往返后嵌套 IF 域结果“条件成立”变为“3”

*WordCraft 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p06.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p06.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：计算结果、表格公式与 IF 域结果正确；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C10/p06.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C10/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p06.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：把“材料”改为 1500后选中合计按 F9，SUM 域结果仍为 2350；右键也没有“更新域”，无法更新计算域

*docx-editor 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p06.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：表格行高偏大，域代码未用等宽字体（字体替换）

*OfficeCLI 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C10/p06.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：表头与“域代码示例：”中文加粗未显示（非检查点）

*Univer 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C10/p06.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：嵌套 IF 域把内层域代码当成结果显示为“4 > 3 "条件成立" "条件不成立" 条件成立”，算式与表格求和结果正确；往返后同样泄漏域代码，算式、SUM、AVERAGE 域固化为静态文字

*JitWord 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

[← C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) · [C10-07 邮件合并域 →](https://quirekit.github.io/docx-bench/probes/C10-07/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
