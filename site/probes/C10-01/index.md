# C10-01 目录

> HTML: https://quirekit.github.io/docx-bench/probes/C10-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md

C10 域与引用 · 常用

- **显示看什么**: 多级缩进、前导符、页码与超链接
- **编辑操作**: 新增一个标题后更新目录
- **测试文件**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C10-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中目录内容与行距正确（两倍行距只出现在 PDF）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C10/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：目录多级缩进、前导符、页码与条目行距与 Word 一致；往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：新增段落并在段落样式框设为“标题 2”，经“插入 → 引用 → 目录 → 更新目录”后目录出现新条目。

**导出核对**（保留）：全文标题 6→7 个，新标题 ['适用范围', '新增小节']；目录中出现 ['新增小节']

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C10/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：目录多级缩进、点状前导符与右对齐页码与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：新增段落套“标题 2”后目录工具“更新整个目录”出现新条目；但新标题在金山里被单独排到下一页，目录页码仍写 1，显示与目录不一致

**导出核对**（保留）：全文标题 6→7 个，新标题 ['新增小节']；目录中出现 ['新增小节']

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：目录多级缩进、点状前导符与右对齐页码与 Word 一致；原样导出与原文件逐字节相同；编辑导出“【已编辑】”只出现在首段标题末尾，其余部件未变

**编辑操作**（界面判定 可编辑）：在本页末尾回车输入“新增小节”，从样式窗格“在文档中”套用 heading 2，再用引用 → 更新目录选“更新整个目录”，目录出现新的二级条目，导出 TOC2 条目与 pStyle 正确；新标题没有自动带上章节编号

**导出核对**（保留）：全文标题 6→7 个，新标题 ['范围调整', '新增小节']；目录中出现 ['新增小节']

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C10/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：往返后目录条目丢失点状前导符与右对齐页码

**编辑操作**（界面判定 可编辑）：新增标题 2“新增小节”后右键目录 → 更新目录，新条目出现且后续编号顺延

**导出核对**（保留）：全文标题 6→7 个，新标题 ['新增小节', '目的（改）']；目录中出现 ['新增小节', '目的（改）']

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p01.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：新增标题 1.2 NEW（标题 2 样式）后用 引用 → 更新目录，目录出现新条目并保持缩进与前导符

**导出核对**（保留）：全文标题 6→7 个，新标题 ['NEWY', '范围Z']；目录中出现 ['NEWY', '范围Z']

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：多级缩进、点状前导符、右对齐页码与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：新增一段并用样式窗格设为标题 2，引用 → 更新目录后出现新条目；但原有条目的自动编号（1、1.1、1.2.1 等）全部丢失

**导出核对**（保留）：全文标题 6→7 个，新标题 ['适用对象与范围', '1.3 新增小节']；目录中出现 ['适用对象与范围', '1.3 新增小节']

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C10/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：整篇行距偏紧（文档网格），不降级

**内核抽样·edit**：与 ONLYOFFICE 一致：本页末尾回车输入 NEW 并套用“标题 2”，引用 → 更新表格，目录出现“1.3 NEW”并带页码

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C10/p01.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/euro-office/C10/edit/C10-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：本页末尾回车，套用“标题 2”输入新标题；引用 → 更新表格 → 更新整个目录，目录出现新条目并带页码

**导出核对**（保留）：全文标题 6→7 个，新标题 ['范围（修订）', '新增小节']；目录中出现 ['新增小节']

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：在第 2 章末尾回车、套用 Heading 1 输入“新增标题”，右键目录选“Refresh table of contents”后目录出现新标题

**导出核对**（保留）：全文标题 6→7 个，新标题 ['新增标题']；目录中出现 ['新增标题']

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：目录前导符显示为实线而非点线，编号与标题文字之间缺空格（“1概述”），条目行距偏大；往返原样保存，【已编辑】只在首段

**编辑操作**（界面判定 部分）：add paragraph style=2 新增二级标题，refresh（macOS 无 Word，走 HTML 后备）重建目录后出现新条目；但重建的目录丢失标题编号、点状前导符与页码

**导出核对**（保留）：全文标题 6→7 个，新标题 ['适用范围', '新增标题']；目录中出现 ['适用范围', '新增标题']

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C10/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：目录多级缩进、前导符、页码正确；正文标题段前距偏小（非检查点）；往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 仅保留）：能新增 Heading 2 段落，但目录不随之更新，菜单与右键均无更新目录入口

**导出核对**（部分）：全文标题 6→7 个，新标题 ['1.3 新增标题']；目录中出现 无；目录没有新增条目

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C10/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：Word 视图为一整张连续纸不分页（不降级）；目录多级缩进、点状前导符与页码均显示，但前导符在页码前提前结束、页码未右对齐到版心边缘，条目行距偏大、文字为字体替换；往返后 TOC 域保留，但二三级条目缩进变小、一级条目字号变大；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致

**编辑操作**（界面判定 部分）：新增段落设为二级标题后，目录块的“更新目录”能加入新条目；但更新后所有条目页码都变成 1（第 2 章原为第 2 页），新标题也没有 1.3 编号，导出同样

**导出核对**（保留）：全文标题 6→7 个，新标题 ['新增标题']；目录中出现 ['新增标题']

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C10/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-01-after.webp)

[← C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md) · [C10-02 题注 →](https://quirekit.github.io/docx-bench/probes/C10-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
