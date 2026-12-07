# C04-05 正规形式编号

> HTML: https://quirekit.github.io/docx-bench/probes/C04-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md

C04 编号与列表 · 常用

- **显示看什么**: 第二级引用第一级时显示阿拉伯数字
- **编辑操作**: 关闭正规形式编号，引用显示随之变化
- **测试文件**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C04-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 仅保留 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 仅保留 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 仅保留 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 仅保留 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：正规形式编号正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C04/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第二级显示 1.1/1.2/2.1，第三级保留“一.1.1”

**编辑操作**（界面判定 仅保留）：正规形式编号显示正确，但自定义编号对话框（样式、缩进、字体三页）与右键菜单都没有“正规形式编号”开关

**导出核对**（未体现）：第二级仍为正规形式（isLgl）

*QuireKit Classic 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C04/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：编号下拉只有预设样式，右键只有重新编号/继续编号，没有正规形式编号设置入口，导出保留原设置

**导出核对**（未体现）：第二级仍为正规形式（isLgl）

*WPS 网页版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C04/p06.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：正规形式编号正确；往返后说明段标点压缩丢失多折一行，编号不受影响

**编辑操作**（界面判定 可编辑）：Format → Bullets and Numbering → Customize 第 2 级取消 All sublevels Arabic，引用显示由 1.1 变为 一.1

**导出核对**（保留）：3 个第二级示例项都已不是正规形式（原文为正规形式）

*LibreOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p05.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：定义新的多级列表对话框（逐级查看 1–3 级）、列表样式对话框和右键菜单里都没有“正规形式编号”选项，原样导出 isLgl

**导出核对**（未体现）：第二级仍为正规形式（isLgl）

*MROffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C04/p05.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 部分）：多级列表 → 定义新的多级列表 → 2 级取消“正规形式编号”，当前段变为“一.1”；但只作用于当前段，同列表下一项仍显示“1.2”

**导出核对**（部分）：只有 1/3 个第二级示例项关闭了正规形式

*WordCraft 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p05.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第二级显示 1.1/1.2/2.1，第三级保留“一.1.1”；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：已有列表无法修改：右键只有重新开始/继续编号、设置编号值、调整缩进；开始 → 多级列表 → 定义新的多级列表… 虽有“正规形式编号”复选框，但只能新建列表并只作用于当前段（第一级改中文数字、第二级不勾正规形式后该段显示“一.1.”，缩进改变），同列表其余项 1.2、2.1 不变

**导出核对**（部分）：只有 1/3 个第二级示例项关闭了正规形式

*GenOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C04/p05.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：正规形式编号正确；说明段未压缩标点多折一行

*Euro-Office 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C04/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：正规形式编号正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 仅保留）：正规形式编号照常显示；开始 → 多级列表下拉 → 列表设置中只有类型、数字格式与级别，没有“正规形式编号”选项，无法开启或关闭

**导出核对**（未体现）：第二级仍为正规形式（isLgl）

*ONLYOFFICE 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p05.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：没有编号定义对话框，无法关闭“正规形式编号”

**导出核对**（未体现）：第二级仍为正规形式（isLgl）

*docx-editor 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：正规形式编号正确，但第一级伸入左边距、第二级编号缩进，与 Word 位置不同

**编辑操作**（界面判定 可编辑）：set /numbering/abstractNum[@id=4]/level[1] isLgl=false 关闭第二级正规形式编号，引用的第一级随之显示为“一.1”

**导出核对**（保留）：3 个第二级示例项都已不是正规形式（原文为正规形式）

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C04/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：编号能显示并保留，但编号下拉只有预设，右键也无“正规形式编号”或多级列表定义入口

**导出核对**（未体现）：第二级仍为正规形式（isLgl）

*Univer 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C04/p05.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：第二级显示 1.1/1.2/2.1、第三级显示“一.1.1”正确，但第一级“第一部分”伸进左页边距约 44 磅；往返后第三级变成“1.1.1”

**编辑操作**（界面判定 仅保留）：“编号下拉 → Word 编号设置”只有起始值、格式、模板、对齐、后缀与位置，没有“正规形式编号”开关，无法关闭（第一级仍伸进左页边距）

**导出核对**（未体现）：第二级仍为正规形式（isLgl）

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-05-after.webp)

[← C04-04 继续编号与重新开始](https://quirekit.github.io/docx-bench/probes/C04-04/index.md) · [C04-06 项目符号 →](https://quirekit.github.io/docx-bench/probes/C04-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
