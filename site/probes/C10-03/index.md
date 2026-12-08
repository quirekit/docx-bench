# C10-03 交叉引用

> HTML: https://quirekit.github.io/docx-bench/probes/C10-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md

C10 域与引用 · 常用

- **显示看什么**: 引用标题编号、题注、页码
- **编辑操作**: 插入一个交叉引用，修改被引标题后更新引用
- **测试文件**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C10-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | 可编辑 | 丢失 | — |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 仅保留 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C10/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标题编号、文字、页码与题注引用均正确

**编辑操作**（界面判定 可编辑）：经“插入 → 引用 → 交叉引用”插入对“1.2 范围”的引用，修改被引标题后引用文字自动更新。

**导出核对**（保留）：引用域 7→8 个；标题被改的书签 3 个，其文字型引用已更新 2 个、仍是旧结果 1 个（原有引用仍是旧结果，未批量更新域）

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C10/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标题编号、文字、页码与题注引用均正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：插入选项卡与右键都没有交叉引用入口，右键也无更新域，导出 REF 域保留

**导出核对**（未体现）：引用域 7→7 个；标题被改的书签 0 个，其文字型引用已更新 0 个、仍是旧结果 0 个

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标题编号、标题文字、页码与题注引用均正确

**编辑操作**（界面判定 部分）：引用 → 插入交叉引用可插入“标题文字”引用，导出为 REF 书签 \h；把被引标题改为“范围调整”后，新引用在页面上随之更新，但导出时结果仍是旧文字“范围”，原有 REF 域全选后按 F9 也没有更新

**导出核对**（保留）：引用域 7→8 个；标题被改的书签 3 个，其文字型引用已更新 2 个、仍是旧结果 0 个

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C10/p03.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: 可编辑 · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：图、表题注的交叉引用显示 Error: Reference source not found；往返后仍为错误文字

**编辑操作**（界面判定 可编辑）：插入 → 交叉引用 → 标题，插入 1.2 的编号与文字；标题改为“目的（改）”后工具 → 更新 → 全部更新，引用随之变为“1.2目的（改）”（原有图表题注引用仍显示 Error: Reference source not found）

**导出核对**（保留）：引用域 7→9 个；标题被改的书签 3 个，其文字型引用已更新 2 个、仍是旧结果 0 个

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p03.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 部分）：引用 → 交叉引用可插入标题文字引用（XNEW）；标题编号与题注编号引用在 F9 后正确更新为 1.3、表 2-4，但把被引标题改为 NEWY、范围 Z 后，右键更新域与全选 F9 都不更新标题文字引用

**导出核对**（保留）：引用域 7→8 个；标题被改的书签 3 个，其文字型引用已更新 2 个、仍是旧结果 0 个

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：标题编号、标题文字、页码与图表题注引用均正确；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：插入 → 交叉引用…可按标题文字插入 REF 域（自动给标题加 _Ref 书签），导出正确；但把被引标题“适用对象”改为“适用对象与范围”后，全选按 F9 只更新了目录，新引用仍显示旧文字，重开文件也不更新，界面无更新域入口

**导出核对**（保留）：引用域 7→8 个；标题被改的书签 2 个，其文字型引用已更新 1 个、仍是旧结果 0 个

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C10/p03.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C10/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：引用 → 交叉引用，类型选标题、引用标题文本，插入对“1.2 范围”的新引用；把标题改为“范围（修订）”后右键引用 → 更新字段，引用文字随之更新

**导出核对**（保留）：引用域 7→8 个；标题被改的书签 2 个，其文字型引用已更新 2 个、仍是旧结果 1 个（原有引用仍是旧结果，未批量更新域）

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p03.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：插入菜单与右键菜单都没有“交叉引用”与“更新域”入口，无法插入交叉引用或在修改标题后更新引用；旁边可以输入（菜单中没有：Insert → Cross）

**导出核对**（未体现）：引用域 7→7 个；标题被改的书签 0 个，其文字型引用已更新 0 个、仍是旧结果 0 个

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：引用内容与页码正确，行距偏紧（非检查点）

**编辑操作**（界面判定 部分）：add --type field fieldType=ref name=_Ref190000101 hyperlink=true 插入交叉引用，但结果只是占位“«_Ref190000101»”；改被引标题为“适用范围”后 refresh 不更新任何 REF 结果，原引用仍为“范围”

**导出核对**（保留）：引用域 7→8 个；标题被改的书签 3 个，其文字型引用已更新 1 个、仍是旧结果 1 个（原有引用仍是旧结果，未批量更新域）

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C10/p03.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：交叉引用文字能保留，但 Insert 选项卡与右键均无交叉引用或更新域入口

**导出核对**（未体现）：引用域 7→7 个；标题被改的书签 0 个，其文字型引用已更新 0 个、仍是旧结果 0 个

*Univer 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C10/p03.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 仅保留 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：引用的标题编号、文字、页码与题注均正确（页码为原缓存值）；往返后显示一致，但 REF/PAGEREF 域固化为静态文字、_Ref 书签丢失

**编辑操作**（界面判定 仅保留）：交叉引用显示正确但为静态文字；界面没有插入交叉引用或更新域的入口

**导出核对**（未体现）：引用域 7→0 个；标题被改的书签 0 个，其文字型引用已更新 0 个、仍是旧结果 0 个

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-03-after.webp)

[← C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md) · [C10-04 超链接与书签 →](https://quirekit.github.io/docx-bench/probes/C10-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
