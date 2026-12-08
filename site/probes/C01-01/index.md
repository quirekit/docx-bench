# C01-01 中西文分设字体

> HTML: https://quirekit.github.io/docx-bench/probes/C01-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md

C01 字符格式 · 常用

- **显示看什么**: 同一段中文用宋体、英文用 Times New Roman
- **编辑操作**: 把一处中文改为黑体、英文改为 Arial
- **测试文件**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C01-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 可编辑 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中宋体/黑体/仿宋/楷体与 Times/Arial/Courier New/Georgia 均分别正确（字形统一只出现在 PDF）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C01/p01.webp)

*WPS 桌面版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-01-after.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：中西文字体分设正确；字体替换：楷体由 LXGW WenKai 代替；“仿宋+Courier New”一行上方行距略大；编辑导出仅在本探针标题末尾出现【已编辑】

**编辑操作**（界面判定 部分）：开始 → 格式设置 → 文本 可分设中文/西文字体：中文改为“Noto 黑体”（字体列表里没有“黑体”），西文 Arial 不在可选字体中，字体中心添加 Arimo 也失败，西文未能改

**导出核对**（部分）：汉字字体 Noto Sans SC，英文字体 Times New Roman（汉字改成了非黑体）

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C01/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中西文字体分设正确（宋体、黑体、仿宋、楷体与对应英文字体都区分开）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：选中中文后在开始 → 字体框选黑体、选中英文选 Arial，导出中文 run 为黑体、英文 run 为 Arial

**导出核对**（保留）：汉字字体 黑体，英文字体 Arial

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C01/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：字体替换：楷体中文回退为黑体类字形，该行逗号句号字形不同；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 可编辑）：开始 → 字体组右下角“字体高级设置”对话框里西文字体选 Arial、中文字体选黑体，导出 run 的 ascii/hAnsi 为 Arial、eastAsia 为黑体

**导出核对**（保留）：汉字字体 SimHei，英文字体 Arial

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C01/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：中西文字体分设正确；字体替换：黑体回退为另一种无衬线字形（MiSans），英文字体正确

**编辑操作**（界面判定 可编辑）：Format → Character：选中整行，西文字体改 Arial、亚洲文字字体改黑体，界面即时生效

**导出核对**（保留）：汉字字体 黑体，英文字体 Arial

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：中西文字体分设正确；字体替换：楷体中文显示为黑体类字形

**编辑操作**（界面判定 可编辑）：开始 → 字体框：选中中文改黑体、英文改 Arial 均即时生效

**导出核对**（保留）：汉字字体 Heiti TC/宋体，英文字体 Arial

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：中西文字体分设正确；字体替换：黑体中文由较细的无衬线字形代替；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：开始 → 字体下拉：选中第一行中文改为黑体，再选中英文改为 Arial，两者分别生效

**导出核对**（部分）：汉字字体 宋体，英文字体 Arial（英文已改 Arial）

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C01/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：字体替换：黑体、仿宋、楷体中文回退为同一字形，英文字体正确；行距较 Word 紧（未按文档网格，不计入本项）

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C01/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：字体替换：黑体、楷体中文回退为同一字形，英文字体正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：开始 → 字体框：把第一行中文改为黑体、英文改为 Arial，各自生效

**导出核对**（保留）：汉字字体 黑体，英文字体 Arial

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：字体替换：楷体中文回退为黑体类字形，Courier New 英文偏粗；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 可编辑）：选中首行中文改为黑体、英文改为 Arial，入口为工具栏字体列表（可搜索）

**导出核对**（保留）：汉字字体 黑体，英文字体 Arial

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：字体替换：仿宋、楷体中文都回退为黑体类字形，中文标点按半宽排；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 可编辑）：set 段内 run 的 font.ea=黑体、font.latin=Arial，中西文字体分别改好

**导出核对**（保留）：汉字字体 黑体，英文字体 Arial

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C01/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：字体替换：楷体中文回退为黑体类字形；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 部分）：开始选项卡字体框分别改中文与英文字体，英文改 Arial 成功，但字体列表只有系统字体、无“黑体”，输入黑体只匹配到“冬青黑体简体中文”，中文字体无法改成目标字体

**导出核对**（保留）：汉字字体 冬青黑体简体中文，英文字体 Arial

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C01/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：中西文字体分设正确；产品 Word 视图为不分页的连续纸（切片不对应真实页），导出丢失各探针标题的段前分页，Word 打开后全文连排；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 可编辑）：选中中文段经“开始 → 字体”列表改黑体、英文段改 Arial，界面与导出（eastAsia=黑体、ascii=Arial）均正确

**导出核对**（保留）：汉字字体 黑体，英文字体 Arial

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C01/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-01-after.webp)

[C01-02 字号与中文字号名 →](https://quirekit.github.io/docx-bench/probes/C01-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
