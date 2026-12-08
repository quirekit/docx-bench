# C02-04 段前段后

> HTML: https://quirekit.github.io/docx-bench/probes/C02-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md

C02 段落 · 常用

- **显示看什么**: 以磅和以行为单位，段后与下段段前的合并
- **编辑操作**: 把段前 1 行改为 12 磅，修改段后
- **测试文件**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C02-04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段间距与合并正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C02/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：格式设置 → 段落 → 间距：段前单位改为磅并填 12，段后改为 1 行

**导出核对**（保留）：段前 before=240 beforeLines=0（要 240、无行单位）；段后 after=0 afterLines=100（原 156/50）

*QuireKit Classic 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C02/p04.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：段落面板把段前单位改为磅并输入 12，段后改为 1 行，导出 before=240、afterLines=100

**导出核对**（保留）：段前 before=240 beforeLines=None（要 240、无行单位）；段后 after=313 afterLines=100（原 156/50）

*WPS 网页版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C02/p04.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：段落对话框段前改 12 磅、段后改 18 磅，导出 before 240、after 360；对话框只提供磅单位，“1 行”显示为 16 磅

**导出核对**（保留）：段前 before=240 beforeLines=None（要 240、无行单位）；段后 after=360 afterLines=None（原 156/50）

*MROffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C02/p04.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：Format → Paragraph → Spacing：输入 12 pt、6 pt 后对话框按“行”单位折算显示（0.77/0.38 行），导出为 before=240、after=119，值正确

**导出核对**（保留）：段前 before=240 beforeLines=None（要 240、无行单位）；段后 after=119 afterLines=None（原 156/50）

*LibreOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p04.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：段落对话框：段前 1 行（显示为 15.6 磅）改为 12 磅、段后改为 3 磅，排版随之变化；间距只能按磅输入

**导出核对**（保留）：段前 before=240 beforeLines=None（要 240、无行单位）；段后 after=60 afterLines=None（原 156/50）

*WordCraft 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p04.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段间距与段后/段前合并正确；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：格式 → 段落：段前由 1 行（显示为 16 pt）改为 12 磅、段后改为 18 磅，均生效；对话框只提供 pt 单位，不能按“行”设置

**导出核对**（保留）：段前 before=240 beforeLines=None（要 240、无行单位）；段后 after=360 afterLines=None（原 156/50）

*GenOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C02/p04.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：段间距与合并正确；以行为单位的段前段后与行高均较 Word 小（文档网格）

*Euro-Office 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C02/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段间距与合并正确；行高较 Word 小；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键 → 段落高级设置 → 缩进和间距：段前 1 行改为 12 磅，段后 0.5 行改为 18 磅；间距只能按长度输入，没有“行”单位

**导出核对**（保留）：段前 before=240 beforeLines=None（要 240、无行单位）；段后 after=360 afterLines=None（原 156/50）

*ONLYOFFICE 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p04.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：在段落对话框把“段前 1 行”段改为段前 12 磅、段后 18 磅；间距只能以磅设置，原“行”单位显示为 15.6/7.8 磅（回读 12/18）

**导出核对**（保留）：段前 before=240 beforeLines=None（要 240、无行单位）；段后 after=360 afterLines=None（原 156/50）

*docx-editor 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p04.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：上段段后 24 磅与下段段前 12 磅未合并而是相加（间距约 52 磅，Word 约 39 磅）；段后 12 磅的段间距也偏大

**编辑操作**（界面判定 部分）：set 段落 spaceBefore=12pt、spaceAfter=10pt 被原有以行为单位的值覆盖不生效；没有清除 beforeLines/afterLines 的命令，只能 set spaceBeforeLines/spaceAfterLines=0，自家预览随之按段前段后 0 排

**导出核对**（保留）：段前 before=240 beforeLines=0（要 240、无行单位）；段后 after=200 afterLines=0（原 156/50）

*OfficeCLI 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C02/p04.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：以磅为单位的段间距与合并正确；以行为单位的段前 1 行、段后 0.5 行比 Word 小约 3～4 磅

**编辑操作**（界面判定 可编辑）：右键 Paragraph Settings 把段前改 16px、段后改 12px，导出 240/180 twips；原“段前 1 行”按行单位在面板里显示为 0

**导出核对**（保留）：段前 before=240 beforeLines=0（要 240、无行单位）；段后 after=180 afterLines=0（原 156/50）

*Univer 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C02/p04.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：磅与行单位的段前段后正确，但“不在相同样式的段落间增加间距”未生效，三段相同样式段落仍各隔 12 磅；往返后该设置丢失

**编辑操作**（界面判定 部分）：“开始 → 段前距/段后距 → 自定义”把段前改 12 pt、段后改 6 pt，编辑器显示正确；但导出写成段前段后均为 0

**导出核对**（部分）：段前 before=0 beforeLines=None（要 240、无行单位）；段后 after=0 afterLines=None（原 156/50）

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-04-after.webp)

[← C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md) · [C02-05 制表位 →](https://quirekit.github.io/docx-bench/probes/C02-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
