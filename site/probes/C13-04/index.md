# C13-04 矩阵与分段函数

> HTML: https://quirekit.github.io/docx-bench/probes/C13-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md

C13 公式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改矩阵中一个元素，给分段函数加一行
- **测试文件**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C13-04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 受损 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 受损 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 错误 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 部分 | 丢失 | 丢失 |
| [JitWord](#jitword) | 错误 | 部分 | 损坏 | 损坏 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面结构正确，数字与上标因测试机缺数学字体回退为斜体（字体替换不扣分；PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C13/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：方括号矩阵与左花括号分段函数正确，按 & 对齐

**编辑操作**（界面判定 部分）：矩阵可在公式编辑器中把元素 0 改为 5，但双击分段函数提示“该公式不兼容当前编辑方案”，无法给分段函数加一行。

**导出核对**（部分）：矩阵元素有改动（9→9 个单元）；分段函数行数 2→2（eqArr 或矩阵写法均计）

*QuireKit Classic 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C13/p04.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：方括号矩阵与分段函数正确；数字为斜体（非检查点）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 受损）：选中矩阵中的一个元素输入 5，整个矩阵被替换成 [5]（已撤销恢复），且没有分段函数加行入口

**导出核对**（部分）：矩阵元素有改动（9→9 个单元）；分段函数行数 2→2（eqArr 或矩阵写法均计）

*WPS 网页版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C13/p04.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：方括号矩阵正确；分段函数两列之间插入了明显空隙（Word 为“x,x ≥ 0”紧排）

**编辑操作**（界面判定 可编辑）：矩阵元素 2 改为 5；分段函数在第二行按 Ctrl+Enter 新增一行，重新双击后在新行输入“0, x=0”，导出 cases 三行正确

**导出核对**（保留）：矩阵元素有改动（9→9 个单元）；分段函数行数 2→3（eqArr 或矩阵写法均计）

*MROffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：分段函数中对齐符“&”作为字面字符显示；往返后对齐丢失、改为左对齐

**编辑操作**（界面判定 可编辑）：公式编辑器里把矩阵中间元素改为 5，分段函数 stack 加第三行；导入时对齐符 & 显示为字面字符（显示问题）

**导出核对**（保留）：矩阵元素有改动（9→9 个单元）；分段函数行数 2→3（eqArr 或矩阵写法均计）

*LibreOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p04.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p04.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致

**编辑操作**（界面判定 可编辑）：矩阵中间元素 3 退格后改为 5（光标须点在元素右侧，落在左侧时退格会并入前一格）；分段函数右键 → Insert Equation After 新增一行并输入 0

**导出核对**（保留）：矩阵元素有改动（9→9 个单元）；分段函数行数 2→3（eqArr 或矩阵写法均计）

*WordCraft 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p04.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：方括号矩阵正确；分段函数中的对齐符 & 被当作文字显示为“x,&x≥0”“−x,&x<0”；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 受损）：矩阵和分段函数打开编辑框后 LaTeX 只剩“A”“f”，内容无法编辑；按完整 LaTeX 重写后，原矩阵/方程组未被替换，LaTeX 源码作为普通字符拼在公式前面，界面和导出都变成乱码

**导出核对**（未体现）：矩阵元素无改动（9→9 个单元）；分段函数行数 2→None（eqArr 或矩阵写法均计）

*GenOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：矩阵与分段函数结构、对齐正确（括号略紧、行距偏紧）

*Euro-Office 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C13/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致（矩阵括号略紧）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：矩阵左上角元素 1 改为 5；分段函数第一行右键 → 在之后插入方程式，在新增的空行输入“0,x=0”，花括号随之变为三行

**导出核对**（保留）：矩阵元素有改动（9→9 个单元）；分段函数行数 2→3（eqArr 或矩阵写法均计）

*ONLYOFFICE 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p04.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：矩阵正确；分段函数退化为单行“{x,&x≥0-x,&x<0”，花括号未拉伸、& 作为字面字符显示

**编辑操作**（界面判定 仅保留）：矩阵与分段函数是整体公式对象（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑入口，无法修改矩阵元素或给分段函数加行；旁边可以输入（菜单中没有：Insert → Equation）

**导出核对**（未体现）：矩阵元素无改动（9→9 个单元）；分段函数行数 2→2（eqArr 或矩阵写法均计）

*docx-editor 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p04.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：矩阵正确；分段函数左花括号未拉伸到两行高度，只有单行大小

**编辑操作**（界面判定 可编辑）：set formula 重写矩阵把 0 改为 5，分段函数加一行“0, x=0”；分段函数由方程组（eqArr）改写成矩阵结构，显示一致

**导出核对**（保留）：矩阵元素有改动（9→9 个单元）；分段函数行数 2→3（eqArr 或矩阵写法均计）

*OfficeCLI 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C13/p04.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 部分 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：矩阵正确；分段函数退化为纯文本“fx=x, &x≥0−x, &x<0”，对齐符 & 作为字面字符显示；往返后分段函数同样变成纯文本

**编辑操作**（界面判定 部分）：矩阵可在 LaTeX 编辑框把 −1 改 −5 并导出保留，但分段函数显示为纯文本，点击无公式编辑框

**导出核对**（部分）：矩阵元素有改动（9→9 个单元）；分段函数行数 2→None（eqArr 或矩阵写法均计）

*Univer 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C13/p04.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p04.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p04.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 部分 · 往返·原样: 损坏 · 往返·编辑后: 损坏

**显示与往返**：矩阵显示成一行“[102 − 131420]”，分段函数没有分行并把对齐符显示为字面“&amp;”“&lt;”；导出因“&”未转义无法打开

**编辑操作**（界面判定 部分）：矩阵导入后已丢失行列，只能在 LaTeX 公式编辑器中重写为 bmatrix 并改一个元素、把分段函数重写为三行 cases，编辑器显示正确；导出变成“$$…$$”文字，公式丢失

**导出核对**（未体现）：导出里没有 OMML 公式（原 2 个）

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-04-after.webp)

[← C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md) · [C13-05 积分、求和与极限 →](https://quirekit.github.io/docx-bench/probes/C13-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
