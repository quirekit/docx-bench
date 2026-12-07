# C11-03 尾注位置

> HTML: https://quirekit.github.io/docx-bench/probes/C11-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C11-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md

C11 脚注与尾注 · 常用

- **显示看什么**: 节末与文档末
- **编辑操作**: 新增一个尾注，修改尾注位置为节末
- **测试文件**: [documents/probes/docx/C11-脚注与尾注.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C11-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 部分 | — |
| [MROffice](#mroffice) | 错误 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C11/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C11/p08.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C11/p09.webp)
- ![WPS 桌面版 p10](https://quirekit.github.io/docx-bench/img/wps/C11/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：节末尾注 i、ii 与文末尾注 iii 位置正确，新节另起一页，尾注引用行行高正常

**编辑操作**（界面判定 可编辑）：经“插入 → 注释 → 尾注”新增尾注，并在“脚注和尾注”侧栏把尾注位置改为“节的结尾”并应用，文档设置随之更新。

**导出核对**（保留）：尾注引用 2→3；位置 sectEnd→sectEnd

*QuireKit Classic 显示 (p06, p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C11/p06.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C11/p09.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：尾注紧随本节末尾，小写罗马数字编号正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：插入→脚注尾注下拉→插入尾注新增第 iii 条并导出保留，但尾注设置对话框只有编号格式、编号方式和应用范围，没有位置（节末/文档末）选项

**导出核对**（保留）：尾注引用 2→3；位置 sectEnd→sectEnd

*WPS 网页版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C11/p05.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：往返后节末尾注 i、ii 被移到文档末尾

**编辑操作**（界面判定 可编辑）：插入尾注“新增尾注”编为 iii，排在本节末尾；格式 → 分区 → 选项 → 脚注/尾注中有“在区段末尾收集”开关，本节已勾选

**导出核对**（保留）：尾注引用 2→3；位置 sectEnd→sectEnd

*LibreOffice 显示 (p06-p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p06.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p08.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p09.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p06.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：节末尾注 i、ii 未出现在本节末尾（p06 无尾注），与 iii 一起排到全文末尾

**编辑操作**（界面判定 部分）：引用 → 插入尾注能在正文插入新的尾注引用，但光标不进入尾注区，随后输入的文字落在正文里，导出的新尾注内容为空；脚注和尾注设置对话框可把尾注位置在“节的结尾/文档结尾”之间切换，改为文档结尾后导出 endnotePr pos 为 docEnd

**导出核对**（部分）：尾注引用 2→3（有空尾注）；位置 sectEnd→docEnd；位置不是节末；新尾注为空

*MROffice 显示 (p06, p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C11/p09.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：引用 → 插入尾注新增尾注（nen），后续编号顺延为 iii、iv；脚注和尾注对话框把尾注位置从节的结尾改为文档结尾，本节尾注随即移到全文末

**导出核对**（部分）：尾注引用 2→3；位置 sectEnd→docEnd；位置不是节末

*WordCraft 显示 (p06-p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p06.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p08.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p09.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：节末尾注 i、ii 位置正确；文末尾注 iii 画在最后一页正文上方的页边距区域（带分隔线、无衬线字体），排在正文之前而不是正文之后；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：插入 → 脚注…：选“尾注”、位置选“节的结尾”后插入，弹框输入尾注文字；新尾注编号 iii，显示在本节末尾两条尾注之后；导出 endnote 4 与 sectEnd 设置均正确

**导出核对**（保留）：尾注引用 2→3；位置 sectEnd→sectEnd

*GenOffice 显示 (p06, p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C11/p09.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：节末尾注 i、ii 与文档末尾注 iii 位置正确，但本探针前多出一页空白（p07）；往返：标点压缩设置（compressPunctuation）丢失，长段落换行位置略变（不降级）

*Euro-Office 显示 (p08-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C11/p08.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C11/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C11/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：尾注位置正确，但本探针前多出一页空白；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：引用 → 脚注下拉 → 插入尾注新增一条尾注；笔记设置选尾注，位置改为“文档结束”后尾注移到全文末尾，再改回“章节末尾”，尾注回到本节末尾

**导出核对**（保留）：尾注引用 2→3；位置 sectEnd→sectEnd

*ONLYOFFICE 显示 (p07-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p07.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p08.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p10.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：用“插入 → Insert Endnote”新增尾注成功；尾注区“Options → Footnote & Endnote Properties”把尾注位置改为文档末后尾注移出本节，再改回节末后尾注回到本节末尾

**导出核对**（保留）：尾注引用 2→3；位置 sectEnd→sectEnd

*docx-editor 显示 (p06, p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p06.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p09.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：节末尾注 i、ii 没有排在本节末尾，与尾注 iii 一起堆到文档最后

**编辑操作**（界面判定 部分）：add --type endnote 在段末新增尾注；尾注位置只能 set /section[3] endnotePr.pos=sectEnd 写到节属性，Word 读取的文档级尾注位置（settings）没有对应属性，只能 raw-set

**导出核对**（保留）：尾注引用 2→3；位置 sectEnd→sectEnd

*OfficeCLI 显示 (p25, p47)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![OfficeCLI p25](https://quirekit.github.io/docx-bench/img/officecli/C11/p25.webp)
- ![OfficeCLI p47](https://quirekit.github.io/docx-bench/img/officecli/C11/p47.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：节末尾注 i、ii 与文末尾注 iii 位置正确，新节另起一页

**编辑操作**（界面判定 仅保留）：尾注能显示并保留，但 Insert 选项卡与右键均无插入尾注或尾注位置设置入口

**导出核对**（未体现）：尾注引用 2→2；位置 sectEnd→sectEnd

*Univer 显示 (p05, p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C11/p05.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C11/p07.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：节末尾注 i、ii 与文末尾注 iii 及其引用标记都不显示；导出不含 endnotes.xml，尾注全部丢失

**编辑操作**（界面判定 不可用）：节末尾注与文末尾注都不显示，也没有插入尾注或设置尾注位置的入口

**导出核对**（未体现）：尾注引用 2→0；位置 sectEnd→docEnd；位置不是节末

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p03.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-03-after.webp)

[← C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) · [C11-04 脚注分隔线与续接分隔线 →](https://quirekit.github.io/docx-bench/probes/C11-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
