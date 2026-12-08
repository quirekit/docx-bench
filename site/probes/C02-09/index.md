# C02-09 中文版式

> HTML: https://quirekit.github.io/docx-bench/probes/C02-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md

C02 段落 · 常用

- **显示看什么**: 标点挤压、行首行尾禁则、中西文间自动加空
- **编辑操作**: 开关标点挤压与中西文自动加空
- **测试文件**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C02-09.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | 部分 | 部分 | — |
| [WordCraft](#wordcraft) | 错误 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 不可用 | 部分 | 部分 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 不可用 | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | 不可用 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C02/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：连续标点压缩为半宽，行宽与 Word 一致；行首行尾禁则、溢出边界开关与中西文自动加空均正确

**编辑操作**（界面判定 部分）：格式设置 → 段落 → 中文排版可关闭中西文、中文数字自动加空；文档级“标点挤压”（只压缩标点符号）在界面里找不到入口

**导出核对**（部分）：标点挤压未变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 0）；中西文自动加空有切换 2 处（关→开仅在显式写出属性时计）

*QuireKit Classic 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C02/p13.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标点挤压、行首行尾禁则与中西文间距都与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：段落面板勾选“允许行首标点压缩”、取消“自动调整中文与西文的间距”，导出 topLinePunct 与 autoSpaceDE=0；没有文档级“只压缩标点”设置入口

**导出核对**（保留）：标点挤压已变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 1）；中西文自动加空有切换 1 处（关→开仅在显式写出属性时计）

*WPS 网页版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WPS 网页版 p13](https://quirekit.github.io/docx-bench/img/kdocs/C02/p13.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-09-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标点挤压、行首行尾禁则、中西文自动加空正确；关闭“允许标点溢出边界”与关闭“按中文习惯控制首尾字符”两段仍按默认排，句号留在首行行尾

**编辑操作**（界面判定 可编辑）：段落对话框“中文版式”页勾选允许行首标点压缩、取消中文与西文/数字自动调整间距，导出 topLinePunct 与 autoSpaceDE/DN 为 0；功能区“中文版式”按钮灰显，没有文档级“只压缩标点”设置

**导出核对**（保留）：标点挤压已变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 1）；中西文自动加空有切换 2 处（关→开仅在显式写出属性时计）

*MROffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C02/p13.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-09-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：标点挤压未生效；关闭“允许标点溢出”与“按中文习惯控制首尾字符”两段仍按默认排；关闭自动调整的段仍加空；往返后这三处段落设置丢失

**编辑操作**（界面判定 部分）：Format → Paragraph → Asian Typography 可调标点间距；文档级“只压缩标点”在 Tools → Options → Asian Layout，属文档设置但入口在选项里；导出 settings.xml 不含 characterSpacingControl，文档级标点压缩丢失

**导出核对**（部分）：标点挤压未变（characterSpacingControl compressPunctuation→None，段落 topLinePunct 新增 0）；中西文自动加空有切换 1 处（关→开仅在显式写出属性时计）（另有 2 处关→开但属性被省略，可能是导出丢了属性，不计）

*LibreOffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p13.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p13.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：标点挤压未生效（连续标点未压缩为半宽），默认段落句号未悬挂到行尾外而把前一字带到下一行；关闭溢出、关闭首尾控制与中西文自动加空各段正确；往返：Word 打开显示一致，但导出把 characterSpacingControl 由 compressPunctuation 改为 doNotCompress

**编辑操作**（界面判定 可编辑）：段落对话框“亚洲版式”页勾选压缩行首标点、取消亚洲文字与西文之间添加间距，导出 topLinePunct 与 autoSpaceDE=0；没有文档级“只压缩标点”设置入口

**导出核对**（保留）：标点挤压已变（characterSpacingControl compressPunctuation→doNotCompress，段落 topLinePunct 新增 1）；中西文自动加空有切换 1 处（关→开仅在显式写出属性时计）

*WordCraft 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p13.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-09-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：行首行尾禁则、左括号移行与中西文自动加空正确；连续标点未压缩为半宽；允许标点溢出边界未生效，句号未悬挂而是带两个字换到下一行；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：格式 → 段落 → 中文版式：给关闭自动加空的段落勾选“自动调整中文与西文/数字的间距”后中西文之间出现间距；“允许行首标点压缩”可开关，文档级“只压缩标点”未找到单独入口

**导出核对**（保留）：标点挤压已变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 1）；中西文自动加空有切换 2 处（关→开仅在显式写出属性时计）

*GenOffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-09-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：标点挤压未生效；句号未悬挂到行尾外；中西文、中文与数字之间未自动加空；往返：文档级标点压缩设置丢失；段落上关闭的行首行尾禁则、标点溢出与中西文自动加空设置丢失，按默认开启排版

*Euro-Office 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C02/p13.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p13.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 不可用 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：标点挤压未生效；句号未悬挂到行尾外；中西文、中文与数字之间未自动加空；往返：段落禁则、标点溢出、中西文自动间距的关闭设置丢失

**编辑操作**（界面判定 不可用）：连续标点未压缩、中西文之间没有自动加空，特性本身未显示；段落高级设置、布局选项卡与文件 → 高级设置也都没有标点挤压与中西文自动加空的开关

**导出核对**（部分）：标点挤压已变（characterSpacingControl compressPunctuation→doNotCompress，段落 topLinePunct 新增 0）；中西文自动加空有切换 0 处（关→开仅在显式写出属性时计）（另有 2 处关→开但属性被省略，可能是导出丢了属性，不计）

*ONLYOFFICE 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p13.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p13.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p13.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：没有中文版式设置入口（标点挤压、中西文自动加空均无开关）；旁边可以输入

**导出核对**（未体现）：标点挤压未变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 0）；中西文自动加空有切换 0 处（关→开仅在显式写出属性时计）

*docx-editor 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p13.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标点挤压扩大到所有标点；句号未悬挂到行尾外；关闭禁则段句号未落到行首；中西文、中文与数字之间未自动加空

**编辑操作**（界面判定 可编辑）：set / charSpacingControl=doNotCompress 关闭标点挤压，set 段落 autoSpaceDE/autoSpaceDN=false 关闭中西文与数字自动加空

**导出核对**（保留）：标点挤压已变（characterSpacingControl compressPunctuation→doNotCompress，段落 topLinePunct 新增 0）；中西文自动加空有切换 2 处（关→开仅在显式写出属性时计）

*OfficeCLI 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C02/p13.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-09-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 不可用 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：标点挤压与句号悬挂正确；关闭标点溢出、关闭禁则两段仍按默认排，左括号留在行尾，关闭自动调整的段仍加空；往返后标点挤压、关闭禁则与关闭自动加空三处设置丢失

**编辑操作**（界面判定 不可用）：关闭孤行控制、与下段同页等分页开关的段落与默认段落显示相同，Paragraph Settings、右键与菜单均无分页控制入口

**导出核对**（未体现）：标点挤压未变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 0）；中西文自动加空有切换 0 处（关→开仅在显式写出属性时计）（另有 2 处关→开但属性被省略，可能是导出丢了属性，不计）

*Univer 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C02/p13.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p13.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p13.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 不可用 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：标点挤压未生效（连续标点按全宽）、句号不悬挂行尾、关闭禁则的段落仍执行禁则、中西文与中文数字之间未自动加空；仅基本行首行尾禁则正确；往返后各段的溢出、禁则与自动加空设置丢失

**编辑操作**（界面判定 不可用）：功能区、段落面板与右键均无标点挤压或中西文自动加空的开关；导入后标点未压缩、中西文间也未加空，特性本身未显示

**导出核对**（未体现）：标点挤压未变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 0）；中西文自动加空有切换 0 处（关→开仅在显式写出属性时计）（另有 2 处关→开但属性被省略，可能是导出丢了属性，不计）

*JitWord 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p07.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p07.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-09-after.webp)

[← C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md) · [C02-10 大纲级别 →](https://quirekit.github.io/docx-bench/probes/C02-10/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
