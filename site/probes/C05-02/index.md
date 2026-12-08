# C05-02 页边距与装订线

> HTML: https://quirekit.github.io/docx-bench/probes/C05-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md

C05 页面与分节 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改页边距与装订线位置
- **测试文件**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C05-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 部分 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页边距与装订线一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C05/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页边距与 1 cm 左侧装订线均生效，正文宽度与换行和 Word 一致

**编辑操作**（界面判定 部分）：页面 → 页边距 → 自定义页边距可改上下左右并应用到当前节，但没有装订线及其位置的设置项

**导出核对**（部分）：边距变化 top,left；装订线宽 567→567，位置在上=False（装订线位置未改）

*QuireKit Classic 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C05/p04.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：页面 → 页边距 → 更多设置把本节上边距改 3 cm、左边距改 3.5 cm 生效；页边距对话框没有装订线选项，无法修改装订线位置（原 1 cm 装订线保留）

**导出核对**（部分）：边距变化 top,left；装订线宽 567→567，位置在上=False（装订线位置未改）

*WPS 网页版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C05/p04.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页边距与装订线一致

**编辑操作**（界面判定 可编辑）：布局 → 页边距 → 自定义页边距…把上边距改 3.5、左 3、装订线 1.2 厘米并设为靠上，导出 pgMar 与 settings 的 gutterAtTop 正确

**导出核对**（保留）：边距变化 top,left；装订线宽 567→680，位置在上=True

*MROffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C05/p04.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页边距与装订线一致（另有扩散的行号）

**编辑操作**（界面判定 可编辑）：Format → Page Style → Page：左边距改 3 cm、装订线改 1.5 cm 并把位置从 Left 改为 Top，版心随之移动

**导出核对**（保留）：边距变化 left；装订线宽 567→850，位置在上=True

*LibreOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p04.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页边距与装订线一致（标题段前略大；新材料裁到文字区，沿用原判）

**编辑操作**（界面判定 部分）：布局 → 页边距 → 自定义页边距：上边距改为 3 cm、装订线改为 1.5 cm，版心随之移动；页面设置对话框没有装订线位置（左/上）选项

**导出核对**（部分）：边距变化 top；装订线宽 567→850，位置在上=False（装订线位置未改）

*WordCraft 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p04.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：上下左右边距与 1 cm 左侧装订线一致，正文行宽与 Word 相同；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：布局 → 页边距 → 自定义页边距把上、左边距改为 3 厘米并只作用于本节；对话框只有上下左右与“普通/对称页边距”，没有装订线宽度与位置

**导出核对**（部分）：边距变化 top,left；装订线宽 567→567，位置在上=False（装订线位置未改）

*GenOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C05/p04.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页边距与装订线一致（行距偏紧；新材料裁到文字区，沿用原判）

*Euro-Office 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C05/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页边距与装订线一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：布局 → 页边距 → 自定义边距：左边距改为 90 磅、上边距改为 100 磅，装订线位置由左改为上

**导出核对**（保留）：边距变化 top,left；装订线宽 567→567，位置在上=True

*ONLYOFFICE 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p04.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页边距与装订线一致

**编辑操作**（界面判定 部分）：“文件 → Page setup”可改页边距（上 1.46→1.2 in、左 1.1→1.3 in），但没有装订线及其位置的设置

**导出核对**（部分）：边距变化 top,left；装订线宽 567→567，位置在上=False（装订线位置未改）

*docx-editor 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p04.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：上下右边距生效，但 1 cm 装订线未计入，正文从左 2.8 cm 起

**编辑操作**（界面判定 可编辑）：set /section[4] marginTop/marginLeft/marginGutter 改页边距与装订线宽度，set / gutterAtTop=true 把装订线位置改到上方

**导出核对**（保留）：边距变化 top,left；装订线宽 567→850，位置在上=True

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：新材料为完整页面：上下左右边距与 1 cm 左侧装订线与 Word 界面一致，正文行宽相同

**编辑操作**（界面判定 部分）：右键 Section Settings 把上边距改 120px、左边距改 113.4px 后版心随之变化，但面板无装订线设置

**导出核对**（部分）：边距变化 top,left；装订线宽 567→0，位置在上=False（装订线位置未改）

*Univer 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C05/p04.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：连续纸统一按 2.54 cm 边距排版，本节 3.7/2.6/2.8 cm 边距与 1 cm 装订线不显示；往返边距与装订线保留

**编辑操作**（界面判定 部分）：右侧“页面设置”对话框可改上/左边距（改为 3.0 cm 后版心随之变化），但没有装订线设置；且导出 DOCX 仍是原边距，改动未保留

**导出核对**（未体现）：边距与装订线都与原文件相同

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-02-after.webp)

[← C05-01 纸张与方向混排](https://quirekit.github.io/docx-bench/probes/C05-01/index.md) · [C05-03 分节符类型 →](https://quirekit.github.io/docx-bench/probes/C05-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
