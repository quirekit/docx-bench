# C02-03 行距

> HTML: https://quirekit.github.io/docx-bench/probes/C02-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md

C02 段落 · 常用

- **显示看什么**: 单倍、1.5 倍、多倍、最小值、固定值 28 磅
- **编辑操作**: 把 1.5 倍行距改为固定值 20 磅，把最小值行距改为 2 倍
- **测试文件**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C02-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 可编辑 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中单倍、1.5 倍、多倍 2.5、最小值与固定值行距均正确（单倍占两格、1.5 倍同单倍只出现在 PDF）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C02/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：单倍、1.5 倍、2.5 倍、最小值 20 磅与固定值 28 磅行距均与 Word 一致

**编辑操作**（界面判定 可编辑）：格式设置 → 段落 → 行距类型：1.5 倍改为固定值 20 磅，最小值改为多倍 2 倍

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C02/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五种行距与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：段落面板行距：1.5 倍段改固定值 20 磅、最小值段改 2 倍行距，导出均正确；固定值数值第一次输入未生效，重选后输入才保存

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*WPS 网页版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C02/p03.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：往返后断行略有变化，行距不变

**编辑操作**（界面判定 可编辑）：Format → Paragraph → Line Spacing：1.5 倍段改为 Fixed 20 磅，最小值段改为 Double，界面即时重排

**导出核对**（部分）：原1.5倍行 exact 400（要 exact 400），原最小值行 atLeast 400（要 auto 480）

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p03.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：段落对话框把行距改为固定值 20 磅（导出 line 400 exact），另一段改为双倍行距（line 480 auto）

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C02/p03.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：段落对话框 → 行距：1.5 倍改为固定值 20 磅、最小值改为双倍，显示随之变化

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：单倍、1.5 倍、多倍 2.5、最小值 20 磅与固定值 28 磅行距均与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：格式 → 段落 → 行距：1.5 倍改为固定值 20 磅、最小值改为 2 倍行距，均生效（确定后视图会跳到别处，需手动滚回）

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C02/p03.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：最小值与固定值正确，但单倍与多倍行距未按文档网格（15.6 磅）取基准：单倍约 14 磅、2.5 倍约 34 磅（Word 约 15.6 磅、39 磅）

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C02/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各类行距生效，但未按文档网格（15.6 磅）取基准，单倍与多倍行距都比 Word 小（2.5 倍约 34 磅，Word 约 39 磅）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键 → 段落高级设置 → 缩进和间距 → 行间距：1.5 倍段改为固定值 20 磅，最小值段改为多倍 2（开始 → 行距下拉也可设）

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p03.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：在段落对话框把 1.5 倍行距改为固定值 20 磅、把最小值行距改为 2 倍（回读：Exactly 20；Multiple 2）

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：1.5 倍、2.5 倍、最小值与固定值正确；单倍行距约 13 磅，未按文档网格取 15.6 磅

**编辑操作**（界面判定 可编辑）：set 段落 lineSpacing=20pt lineRule=exact（1.5 倍→固定值 20 磅），lineSpacing=2x lineRule=auto（最小值→2 倍）

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C02/p03.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：右键 Paragraph Settings 的 Line Space 改为 Exactly 26.67px 与 Multi 2，导出为固定值 401 与 2 倍行距

**导出核对**（保留）：原1.5倍行 exact 401（要 exact 400），原最小值行 auto 480（要 auto 480）

*Univer 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C02/p03.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：单倍、1.5 倍、2.5 倍与固定值 28 磅正确，最小值 20 磅显示约 32 磅（Word 20 磅）

**编辑操作**（界面判定 可编辑）：“开始 → 行距”下拉：1.5 倍段改固定值 20 pt、最小值段改 2 倍，显示与导出（exact 400 / auto 480）正确

**导出核对**（保留）：原1.5倍行 exact 400（要 exact 400），原最小值行 auto 480（要 auto 480）

*JitWord 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-03-after.webp)

[← C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md) · [C02-04 段前段后 →](https://quirekit.github.io/docx-bench/probes/C02-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
