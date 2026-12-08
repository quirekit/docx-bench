# C04-03 标题编号与标题样式关联

> HTML: https://quirekit.github.io/docx-bench/probes/C04-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md

C04 编号与列表 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 把一段正文改为标题 2，自动获得标题编号
- **测试文件**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C04-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 受损 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标题编号生效，但“第 1 章”中“第”与数字之间多出空隙；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C04/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“第1章 / 1.1”随标题样式生成，正文段不参与编号；二级标题按网格占两行导致段间距大于 Word（文档网格，见 C05-05），字体替换

**编辑操作**（界面判定 可编辑）：段落样式框把正文段落改为“标题 2”，自动获得 1.3 编号，后续标题不受影响

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C04/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；编号与样式关联正确；“第2章”被推到下一页（分页差异不计）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：开始 → 样式下拉把正文段改为标题 2，自动显示为 1.3，导出 pStyle 为标题 2 并经样式带编号；改后这组标题整体被推到下一页

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*WPS 网页版 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C04/p03.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C04/p04.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“第1章 / 1.1”随标题样式生成，正文段不参与编号；编号中“第”“章”中文未加粗

**编辑操作**（界面判定 可编辑）：功能区样式库的“标题 2”只套内置外观、不带编号；改从样式窗格“在文档中”套用 heading 2，新标题自动编号为 1.3

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：标题编号正确；界面中标题间距与 Word 一致

**编辑操作**（界面判定 可编辑）：Styles → Heading 2 把正文段改为标题 2，自动获得编号 1.3

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p03.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：标题间距较 Word 大（文档网格）

**编辑操作**（界面判定 可编辑）：开始 → 样式库把正文段改为“标题 2”，自动获得编号 1.3，导航窗格同步出现

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“第 1 章 / 1.1”随标题样式生成，正文段不参与编号；但“第”与数字之间多出空隙，标题中文未加粗；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：样式窗格应用“标题 2”后段落取得标题字体，但未获得样式关联的自动编号（应为 1.3）

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：标题编号正确，正文段不参与编号；但界面中标题 1“第1章 概述”中文为常规粗细，只有数字加粗（Word 黑体加粗）；标题 2 正常

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C04/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标题编号正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：开始 → 样式库选“标题 2”，该段自动获得 1.3 标题编号

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p03.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标题编号正确生成，但“第1章”编号未加粗

**编辑操作**（界面判定 部分）：用样式列表把正文段落改为 Heading 2，段首编号为“目标”

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标题编号正确生成，但编号未加粗、字体不同，编号后间隔变宽

**编辑操作**（界面判定 可编辑）：set 段落 style=2（标题 2），段落自动获得链接到标题样式的编号 1.3

**导出核对**（保留）：该段标题级别 2，编号 “%1.%2”

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C04/p03.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 受损）：正文段落套用 Heading 2 只得到标题间距，没有编号和标题字体，且前面的“1.2 目标”被重新编成“1.1”

**导出核对**（部分）：该段标题级别 2，编号 无（套了标题样式但没有编号）

*Univer 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C04/p03.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“第1章 / 1.1”随标题样式生成，正文段不参与编号；但标题 1“第1章 概述”整行中文未显示加粗（黑体常规粗细）；编号数字为细体（字体替换）

**编辑操作**（界面判定 部分）：“开始 → 段落类型下拉”可把正文段改为二级标题（导出 Heading2），但编辑器中该段既未获得“1.3”标题编号也未改成标题外观

**导出核对**（部分）：该段标题级别 2，编号 无（套了标题样式但没有编号）

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-03-after.webp)

[← C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md) · [C04-04 继续编号与重新开始 →](https://quirekit.github.io/docx-bench/probes/C04-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
