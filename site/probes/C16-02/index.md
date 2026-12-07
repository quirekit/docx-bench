# C16-02 中日韩与拉丁、阿拉伯混排

> HTML: https://quirekit.github.io/docx-bench/probes/C16-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C16-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md

C16 国际化 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 在混排段落中输入中日韩与阿拉伯文字
- **测试文件**: [documents/probes/docx/C16-国际化.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C16-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | — | 部分 | — |
| [MROffice](#mroffice) | 正确 | — | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | — | 部分 | 部分 |
| [docx-editor](#docx-editor) | 错误 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | — | 保留 | 保留 |
| [Univer](#univer) | 偏差 | — | 部分 | 部分 |
| [JitWord](#jitword) | 偏差 | — | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中阿拉伯文连写、中英自动加空与关闭均正确（字母断开只出现在 PDF）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C16/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：中日韩、拉丁、阿拉伯混排与中英自动加空/关闭加空均与 Word 一致（字体替换）

**编辑操作**（界面判定 可编辑）：在混排段落中输入中文、日文、韩文与阿拉伯文，文字按序插入且显示正常。

*QuireKit Classic 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C16/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：中日韩、拉丁与阿拉伯混排正确，自动加空与关闭加空都与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C16/p02.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：“关闭自动加空”一行仍加了空隙；往返后该行也被加空

*LibreOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p02.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p02.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：中日韩、拉丁、阿拉伯混排与中英自动加空/关闭加空均与 Word 一致（字体替换）

*MROffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C16/p02.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致，中英自动加空与关闭加空均正确

*WordCraft 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p02.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：中日韩、拉丁、阿拉伯混排与中英自动加空/关闭加空均与 Word 一致；韩文句末“.”前多出小空隙；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C16/p02.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：中英文之间自动加空未生效（“Word测试2026年版本v1.2”与关闭自动加空一行相同）；日文改用粗黑字形为字体替换；往返：“关闭自动加空”（autoSpaceDE/DN）丢失，该行中英文之间又加了空

*Euro-Office 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C16/p02.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C16/reopen/export/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：中英文之间自动加空未生效（“Word测试2026年版本v1.2”）；往返：“关闭自动加空”丢失，该行中英文之间又加了空

*ONLYOFFICE 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p02.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p02.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p02.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：同一段落混排中阿拉伯文字母未连写并压到前面的韩文上

**编辑操作**（界面判定 可编辑）：在混排段落中输入中日韩文字“汉字かな한글”成功、阿拉伯文“عربي”成功（阿拉伯字母不连写属显示问题，见显示维度）

*docx-editor 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：中英文之间自动加空未生效（“Word测试2026年版本v1.2”）

*OfficeCLI 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C16/p02.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：“关闭自动加空”一行仍加了中英文空隙；往返后该行也被加空

*Univer 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C16/p02.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p02.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：中英文之间自动加空未生效（“Word测试2026年版本v1.2”）；导出丢失 autoSpaceDE/DN 关闭设置，往返后“关闭自动加空”一行也被加空

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export-edited/p01.webp)

[← C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) · [C16-03 复杂文字 →](https://quirekit.github.io/docx-bench/probes/C16-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
