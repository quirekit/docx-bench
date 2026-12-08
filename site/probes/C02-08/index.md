# C02-08 首字下沉与悬挂

> HTML: https://quirekit.github.io/docx-bench/probes/C02-08/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-08/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md

C02 段落 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 把首字下沉改为悬挂，修改下沉行数
- **测试文件**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C02-08.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | — | 丢失 | — |
| [WordCraft](#wordcraft) | 错误 | — | 部分 | — |
| [GenOffice](#genoffice) | 偏差 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | — | 保留 | 保留 |
| [Univer](#univer) | 错误 | — | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中下沉 3 行与悬挂 3 行均正确（只占两行只出现在 PDF）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WPS 桌面版 p12](https://quirekit.github.io/docx-bench/img/wps/C02/p12.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首字下沉与悬挂均生效；下沉段只避让 3 行，Word 第 4 行也缩进

**编辑操作**（界面判定 可编辑）：插入 → 首字下沉对话框：选“悬挂”，下沉行数改为 2

*QuireKit Classic 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C02/p12.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-08-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WPS 网页版 p12](https://quirekit.github.io/docx-bench/img/kdocs/C02/p12.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首字下沉与悬挂均生效，但下沉字与悬挂字偏大、上移压住上方说明文字

*MROffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C02/p12.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：界面中首字悬挂仍显示成正文内下沉（未伸入左页边距，首字带灰色域底纹属界面标记）；往返后首字下沉与悬挂都变成段首大字

*LibreOffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p12.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p12.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：首字下沉“春”与悬挂“夏”在编辑器画布中同样被画成远超三行高度的巨字，压住标题且“夏”伸出页面左缘（截取未识别标题，按 C02-07 裁图末尾核对）；往返：悬挂首字的水平锚点由 page 变为 text，Word 中“夏”不再位于左页边距而成为普通下沉

*WordCraft 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p12.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C02/reopen/export/p12.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首字下沉与悬挂均生效；下沉段只避让 3 行（Word 第 4 行也缩进）；悬挂段前 3 行正文被推向右侧，Word 正文仍从左边距开始；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C02/p12.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：首字下沉与悬挂均生效；下沉字位置偏上，下沉段第 4 行缩进量与 Word 不同

*Euro-Office 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C02/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首字下沉与悬挂均生效；下沉字位置偏上，第 4 行缩进量与 Word 不同；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p12.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首字下沉与悬挂均生效；下沉段只避让 3 行，Word 第 4 行也缩进

**编辑操作**（界面判定 仅保留）：没有首字下沉入口（格式菜单、插入菜单、右键菜单均无），无法改为悬挂或修改下沉行数；旁边可以输入

*docx-editor 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p12.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-08-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首字下沉正确；首字悬挂显示成正文内下沉，未伸入左页边距

*OfficeCLI 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C02/p12.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：首字下沉与悬挂都显示成单独一行的大字，正文排在其下；往返后下沉字略小、位置偏上

*Univer 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C02/p12.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p12.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p12.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：首字下沉与悬挂都画成单独一行的大字，正文排在其下方而不是环绕；导出不含首字下沉框架，Word 中同样显示为独立大字段落

*JitWord 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p07.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p07.webp)

[← C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md) · [C02-09 中文版式 →](https://quirekit.github.io/docx-bench/probes/C02-09/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
