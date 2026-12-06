# C06-04 页码格式与重新起始

> HTML: https://quirekit.github.io/docx-bench/probes/C06-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md

C06 页眉页脚与页码 · 常用

- **显示看什么**: 罗马数字前言、正文从 1 开始、- 1 - 样式
- **编辑操作**: 把页码格式从罗马数字改为阿拉伯数字，修改起始页码
- **测试文件**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 参考渲染*

- ![Word 参考 p07](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![Word 参考 p08](https://quirekit.github.io/docx-bench/img/word/C06/p08.webp)
- ![Word 参考 p09](https://quirekit.github.io/docx-bench/img/word/C06/p09.webp)
- ![Word 参考 p10](https://quirekit.github.io/docx-bench/img/word/C06/p10.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 仅保留 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 受损 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 受损 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页码格式与重新起始正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C06/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C06/p08.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C06/p09.webp)
- ![WPS 桌面版 p10](https://quirekit.github.io/docx-bench/img/wps/C06/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：前言 I、II，正文 - 1 -、- 2 -

**编辑操作**（界面判定 仅保留）：页码显示正确，但“页面 → 页码”中修改编号格式与起始页码不生效，位置选项均不可用。

**导出核对**（未体现）：前言节格式 upperRoman→upperRoman，起始页码 [1, 1]→[1, 1]

*QuireKit Classic 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C06/p07.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C06/p08.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C06/p09.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C06/p10.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 受损）：页码对话框可把本节改成 1,2,3 并从 3 起，但“本节”应用后下一节的“从 1 重新开始”被清掉（正文变成 5、6），页脚还被转成文本框；需对下一节再设一次并删掉误插到页眉的页码

**导出核对**（保留）：前言节格式 upperRoman→decimal，起始页码 [1, 1]→[3, 1]

*WPS 网页版 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C06/p07.webp)
- ![WPS 网页版 p08](https://quirekit.github.io/docx-bench/img/kdocs/C06/p08.webp)
- ![WPS 网页版 p09](https://quirekit.github.io/docx-bench/img/kdocs/C06/p09.webp)
- ![WPS 网页版 p10](https://quirekit.github.io/docx-bench/img/kdocs/C06/p10.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页码格式与重新起始正确；往返后前言第 2 页正文被分散对齐，页码不变

**编辑操作**（界面判定 可编辑）：Format → Page Style → Page 把页码格式由 I, II, III 改为 1, 2, 3；Format → Paragraph → Text Flow 把节首段起始页码改为 3，页脚显示 3

**导出核对**（保留）：前言节格式 upperRoman→decimal，起始页码 [1, 1]→[3, 1]

*LibreOffice 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p08.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p09.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p10.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：前言页脚 I、II，正文从“- 1 -”重新开始

**编辑操作**（界面判定 受损）：在第一节页脚用页眉和页脚 → 页码 → 设置页码格式…把编号格式从 I, II, III 改为 1, 2, 3、起始编号设为 5，对话框可完成；但改完后文档保存失败（sectionStoryGraph 无效），单独做这一项也无法导出

**导出核对**（无法判定）：没有 edit/export-ops.docx

*MROffice 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C06/p07.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C06/p08.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C06/p09.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C06/p10.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：罗马数字前言、正文从 1 开始的“- 1 -”样式正确

**编辑操作**（界面判定 可编辑）：插入 → 页码 → 设置页码格式：罗马数字改为 1, 2, 3，起始编号改为 3，页脚即显示 3

**导出核对**（保留）：前言节格式 upperRoman→decimal，起始页码 [1, 1]→[3, 1]

*WordCraft 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p08.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p09.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p10.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：前言 I、II，正文 - 1 -、- 2 - 正确；但“前言第”“正文第”被留在上一页末尾，下一页正文从“2 页：…”开始（第 7、9 页为短页，页脚紧随正文）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：页眉和页脚 → 页码 → 设置页码格式：编号格式由 I, II, III 改为 1, 2, 3、起始页码改为 3，导出为 pgNumType start=3（原罗马页码在普通视图显示为 1）

**导出核对**（保留）：前言节格式 upperRoman→decimal，起始页码 [1, 1]→[3, 1]

*GenOffice 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C06/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C06/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C06/p10.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：罗马数字前言与“- 1 -”样式、正文重新起始正确

*Euro-Office 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C06/p07.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C06/p08.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C06/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C06/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：罗马数字与“- 1 -”样式、重新起始正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：页眉和页脚 → 页码 → 页面编号：前言节数字格式由 I, II 改为 1, 2，开始于改为 5，页脚显示 5、6

**导出核对**（保留）：前言节格式 upperRoman→decimal，起始页码 [1, 1]→[5, 1]

*ONLYOFFICE 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p07.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p08.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p10.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：罗马数字与“- 1 -”样式、重新起始正确

**编辑操作**（界面判定 仅保留）：页眉页脚“Options”只有插入页码/总页数/本节页数、首页不同、奇偶页不同、链接到前一节与页眉页脚距离，没有页码格式与起始页码设置

**导出核对**（未体现）：前言节格式 upperRoman→upperRoman，起始页码 [1, 1]→[1, 1]

*docx-editor 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p07.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p08.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p09.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p10.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：前言页码显示为 9、10、11 而非 I、II，正文显示“- 12 -”“- 13 -”，罗马数字与重新起始均失效

**编辑操作**（界面判定 可编辑）：set /section[5] pageNumFmt=decimal 把罗马数字页码改为阿拉伯数字，set /section[6] pageStart=5 修改起始页码

**导出核对**（保留）：前言节格式 upperRoman→decimal，起始页码 [1, 1]→[1, 5]

*OfficeCLI 显示 (p09-p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C06/p09.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C06/p10.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C06/p11.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C06/p12.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：罗马数字与“- 1 -”样式、重新起始正确

**编辑操作**（界面判定 部分）：右键 Section Settings 把起始页码改为 3 生效，但页眉页脚选项卡的 Page number 下拉只有当前页/总页数/更新域，无页码格式

**导出核对**（部分）：前言节格式 upperRoman→upperRoman，起始页码 [1, 1]→[3, 1]

*Univer 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C06/p07.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C06/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C06/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C06/p10.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：罗马数字前言页码与“- 1 -”样式页码都不显示；往返保留

**编辑操作**（界面判定 不可用）：连续视图不分页、不显示页码；“插入”没有页码入口，页脚编辑提示“页码域不可编辑”，无法改页码格式或起始页码

**导出核对**（未体现）：前言节格式 upperRoman→upperRoman，起始页码 [1, 1]→[1, 1]

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-04-after.webp)

[← C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md) · [C06-05 第 X 页共 Y 页 →](https://quirekit.github.io/docx-bench/probes/C06-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
