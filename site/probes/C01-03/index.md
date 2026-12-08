# C01-03 下划线类型

> HTML: https://quirekit.github.io/docx-bench/probes/C01-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md

C01 字符格式 · 常用

- **显示看什么**: 单线、双线、粗线、点线、波浪线、虚线及下划线颜色
- **编辑操作**: 把单下划线改为波浪线并改下划线颜色
- **测试文件**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C01-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 错误 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 不可用 | 丢失 | 丢失 |
| [docx-editor](#docx-editor) | 偏差 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 仅保留 | 部分 | 部分 |
| [JitWord](#jitword) | 偏差 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：线型、仅字下划线与红色均正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C01/p03.webp)

*WPS 桌面版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-03-before.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：七种线型、仅字下划线与红色下划线均正确

**编辑操作**（界面判定 可编辑）：格式设置 → 文本 → 下划线选“波浪线”，线条颜色选红色，显示随之改变

**导出核对**（保留）：下划线为 wave，颜色 E5484D

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C01/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：单线、双线、粗线、点线、波浪线、虚线、点划线与红色正确；界面中“仅字下划线”整行没有下划线（金山导出的 PDF 中有）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：右键 → 字体打开右侧文本面板，下划线类型选波浪线、线条颜色选蓝色，导出为波浪下划线（粗波浪 wavyHeavy）蓝色

**导出核对**（保留）：下划线为 wavyHeavy，颜色 0070C0

*WPS 网页版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C01/p03.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：七种线型、仅字下划线与红色下划线均正确

**编辑操作**（界面判定 可编辑）：开始 → 下划线下拉“下划线样式和颜色”选波浪线并选红色，导出为 wave 下划线、颜色 DC2626

**导出核对**（保留）：下划线为 wave，颜色 DC2626

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C01/p03.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：显示正确；往返后“仅字下划线”变成连续下划线

**编辑操作**（界面判定 可编辑）：Format → Character → Font Effects：下划线改为 Wave（波浪线），下划线颜色改为砖红，界面即时生效

**导出核对**（保留）：下划线为 wave，颜色 FF4000

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p03.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C01/reopen/export/p03.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：单线、双线、粗线、点线、波浪线、虚线、点划线、仅字下划线与红色下划线均正确

**编辑操作**（界面判定 可编辑）：开始 → 下划线下拉：单下划线改为波浪线，“下划线颜色”子菜单改为蓝色，均生效

**导出核对**（保留）：下划线为 wave，颜色 0F9ED5

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：单线、双线、粗线、点线、波浪线、虚线、点划线与红色下划线均正确；仅字下划线画成连续下划线（空格下也有线）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：格式 → 字体对话框：下划线线型改为波浪线，下划线颜色取消“自动”改为蓝色，两项都生效

**导出核对**（保留）：下划线为 wave，颜色 0000FF

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C01/p03.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：双线、粗线、点线、波浪线、虚线、点划线全部画成普通单线，仅字下划线画成连续线，红色下划线显示为黑色；往返：下划线线型保留，红色下划线颜色丢失、变为黑色

**内核抽样·edit**：与 ONLYOFFICE 一致：各种下划线都显示成黑色单线；U 按钮只有开关，段落高级设置 → 字体也没有下划线线型与颜色

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C01/p03.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p03.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/euro-office/C01/edit/C01-03-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：双线、粗线、点线、波浪线、虚线、点划线全部画成普通单线，仅字下划线画成连续线，下划线颜色未显示为红色；往返：双线、粗、点、波浪、虚、点划、仅字下划线都变成单线，下划线颜色丢失

**编辑操作**（界面判定 不可用）：各种下划线都显示成黑色单线，下划线颜色也不显示；开始选项卡只有单下划线开关，段落高级设置 → 字体也没有下划线线型与颜色，无法改为波浪线

**导出核对**（未体现）：仍为 single，无颜色

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p03.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p03.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：七种线型与红色正确，仅字下划线画成连续线

**编辑操作**（界面判定 仅保留）：工具栏与格式菜单只有单下划线开关，没有下划线线型与下划线颜色入口，无法改为波浪线或改颜色；旁边可以输入

**导出核对**（未体现）：仍为 single，无颜色

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：线型与红色正确，仅字下划线画成连续线；下划线在中西文交界处高低错开

**编辑操作**（界面判定 可编辑）：set run 的 underline=wave 与 underline.color=#0070C0，单下划线改为蓝色波浪线

**导出核对**（保留）：下划线为 wave，颜色 0070C0

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C01/p03.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 仅保留 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：仅字下划线画成连续线，红色下划线显示为黑色；往返后下划线颜色丢失变为黑色

**编辑操作**（界面判定 仅保留）：波浪线等下划线类型能显示并在旁边输入后保留，但开始选项卡只有下划线开关，菜单、右键与面板均无下划线线型入口，无法改线型

**导出核对**（未体现）：仍为 single，无颜色

*Univer 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C01/p03.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p03.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：双线、点线、波浪线、虚线与红色下划线正确，但粗线画成普通单线、点划线画成虚线、仅字下划线画成连续线；往返后所有线型都变成单线，下划线红色丢失

**编辑操作**（界面判定 部分）：“开始 → 下划线”下拉可选波浪线并在颜色板设红色，编辑器显示正确；但导出 DOCX 退回单线且丢失下划线颜色

**导出核对**（未体现）：仍为 single，无颜色

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-03-after.webp)

[← C01-02 字号与中文字号名](https://quirekit.github.io/docx-bench/probes/C01-02/index.md) · [C01-04 删除线与双删除线 →](https://quirekit.github.io/docx-bench/probes/C01-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
