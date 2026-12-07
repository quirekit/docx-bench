# C07-02 跨页重复标题行

> HTML: https://quirekit.github.io/docx-bench/probes/C07-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md

C07 表格 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 在标题行下方插入一行，开关“重复标题行”
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 可编辑 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两行标题在续页重复；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C07/p02.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C07/p03.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C07/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两行标题在续页重复

**编辑操作**（界面判定 可编辑）：右键“插入行或列 → 在下方插入行”在标题行下插入新行，选中首行后经“更多表格操作 → 重复标题行”可开关。

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→0，已关闭

*QuireKit Classic 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C07/p02.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C07/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：右键“插入行列→下方插入”在标题行下加行；右键“取消标题行重复/标题行重复”可来回切换，跨页重复随之变化

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→2，最终仍开启（关闭再开启的往返无法由 XML 区分）

*WPS 网页版 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C07/p02.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C07/p03.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：两行标题在续页重复

**编辑操作**（界面判定 可编辑）：Table → Insert → Rows Below 在标题行下插入一行；Table → Header Rows Repeat 关闭后第 2 页不再重复，再经 Table Properties → Text Flow 勾选重复前 2 行恢复

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→2，最终仍开启（关闭再开启的往返无法由 XML 区分）

*LibreOffice 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p02.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p03.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两行标题在续页重复

**编辑操作**（界面判定 可编辑）：表格布局 → 插入 → 在下方插入行在标题行下加了一行；表格属性 → 行页取消、再勾选“在各页顶端以标题行形式重复出现”生效；从首行重新勾选后只有首行带 tblHeader，第二行需另行勾选

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→1，已关闭

*MROffice 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C07/p02.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C07/p03.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：两行标题在续页重复（行高偏大，分页位置不同）

**编辑操作**（界面判定 可编辑）：右键 → 插入 → 在下方插入行在标题行下加一行；表布局 → 重复标题行关掉后第 3 页不再重复，再打开恢复

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→2，最终仍开启（关闭再开启的往返无法由 XML 区分）

*WordCraft 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p02.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两行标题在续页重复；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：表格布局 → 下方插入在标题行下加一行；Repeat Header Rows 按钮可关闭和重新打开标题行重复，第 3 页随之消失与恢复

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→2，最终仍开启（关闭再开启的往返无法由 XML 区分）

*GenOffice 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C07/p02.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C07/p03.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：两行标题在续页重复

*Euro-Office 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C07/p02.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C07/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两行标题在续页重复；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键 → 插入 → 下面的行在标题行下新增一行；右侧表格设置“在每页顶部重复标题行”可关闭再打开，第 2 页标题行随之消失与恢复

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→2，最终仍开启（关闭再开启的往返无法由 XML 区分）

*ONLYOFFICE 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p02.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p03.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两行标题在续页重复

**编辑操作**（界面判定 部分）：右键“Insert row below”在标题行下方插入一行成功；右键菜单与“更多”里没有“重复标题行”开关（无表格属性）

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→3，最终仍开启（关闭再开启的往返无法由 XML 区分）

*docx-editor 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p02.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两行标题在续页重复；表格整体移到下一页，标题页只剩探针标题

**编辑操作**（界面判定 可编辑）：add --type row --after 标题行插入一行，set tr header=false 关闭两行的“重复标题行”（header=true 可再打开）

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→0，已关闭

*OfficeCLI 显示 (p02-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C07/p02.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C07/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C07/p04.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两行标题在续页重复

**编辑操作**（界面判定 可编辑）：右键 Insert → Insert row below 在标题行下插入新行，表格选项卡 Pin header up to this row 设置重复标题行，导出带 tblHeader

**导出核对**（部分）：行数 74→75；标题行重复的行数 2→75；几乎所有行都被标成标题行，重复标题行设置异常

*Univer 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C07/p02.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C07/p03.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：连续纸不分页，标题行重复无从体现；往返续页标题行重复保留，但两行标题文字被加粗

**编辑操作**（界面判定 可编辑）：表格浮动工具条“在下方添加行”插入空行；“切换标题行”可关闭再开启标题行，导出前两行带 w:tblHeader（编辑器为连续页，看不到跨页重复效果）

**导出核对**（保留）：行数 74→75；标题行重复的行数 2→2，最终仍开启（关闭再开启的往返无法由 XML 区分）

*JitWord 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C07/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C07/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-02-after.webp)

[← C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md) · [C07-03 行跨页断开与禁止断开 →](https://quirekit.github.io/docx-bench/probes/C07-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
