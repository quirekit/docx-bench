# C08-03 定位基准

> HTML: https://quirekit.github.io/docx-bench/probes/C08-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md

C08 图片与绘图 · 一般

- **显示看什么**: 相对页面、页边距、栏、段落、字符
- **编辑操作**: 修改浮动框的定位基准与偏移
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 受损 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 错误 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | — | 部分 | — |
| [MROffice](#mroffice) | 错误 | — | 保留 | 保留 |
| [WordCraft](#wordcraft) | 错误 | — | 保留 | — |
| [GenOffice](#genoffice) | 错误 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | — | 保留 | 保留 |
| [Univer](#univer) | 错误 | — | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | — | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五种定位基准正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p04-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C08/p04.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C08/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五个框位置正确，正文已让开各框；但右栏锚定框所在段落的首行“排版引…擎需要”留在左栏底部，并按右栏框的位置空出一段

**编辑操作**（界面判定 受损）：可拖动文本框改水平偏移，但没有定位基准入口；在页面定位的文本框上选“随文字移动”后导出 DOCX 报错失败（move-with-text 不能两轴都相对页面）。

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；相对栏居中的框错位到左栏，与段落定位框重叠；两栏连续节被另起一页；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C08/p03.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C08/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：栏定位框错位并与段落框重叠，字符定位框内文字未显示；往返后栏定位框错位

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p03.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：相对页面、页边距、段落定位正确，但相对栏与相对字符的两个文本框不让开正文，直接压在文字上（Word 为四周环绕）

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C08/p03.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：相对栏居中的文本框没有落在右栏顶部而压到相对段落文本框上；多个文本框第二行文字被裁掉；字符定位框位置与环绕不同

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p03.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两栏节只排成左侧一栏，相对栏居中的框掉到页面底部；相对段落与相对字符的框与正文大面积重叠；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C08/p03.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：相对栏居中的文本框错位到左侧，与相对段落定位的文本框重叠；其余定位基准正确

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C08/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：相对栏居中的框错位到左侧，与段落定位框重叠；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五个框位置与环绕与 Word 一致

**编辑操作**（界面判定 仅保留）：选中浮动文本框后“更多”菜单没有图片/形状属性，也没有位置对话框，无法修改定位基准与偏移

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：相对页边距的框移到页面上部，相对栏与段落的框被排进左栏，相对页面的框跑到页面左缘外被裁

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C08/p03.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：相对页边距的框跑到页面右上角，栏与字符定位的框不按锚点位置放置、字符框掉到段后，两栏排版也未按栏放置；导出后各框位置偏移

*Univer 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C08/p03.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C08/p04.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：五个文本框都不按基准定位：相对页边距的框跑到 C08-02 正文上，页面、栏、段落、字符四个框压在本探针后段和 C08-06、C08-07 的内容上，两栏节显示为单栏；导出后相对页边距右下的框移到页面左上角

*JitWord 显示 (p02-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p02.webp)

[← C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md) · [C08-04 裁剪、旋转与翻转 →](https://quirekit.github.io/docx-bench/probes/C08-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
