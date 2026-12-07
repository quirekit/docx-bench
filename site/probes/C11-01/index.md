# C11-01 脚注编号格式与每页重新编号

> HTML: https://quirekit.github.io/docx-bench/probes/C11-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C11-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md

C11 脚注与尾注 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 新增一个脚注，后续编号更新；修改脚注编号格式
- **测试文件**: [documents/probes/docx/C11-脚注与尾注.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C11-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | 部分 | 部分 | — |
| [MROffice](#mroffice) | 错误 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 部分 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 不可用 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C11/p01.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C11/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：带圈编号与每页重新编号正确，含脚注引用的行不再加高；往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：在引用后经“插入 → 注释 → 脚注”新增脚注并输入内容，再在“脚注和尾注”侧栏把编号格式改为 a, b, c 并应用，后续脚注重新编号。

**导出核对**（保留）：脚注引用 5→6；编号格式 decimalEnclosedCircleChinese→lowerLetter

*QuireKit Classic 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C11/p01.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C11/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：带圈数字编号与每页重新编号正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：在首个引用前插入脚注后后续编号顺延；脚注设置把编号格式改为 A,B,C，导出为 upperLetter 且保留每页重新编号

**导出核对**（保留）：脚注引用 5→6；编号格式 decimalEnclosedCircleChinese→upperLetter

*WPS 网页版 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C11/p01.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C11/p02.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：第二页未重新编号，显示④⑤；往返后脚注紧随正文排在页中，第二页仍为④⑤

**编辑操作**（界面判定 部分）：插入 → 脚注和尾注 → 脚注，新脚注编为 2，后续顺延为 3、4；工具 → 脚注和尾注设置改编号格式，界面显示 1, 2, 3，但导出为 decimalFullWidth（全角数字）；每页重新编号在打开时已变成按节（未编辑导出同样如此）

**导出核对**（保留）：脚注引用 5→6；编号格式 decimalEnclosedCircleChinese→decimalFullWidth

*LibreOffice 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p02.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：每页重新编号生效，但脚注编号显示为阿拉伯数字 1、2、3，未用带圈数字，脚注文字字号大于 Word；原样导出与原文件逐字节相同，【已编辑】只出现在首行标题末尾，其余未改

**编辑操作**（界面判定 部分）：拖选到“第二处引用”后用引用 → 插入脚注，页面上新脚注编号为 2、后续顺延；脚注和尾注设置把编号格式改为 a, b, c 并保持每页重新编号，导出 numFmt lowerLetter 正确；但导出里新脚注的引用指向空脚注（id 13），文字落在没有引用的 id 14，且格式列表没有原文的带圈数字

**导出核对**（部分）：脚注引用 5→6（有空脚注）；编号格式 decimalEnclosedCircleChinese→lowerLetter；新脚注为空

*MROffice 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C11/p01.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C11/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：带圈编号与每页重新编号正确，但正文与脚注区的编号未上标，按正文字号显示

**编辑操作**（界面判定 可编辑）：引用 → 插入脚注新增脚注后续编号顺延为 ③④；脚注和尾注对话框把编号格式改为 a, b, c 后全部脚注更新（列表没有带圈数字，原格式显示为空）

**导出核对**（保留）：脚注引用 5→6；编号格式 decimalEnclosedCircleChinese→lowerLetter

*WordCraft 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：每页重新编号生效，但脚注编号显示为阿拉伯数字 1、2、3，未用带圈数字；脚注区行距略大；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：引用 → 插入脚注 在原脚注前新增一条，后续编号顺延为 2、3、4；右键脚注 → 脚注和尾注选项 把编号格式改为 a, b, c 并应用；新脚注文字已保存但页底不显示

**导出核对**（保留）：脚注引用 5→6；编号格式 decimalEnclosedCircleChinese→lowerLetter

*GenOffice 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C11/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C11/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：脚注编号显示为阿拉伯数字 1、2、3，未用带圈数字（每页重新编号正确）；往返：标点压缩设置（compressPunctuation）丢失，长段落换行位置略变（不降级）

**内核抽样·edit**：与 ONLYOFFICE 一致：引用 → 脚注插入新脚注后编号顺延；笔记设置改为 i, ii, iii 并应用于整个文件后生效；但原带圈数字显示为 1、2、3，设置框格式栏显示为“15”

*Euro-Office 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C11/p01.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C11/p02.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/euro-office/C11/edit/C11-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：脚注编号显示为阿拉伯数字 1、2、3，未用带圈数字；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 部分）：引用 → 脚注 → 插入脚注可新增脚注，后续编号顺延；笔记设置把数字格式改为 i, ii, iii、每页重新编号后生效（“应用更改于”选“当前章节”时实际改到了文档最后一节，需选“整个文件”）。但原有带圈数字格式未显示（显示为 1、2、3），设置框格式栏显示为“15”、编号栏为“每节重编行号”，格式列表没有带圈数字，无法设回原格式

**导出核对**（保留）：脚注引用 5→6；编号格式 decimalEnclosedCircleChinese→lowerRoman

*ONLYOFFICE 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p01.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：在第二处引用后用“插入 → Insert Footnote”新增脚注，后续脚注依次改为③④；脚注区“Options → Footnote & Endnote Properties”把编号格式改为 I, II, III后脚注编号随之改变

**导出核对**（保留）：脚注引用 5→6；编号格式 decimalEnclosedCircleChinese→upperRoman

*docx-editor 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p01.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：预览中同一组脚注重复出现十余次，编号为阿拉伯数字且不按页重新编号（第二页为 4、5）；预览共 47 页，多为空白页；往返原样保存，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：add --type footnote 新增脚注（引用标记加在段末），set /section[1] footnotePr.numFmt=lowerRoman 修改脚注编号格式（自家 HTML 预览不按编号格式显示，已在导出 XML 核对 w:numFmt=lowerRoman）

**导出核对**（保留）：脚注引用 5→6；编号格式 decimalEnclosedCircleChinese→lowerRoman

*OfficeCLI 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C11/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C11/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：脚注编号显示为阿拉伯数字 1、2、3（应为带圈数字①②③），每页重新编号正确；共 7 页（Word 9 页）；往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 不可用）：脚注编号显示为 1、2、3 而非 ①②③，插入菜单与右键均无插入或编辑脚注的入口

**导出核对**（未体现）：脚注引用 5→5；编号格式 decimalEnclosedCircleChinese→decimalEnclosedCircleChinese

*Univer 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C11/p01.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C11/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：Word 视图为一整张连续纸不分页（不降级）；正文中脚注引用标记与页底脚注全部不显示；导出中脚注引用与脚注内容全部丢失（footnotes.xml 只剩分隔线）；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致

**编辑操作**（界面判定 不可用）：导入后脚注引用与脚注内容全部丢失，界面（插入、审阅等选项卡）也没有插入脚注或设置编号格式的入口；导出无 footnoteReference

**导出核对**（未体现）：脚注引用 5→0；编号格式 decimalEnclosedCircleChinese→decimalEnclosedCircleChinese

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C11/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-01-after.webp)

[← C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) · [C11-02 跨页续排的长脚注 →](https://quirekit.github.io/docx-bench/probes/C11-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
