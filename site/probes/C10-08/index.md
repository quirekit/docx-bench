# C10-08 索引

> HTML: https://quirekit.github.io/docx-bench/probes/C10-08/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-08/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md

C10 域与引用 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 新增一个索引项后更新索引
- **测试文件**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C10-08.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 错误 | 仅保留 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 错误 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | — | 保留 | 保留 |
| [Univer](#univer) | 正确 | — | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | — | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中索引条目行距正常、前导符为点线（两倍行距只出现在 PDF）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C10/p08.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首个索引条目被拆开：“表格”被推到右端、页码“2, 6”另起一行，其余条目正确

**编辑操作**（界面判定 仅保留）：索引显示正常，但“域与参数”中没有索引项（XE）类别，也没有更新索引的入口。

*QuireKit Classic 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C10/p08.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-08-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：索引条目、排序、二级缩进、点状前导符与右对齐页码均正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：索引条目、排序、二级缩进与右对齐页码正确，但缺少点状前导符

*MROffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C10/p08.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*LibreOffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p08.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*WordCraft 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p08.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：索引条目、二级缩进、点状前导符与页码均与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C10/p08.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C10/p08.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p08.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首个索引条目被拆开：“表格”被推到右端、页码“2, 6”另起一行，其余条目正确

**编辑操作**（界面判定 仅保留）：没有“标记索引项”与“更新索引”入口（插入、引用与右键菜单均无），无法新增索引项并更新索引；旁边可以输入（菜单中没有：Insert → Index）

*docx-editor 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p08.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-08-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首个索引条目“表格 2, 6”被推到行右端、前面是一整行前导线；全部前导符显示为实线而非点线

*OfficeCLI 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C10/p08.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

本探针未测。

*Univer 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C10/p08.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：索引条目、排序与二级条目正确，但没有点状前导符，页码紧跟条目而非右对齐；往返后 Word 中前导符与右对齐恢复，但 INDEX/XE 域固化为静态文字

*JitWord 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p04.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p04.webp)

[← C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md) · [C11-01 脚注编号格式与每页重新编号 →](https://quirekit.github.io/docx-bench/probes/C11-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
