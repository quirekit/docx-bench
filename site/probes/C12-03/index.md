# C12-03 移动修订

> HTML: https://quirekit.github.io/docx-bench/probes/C12-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md

C12 审阅 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 接受一处移动修订
- **测试文件**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C12-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 不可用 | 部分 | 部分 |
| [WPS 网页版](#kdocs) | 偏差 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [MROffice](#mroffice) | 偏差 | — | 待复核 | 待复核 |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 待复核 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | — | 保留 | 保留 |
| [Univer](#univer) | 待复核 | — | 丢失 | 丢失 |
| [JitWord](#jitword) | 待复核 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面判定：移动显示为普通插入，原位置删除只在批注框列出，无移动标记；往返后移动修订作者色次序不同

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C12/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 不可用 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：依据新 pages：移动的丙段首尾都有标记，但按普通插入/删除样式显示，不是 Word 的移动样式；导出丢了 moveFrom/moveToRangeStart，Word 重开后成普通插入/删除

**编辑操作**（界面判定 不可用）：移动修订被拆成普通插入与删除，“接受当前修订”和修订卡片上的接受都没有效果，丙段仍同时留在两处。

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C12/p03.webp)

*往返：QuireKit Classic 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word 打开QuireKit Classic原样导出](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export/p03.webp)
- ![Word 打开QuireKit Classic编辑后导出](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export-edited/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：移动按普通插入显示；原位置的删除不在行内，只在批注栏列出，且该批注框排到下一页；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C12/p03.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据界面与带页边批注的 PDF（pages-markup）：移动修订以绿色双删除线/双下划线标示

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：12-07 补测 pages：丙段新旧位置都有标记，但按普通插入/删除样式显示（青绿下划线、红色删除线），不是 Word 的绿色双线移动样式；导出需登录，往返待补跑

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C12/p03.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据带页边批注的 PDF（pages-markup）：移动修订以绿色双下划线/双删除线标示

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p03.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：移动的丙段在新位置为绿色双下划线、原位置为绿色双删除线，与 Word 移动样式一致；修订竖线为红色（Word 为黑色）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C12/p03.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据转换器 PDF：移动以双下划线/双删除线标示（蓝色，Word 为绿色）

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C12/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网页界面：移动以绿色双下划线/双删除线标示；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出保留 w:moveFrom/w:moveTo 与移动范围标记

**编辑操作**（界面判定 可编辑）：在 Changes 面板对“Moved here”点 ✓ 接受（待处理 18 → 16）（→ 16），之后本页“丙段”出现 1 次

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：移动的丙段首尾都有标记，但按普通插入/删除样式（单下划线、单删除线、红绿色）显示，不是 Word 的移动样式

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C12/p03.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：导出中 w:moveFrom/w:moveTo 丢失，移动被直接接受，只剩移动后的丙段

*Univer 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C12/p03.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 待复核 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：显示待在界面中查看；导出中 w:moveFrom/w:moveTo 与移动范围丢失，丙段文字在新旧两处都变成未标记的普通文字（只剩段落标记的插入/删除），接受修订后丙段会重复

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

[← C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md) · [C12-04 表格行插入删除修订 →](https://quirekit.github.io/docx-bench/probes/C12-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
