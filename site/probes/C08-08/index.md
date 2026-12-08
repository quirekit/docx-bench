# C08-08 文本框与链接文本框

> HTML: https://quirekit.github.io/docx-bench/probes/C08-08/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-08/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md

C08 图片与绘图 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 在文本框中输入文字，修改文本框边框
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-08.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 错误 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 丢失 | — |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 可编辑 | 丢失 | 丢失 |
| [docx-editor](#docx-editor) | 错误 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 部分 | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中浮动与链接正确，第二个链接框末行完整（裁切只出现在 PDF）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C08/p08.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：浮动文本框四周型环绕正确，链接文本框续排正确；框内行距比 Word 紧（文档网格，不降级）

**编辑操作**（界面判定 可编辑）：“编辑文字”在文本框中输入文字，“形状轮廓”改边框颜色，结果正确。

**导出核对**（保留）：文本框 4→4 个；文字变化 1 处，边框变化 1 处

*QuireKit Classic 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C08/p08.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-08-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；浮动、链接与无边框文本框都正确，框内第一段“浮动文本框”未加粗；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：在浮动文本框内输入“已编辑”，属性面板把边框改为红色 3 磅，导出 FF0000 与 w=38100

**导出核对**（保留）：文本框 4→4 个；文字变化 1 处，边框变化 1 处

*WPS 网页版 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WPS 网页版 p09](https://quirekit.github.io/docx-bench/img/kdocs/C08/p09.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-08-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：浮动文本框位置正确，但两个链接文本框上下叠放而非左右并排，第二框文字溢出边框压住下方段落；无边框文本框跑到说明文字下方；框内首段加粗未显示

**编辑操作**（界面判定 部分）：选中文本框边框后形状轮廓改为红色，导出 ln 为 FF0000；单独探索时单击框内文字可进入文本框输入，但完整运行中四次单击框内文字，光标都落到了环绕的正文里（一次文字被输入到正文），框内输入不稳定，导出未得到框内新增文字

**导出核对**（部分）：文本框 4→4 个；文字变化 0 处，边框变化 1 处

*MROffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C08/p08.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：界面中浮动、链接与无边框文本框位置和续排正确，但浮动文本框内第一段“浮动文本框”未加粗；导出后 Word 中链接断开，第二个框为空

**编辑操作**（界面判定 可编辑）：在浮动文本框末尾输入“（已改）”；Esc 选中后右键 → 线条改红色 0.1 cm 边框

**导出核对**（保留）：文本框 4→4 个；文字变化 1 处，边框变化 1 处

*LibreOffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p08.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p07.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-08-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：浮动文本框与链接文本框续排正确，但浮动文本框内第一段“浮动文本框”未加粗

**编辑操作**（界面判定 可编辑）：双击进入链接文本框输入文字，溢出部分续排到右框；选中文本框用形状格式 → 形状轮廓改颜色和 3 磅粗细

**导出核对**（保留）：文本框 4→4 个；文字变化 1 处，边框变化 1 处

*WordCraft 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p08.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-08-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：浮动文本框正确；链接文本框不续排，第二个框挪到第一个框下方且为空；无边框文本框落到说明文字下方；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：选中浮动文本框后形状轮廓可改红色并导出保留；单击、双击文本框内文字都无法把光标放进文本框，键入的字落到正文，文本框内文字不能编辑

**导出核对**（部分）：文本框 4→4 个；文字变化 0 处，边框变化 1 处

*GenOffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C08/p08.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：链接文本框不续排：第二个框为空，第一个框文字溢出被截断

*Euro-Office 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C08/p08.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 可编辑 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：链接文本框不续排：第二个框为空，第一个框文字溢出；往返：文本框链接丢失，第二个框为空，第一个框文字被截断

**编辑操作**（界面判定 可编辑）：在浮动文本框第二段末尾输入“新增文字”；文本框保持选中，右侧形状设置把边框改为 3 磅红色

**导出核对**（保留）：文本框 4→4 个；文字变化 1 处，边框变化 1 处

*ONLYOFFICE 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p08.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p08.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p08.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-08-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：浮动文本框正确，但链接文本框不续排：左框文字被截断，右框为空

**编辑操作**（界面判定 部分）：在文本框“链接文本框的文字…”中输入文字成功；文本框没有边框设置入口

**导出核对**（部分）：文本框 4→4 个；文字变化 1 处，边框变化 0 处

*docx-editor 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p08.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：浮动文本框正确，但链接文本框不续排、文字溢出左框，无边框文本框排到说明文字同一行

**编辑操作**（界面判定 可编辑）：add run 在浮动文本框（/body/textbox[14]）中输入文字，set line.color/line.style/line.width 改为红色 1.5 磅虚线边框

**导出核对**（保留）：文本框 4→4 个；文字变化 1 处，边框变化 1 处

*OfficeCLI 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C08/p08.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-08-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：浮动文本框越出版心到页面右缘，链接文本框不续排、文字溢出左框，无边框文本框压在正文上；导出后浮动文本框越出版心

**编辑操作**（界面判定 部分）：Format Shape 选项卡把浮动文本框边框改红，导出保留；双击文本框输入的“【已改】”在界面显示，但导出丢失

**导出核对**（部分）：文本框 4→4 个；文字变化 0 处，边框变化 1 处

*Univer 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C08/p09.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p08.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p08.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：浮动文本框不显示；链接文本框不续排，左框撑高装下全部文字，右框为空并排到下方；无边框文本框正确；导出后浮动文本框移到左侧，左框文字截断、右框为空

**编辑操作**（界面判定 部分）：可在链接文本框中输入文字并保留到导出；选中文本框只有控制点，右键也没有边框入口，无法修改文本框边框

**导出核对**（部分）：文本框 4→4 个；文字变化 1 处，边框变化 0 处

*JitWord 显示 (p04-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p05.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p05.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-08-after.webp)

[← C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md) · [C08-09 SmartArt →](https://quirekit.github.io/docx-bench/probes/C08-09/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
