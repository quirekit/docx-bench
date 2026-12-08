# C01-04 删除线与双删除线

> HTML: https://quirekit.github.io/docx-bench/probes/C01-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md

C01 字符格式 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 给一段文字加双删除线，再取消删除线
- **测试文件**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C01-04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [WordCraft](#wordcraft) | 偏差 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C01/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：格式设置 → 文本 → 双删除线按钮：给删除线段加双删除线，再在双删除线段点掉取消

*QuireKit Classic 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C01/p04.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：双删除线为两条线；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：右侧文本面板：单删除线一行点双删除线生效；双删除线一行再点双删除线按钮取消不了，改点删除线按钮后取消，导出正确

*WPS 网页版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C01/p04.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：字体对话框勾选双删除线后第一行导出为 dstrike，第二行取消删除线后导出不再带删除线

*MROffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C01/p04.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*LibreOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：双删除线显示为单删除线

*WordCraft 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p04.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：格式 → 字体对话框：给删除线一行勾“双删除线”（需手动取消单删除线，两者不互斥），再给双删除线一行取消勾选，均生效

*GenOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C01/p04.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C01/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键 → 段落高级设置 → 字体：把单删除线一行改为双删除线，再取消双删除线一行的删除线

*ONLYOFFICE 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p04.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 部分）：只有单删除线开关，没有双删除线入口；用工具栏删除线按钮取消删除线成功

*docx-editor 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p04.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：set run dstrike=true 给标签文字加双删除线，再 set strike=false 取消“删除线”一行的删除线

*OfficeCLI 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C01/p04.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 部分）：开始选项卡删除线按钮可增删单删除线，但无双删除线入口，对双删除线文字点按钮会直接清除（导出 strike 与 dstrike 均为 0）

*Univer 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C01/p04.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：双删除线显示为单删除线；往返后双删除线变成单删除线

**编辑操作**（界面判定 部分）：“开始 → 删除线”只有单删除线，无双删除线入口（导入的双删除线也显示成单线）；取消删除线正常

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-04-after.webp)

[← C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md) · [C01-05 上标与下标、位置提升降低 →](https://quirekit.github.io/docx-bench/probes/C01-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
