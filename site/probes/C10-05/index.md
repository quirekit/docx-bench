# C10-05 日期与文档属性域

> HTML: https://quirekit.github.io/docx-bench/probes/C10-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md

C10 域与引用 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 更新日期域，修改文档属性后更新属性域
- **测试文件**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C10-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 部分 | — |
| [WordCraft](#wordcraft) | 错误 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 部分 | 部分 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | — | 保留 | 保留 |
| [Univer](#univer) | 正确 | — | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | — | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：域代码列字体替换；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C10/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：域结果与格式正确；表格行高略大，域代码列未用等宽字体（字体替换）；往返仅时间域刷新

**编辑操作**（界面判定 可编辑）：双击 DATE 域在“编辑域”中“更新此域”刷新日期，双击 TITLE 域修改属性值后域结果同步更新。

*QuireKit Classic 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C10/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：域结果与格式正确；表头中文加粗未显示、域代码列未用等宽字体（非检查点）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：日期时间格式与文档属性、DOCVARIABLE 正确，但 FILENAME 缺少扩展名（显示“C10-域与引用”，Word 为“C10-域与引用.docx”）；表头加粗未显示

*MROffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：域结果与格式正确；文件名域显示截图时打开的副本名“benchui-C10-350000.docx”（测试环境所致，不计）；关键词分隔符显示为“,”（Word 为“;”）；往返后关键词属性分隔符由“;”变为“,”

*LibreOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p05.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p05.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：域结果中的中文缺字：日期显示为“2026 12 6”缺年月日，主题属性只剩“DOCX”，文件名中文丢失

*WordCraft 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p05.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：域结果与格式正确；时间域为当前时间刷新，不计差异；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C10/p05.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：域代码列字体替换；往返：文档变量丢失，DOCVARIABLE 只剩缓存结果

*Euro-Office 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C10/p05.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C10/reopen/export/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：往返仅时间域刷新；往返：文档变量丢失，DOCVARIABLE 只剩缓存结果

*ONLYOFFICE 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p05.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export/p05.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export-edited/p05.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返仅时间域刷新

**编辑操作**（界面判定 仅保留）：右键日期域结果没有“更新域”，文件菜单没有文档属性入口，无法刷新日期或修改属性后更新属性域；旁边可以输入（菜单中没有：File → Properties）

*docx-editor 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：域代码列未用等宽字体（字体替换）；往返仅时间域刷新

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C10/p05.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：域结果与格式正确；域代码列未用等宽字体（字体替换），表头中文加粗未显示（非检查点）；往返仅时间域刷新

*Univer 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C10/p05.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：日期、时间格式与属性域结果正确；往返后显示一致，但全部域固化为静态文字，时间域不再刷新（停留在 21:45）

*JitWord 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

[← C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md) · [C10-06 计算域与 IF 域 →](https://quirekit.github.io/docx-bench/probes/C10-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
