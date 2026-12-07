# C05-05 文档网格

> HTML: https://quirekit.github.io/docx-bench/probes/C05-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md

C05 页面与分节 · 常用

- **显示看什么**: 每行 28 字、每页 22 行
- **编辑操作**: 把每行字数改为 30、每页行数改为 24
- **测试文件**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C05-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 缺失 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 缺失 | 不可用 | 丢失 | 丢失 |
| [docx-editor](#docx-editor) | 偏差 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 缺失 | 不可用 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 不可用 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 仅保留 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网格与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WPS 桌面版 p11](https://quirekit.github.io/docx-bench/img/wps/C05/p11.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：每行 28 字、每页 22 行网格与 Word 一致

**编辑操作**（界面判定 可编辑）：页面 → 文档网格：每行字数改为 30、每页行数改为 24 后应用

**导出核对**（保留）：换算为每行 30 字、每页 24 行

*QuireKit Classic 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C05/p10.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：页边距、纸张与页面设置“更多设置”均无文档网格入口，无法修改，导出 docGrid 保留

**导出核对**（未体现）：换算为每行 28 字、每页 22 行，与原文件相同

*WPS 网页版 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WPS 网页版 p11](https://quirekit.github.io/docx-bench/img/kdocs/C05/p11.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：汉字按 28 字/22 行网格排版，但西文数字未落入字符网格（“28字”“22行”挤在一起）；另有扩散的行号

**编辑操作**（界面判定 可编辑）：Format → Page Style → Text Grid 把每页行数改为 24、每行字数改为 30，版面随之重排

**导出核对**（保留）：换算为每行 30 字、每页 24 行

*LibreOffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p09.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：每行 28 字字符网格正确，但行网格未生效，行距约为 Word 的一半，每页远不止 22 行

**编辑操作**（界面判定 可编辑）：页面设置对话框“文档网格”页把每行字数、每页行数改为 30、24，导出 linePitch 531、charSpace 17367

**导出核对**（保留）：换算为每行 30 字、每页 24 行

*MROffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：汉字按 28 字/22 行网格排版，但西文数字未落入字符网格（标题“C05-05”、“28字”“22行”挤在一起）

**编辑操作**（界面判定 可编辑）：页面设置 → 文档网格（行和字符）：每行字数改为 30、每页行数改为 24，字距与行距随之重排

**导出核对**（保留）：换算为每行 30 字、每页 24 行

*WordCraft 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p10.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：每行 28 字网格与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：格式 → 文档… → 文档网格：把每行字数改为 30、每页行数改为 24，版面随之重排，导出 docGrid linePitch 由 579 变为 531

**导出核对**（保留）：换算为每行 30 字、每页 24 行

*GenOffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C05/p10.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：文档网格未生效：字距与行距按普通排版，字符未按每行 28 字、每页 22 行均分

*Euro-Office 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C05/p09.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：文档网格未生效：字距与行距均按普通排版，每行远超 28 字；往返：文档网格（每行 28 字、每页 22 行）丢失

**编辑操作**（界面判定 不可用）：文档网格未显示；布局 → 边距 → 自定义边距等页面设置中没有文档网格（每行字数、每页行数）设置，无从修改

**导出核对**（未体现）：导出的节没有 docGrid

*ONLYOFFICE 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p09.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p10.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p10.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：每页行数与行距接近 Word，但字符网格未生效，每行 28 字挤在版心左侧约七成宽度内

**编辑操作**（界面判定 仅保留）：“文件 → Page setup”只有纸张、方向、页边距，没有文档网格（每行字数、每页行数）设置

**导出核对**（未体现）：换算为每行 28 字、每页 22 行，与原文件相同

*docx-editor 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p10.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：文档网格未生效：行距收紧、字距按普通排版

**编辑操作**（界面判定 不可用）：自家 HTML 预览不显示文档网格（显示维度为缺失），打开确认后未做修改；节上也没有每行字数、每页行数属性，只有文档级 docGrid.linePitch/charSpace

**导出核对**（未体现）：换算为每行 28 字、每页 22 行，与原文件相同

*OfficeCLI 显示 (p15)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C05/p15.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：文档网格按每行一字排版，标题与正文竖成一列，网格页从 1 页扩成约 24 页

**编辑操作**（界面判定 不可用）：文档网格节被排成每行一字，节设置只有栏、页面尺寸、方向、边距与起始页码，无每行字数、每页行数

**导出核对**（未体现）：换算为每行 28 字、每页 22 行，与原文件相同

*Univer 显示 (p10-p33)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C05/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C05/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C05/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C05/p13.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网格行距约 29 磅与 Word 一致，但字符网格未生效，每行 28 字挤在版心左侧约三分之二宽度内；版心边距也未按本节设置；往返网格保留

**编辑操作**（界面判定 仅保留）：网格行距显示正确但字符网格未生效；右侧“页面设置”只有方向、纸张与页边距，没有文档网格，无法改每行字数与每页行数

**导出核对**（未体现）：换算为每行 28 字、每页 22 行，与原文件相同

*JitWord 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C05/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-05-after.webp)

[← C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md) · [C05-06 页面边框 →](https://quirekit.github.io/docx-bench/probes/C05-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
