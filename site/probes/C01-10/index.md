# C01-10 隐藏文字

> HTML: https://quirekit.github.io/docx-bench/probes/C01-10/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-10/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md

C01 字符格式 · 一般

- **显示看什么**: 默认不显示、不占位
- **编辑操作**: 把一段文字设为隐藏，再把隐藏文字取消隐藏
- **测试文件**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C01-10.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | — | 保留 | 保留 |
| [Univer](#univer) | 正确 | — | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![WPS 桌面版 p10](https://quirekit.github.io/docx-bench/img/wps/C01/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：格式设置 → 文本 → 隐藏文字勾选隐藏一段文字；视图 → 显示隐藏文字后选中隐藏文字取消勾选恢复显示

*QuireKit Classic 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C01/p10.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-10-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![WPS 网页版 p10](https://quirekit.github.io/docx-bench/img/kdocs/C01/p10.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

本探针未测。

*MROffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C01/p10.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*LibreOffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p10.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*WordCraft 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p10.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C01/p10.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：隐藏文字“这是一段隐藏文字”被显示出来并占位

*Euro-Office 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C01/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：隐藏文字“这是一段隐藏文字”被显示出来；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p10.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：没有隐藏文字格式入口，也没有显示隐藏文字的开关，无法设置或取消隐藏；旁边可以输入

*docx-editor 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p10.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-10-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

本探针未测。

*OfficeCLI 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C01/p10.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

本探针未测。

*Univer 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C01/p10.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：显示正确；导出时直接删除了隐藏文字内容，Word 中外观不变但隐藏文字已不存在

*JitWord 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

[← C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) · [C01-11 全部大写与小型大写字母 →](https://quirekit.github.io/docx-bench/probes/C01-11/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
