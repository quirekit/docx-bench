# C07-10 表格对齐与缩进

> HTML: https://quirekit.github.io/docx-bench/probes/C07-10/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-10/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md

C07 表格 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 把表格对齐从居中改为右对齐，修改左缩进
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-10.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 部分 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 仅保留 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C07/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左缩进、居中、右对齐与负缩进伸入左页边距均与 Word 一致

**编辑操作**（界面判定 可编辑）：“表格整体对齐”改为表格右对齐，“表格设置 → 表格 → 左缩进”改为 2 cm，结果正确。

**导出核对**（部分）：居中表格 jc center→right（行级 ['center']）；左缩进 840→1134；行级 jc 仍与表格级冲突

*QuireKit Classic 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C07/p13.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：表格手柄菜单→对齐方式把整表改为右对齐（导出 jc=right），但没有表格左缩进入口

**导出核对**（部分）：居中表格 jc center→right（行级 ['right']）；左缩进 840→840；已体现 改为右对齐，缺 修改左缩进

*WPS 网页版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WPS 网页版 p13](https://quirekit.github.io/docx-bench/img/kdocs/C07/p13.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左缩进、居中、右对齐与负缩进均正确

**编辑操作**（界面判定 可编辑）：表格属性 → 表格把居中表格改为右对齐、左缩进表格的缩进由 1.48 改为 2 厘米，导出 jc right、tblInd 1140

**导出核对**（保留）：居中表格 jc center→right（行级 无）；左缩进 840→1140

*MROffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C07/p13.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：显示正确；往返后右对齐表格向右超出右边距约 9 像素

**编辑操作**（界面判定 可编辑）：表格 → 属性 → 表格：居中表改为右对齐，左缩进表的左间距由 1.49 cm 改为 3 cm

**导出核对**（保留）：居中表格 jc center→end（行级 无）；左缩进 840→1696

*LibreOffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p13.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p13.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-10-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：左缩进、居中、右对齐与负缩进均正确

**编辑操作**（界面判定 可编辑）：右键 → 表格属性：居中表格改为右对齐；左对齐表格左缩进由 1.48 cm 改为 3 cm

**导出核对**（保留）：居中表格 jc center→right（行级 无）；左缩进 840→1701

*WordCraft 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p13.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-10-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左缩进、居中、右对齐与负缩进伸入左页边距均与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：表格 → 表格属性… → 表格对齐 把居中表格改为右对齐，生效并保留；属性对话框与功能区都没有表格左缩进的输入项，左缩进无法修改

**导出核对**（部分）：居中表格 jc center→right（行级 ['center']）；左缩进 840→840；已体现 改为右对齐，缺 修改左缩进

*GenOffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C07/p13.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：四种对齐与缩进与 Word 一致

*Euro-Office 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C07/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四种对齐与缩进与 Word 一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键居中表格 → 表格高级设置 → 文本环绕 → 对齐选右，表格移到右侧；左缩进表格在同一处把“从左缩进”由 1.48 cm 改为 70 磅，表格随之右移

**导出核对**（部分）：居中表格 jc center→right（行级 ['center']）；左缩进 840→1400；行级 jc 仍与表格级冲突

*ONLYOFFICE 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p13.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左缩进、居中、右对齐与负缩进均正确

**编辑操作**（界面判定 仅保留）：选中整表后工具栏“右对齐”只改单元格文字对齐，表格位置不变（单元格位移 0px）；没有表格对齐与左缩进入口（无表格属性）

**导出核对**（未体现）：居中表格 jc center→center（行级 ['center']）；左缩进 840→840

*docx-editor 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p13.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左缩进、居中、右对齐正确；负缩进未生效，表格未伸入左页边距

**编辑操作**（界面判定 部分）：set 表格 align=right 只改 tblPr，各行自带的 w:jc=center 仍然生效，需逐行 set tr rowAlign=right（help 中未列为可设）才真正右对齐；set 表格 indent=1200 修改左缩进

**导出核对**（保留）：居中表格 jc center→right（行级 ['right']）；左缩进 840→1200

*OfficeCLI 显示 (p15)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C07/p15.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左缩进、居中、右对齐与负缩进均正确

**编辑操作**（界面判定 部分）：表格选项卡 Table alignment 把居中表格改 Align Right，导出 jc=right；无表格左缩进或环绕定位入口

**导出核对**（部分）：居中表格 jc center→right（行级 无）；左缩进 840→840；已体现 改为右对齐，缺 修改左缩进

*Univer 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C07/p13.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左缩进、居中、右对齐与负缩进均正确

**编辑操作**（界面判定 仅保留）：表格对齐与缩进显示正确；表格浮动工具条、块手柄与右键都没有表格对齐或缩进入口，“开始 → 文字对齐”只改单元格文字

**导出核对**（未体现）：居中表格 jc center→center（行级 无）；左缩进 840→840

*JitWord 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-10-after.webp)

[← C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md) · [C07-11 不规则表格 →](https://quirekit.github.io/docx-bench/probes/C07-11/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
