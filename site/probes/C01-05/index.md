# C01-05 上标与下标、位置提升降低

> HTML: https://quirekit.github.io/docx-bench/probes/C01-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md

C01 字符格式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 把一处上标改为下标，再把位置提升 3 磅
- **测试文件**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C01-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 部分 | 部分 | 部分 |
| [JitWord](#jitword) | 正确 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C01/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：格式设置 → 文本 → 下标把 m2 的上标改为下标；位置框输入 3 磅把降低文字改为提升 3 磅

**导出核对**（部分）：上标 1→0、下标 1→2；新增提升 3 磅的文字：无

*QuireKit Classic 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C01/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：右侧文本面板下标按钮把 m² 的上标改为下标；文本面板与开始选项卡都没有字符位置（提升/降低）设置，无法提升 3 磅；已有提升降低保留

**导出核对**（部分）：上标 1→0、下标 1→2；新增提升 3 磅的文字：无

*WPS 网页版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C01/p05.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：选中 m² 的 2 点开始 → 下标按钮生效；“降低”在字体对话框高级页把位置改为提升 3 磅，导出 position 为 6

**导出核对**（保留）：上标 1→0、下标 1→2；新增提升 3 磅的文字：降低

*MROffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C01/p05.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：中西文之间多出空隙

**编辑操作**（界面判定 可编辑）：Format → Character → Position：上标改下标；提升位置按字号百分比输入 29%%，导出为 position 6 半磅即 3 磅

**导出核对**（保留）：上标 1→0、下标 1→2；新增提升 3 磅的文字：：降

*LibreOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p05.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 部分）：开始 → 下标按钮把 m² 的上标改为下标成功；字体对话框（⌘D）只有字间距，没有位置提升/降低，提升 3 磅做不到

**导出核对**（部分）：上标 1→1、下标 1→2；新增提升 3 磅的文字：无（下标加在了别处，上标仍在）

*WordCraft 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p05.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：开始 → 下标按钮把 m² 的上标改为下标；格式 → 字体 → 高级 → 位置“提升 3 磅”，均生效

**导出核对**（保留）：上标 1→0、下标 1→2；新增提升 3 磅的文字：2

*GenOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C01/p05.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C01/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：开始 → 下标按钮把“m2”的上标改为下标；右键 → 段落高级设置 → 字体 → 位置设为 3 磅

**导出核对**（保留）：上标 1→0、下标 1→2；新增提升 3 磅的文字：2

*ONLYOFFICE 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p05.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 部分）：把 m² 的上标经“更多 → Subscript”改为下标；没有字符位置提升/降低的入口

**导出核对**（部分）：上标 1→0、下标 1→2；新增提升 3 磅的文字：无

*docx-editor 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：set run vertAlign=subscript 把 m² 的上标改为下标，再 set position=3pt 把“水分子”提升 3 磅

**导出核对**（保留）：上标 1→0、下标 1→2；新增提升 3 磅的文字：水分子

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C01/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：上下标正确，提升 3 磅与降低 3 磅未生效，按基线显示；往返后位置提升降低丢失

**编辑操作**（界面判定 部分）：开始选项卡上标/下标按钮把上标改为下标成功，但字符提升/降低位置既不显示也无入口

**导出核对**（部分）：上标 1→0、下标 1→2；新增提升 3 磅的文字：无

*Univer 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C01/p05.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p05.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：显示正确；往返后上下标保留，位置提升与降低 3 磅丢失，回到基线

**编辑操作**（界面判定 部分）：“开始 → 上标/下标”可把 m² 改为下标（需先取消上标），导出 vertAlign=subscript；没有字符位置提升/降低的入口

**导出核对**（部分）：上标 1→0、下标 1→2；新增提升 3 磅的文字：无

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-05-after.webp)

[← C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md) · [C01-06 字符间距与缩放 →](https://quirekit.github.io/docx-bench/probes/C01-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
