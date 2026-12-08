# C13-05 积分、求和与极限

> HTML: https://quirekit.github.io/docx-bench/probes/C13-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md

C13 公式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改积分上下限
- **测试文件**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C13-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 受损 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 部分 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 错误 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 不可用 | 丢失 | 丢失 |
| [JitWord](#jitword) | 正确 | 部分 | 损坏 | 损坏 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面结构正确，数字与上标因测试机缺数学字体回退为斜体（字体替换不扣分；PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C13/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：积分、求和、极限、二重积分上下限与 Word 一致（字体替换）

**编辑操作**（界面判定 可编辑）：双击积分公式在公式编辑器中把上下限 0、1 改为 -1、2 后确定，公式更新。

**导出核对**（保留）：n 元运算符 3→3 个；新的上下限 [('-1', '2')]

*QuireKit Classic 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C13/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：积分、求和、极限、二重积分上下限与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 受损）：选中积分上限输入 2，整个积分被替换为“2”（已撤销恢复），无法只改上下限

**导出核对**（未体现）：n 元运算符 3→3 个；新的上下限 无

*WPS 网页版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C13/p05.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：积分上下限改为上下方放置，n(n+1) 括号显示异常；往返后 lim 变斜体、二重积分缩为行内尺寸

**编辑操作**（界面判定 可编辑）：公式编辑器把积分上下限改为 1 到 2，结果改为 7/3

**导出核对**（保留）：n 元运算符 3→3 个；新的上下限 [('1', '2')]

*LibreOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p05.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p05.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：积分、求和、极限、二重积分上下限与 Word 一致（字体替换）

**编辑操作**（界面判定 可编辑）：公式编辑器里把积分上下限改为 1 和 2，导出 OMML 正确

**导出核对**（保留）：n 元运算符 3→3 个；新的上下限 [('1', '2')]

*MROffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C13/p05.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：积分号、二重积分号与求和号按行内尺寸绘制偏小，积分上下限贴在积分号旁，公式行距压紧

**编辑操作**（界面判定 可编辑）：积分上下限从 0→1 改为 1→2；点上下限时光标落在积分号前，要用方向键（右移进下限、上移进上限）定位后退格再输入

**导出核对**（保留）：n 元运算符 3→3 个；新的上下限 [('1', '2')]

*WordCraft 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p05.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：积分、求和、极限、二重积分结构与上下限正确；四个公式之间没有段距、挤在一起，二重积分下标 D 位置偏下；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：积分公式编辑框中上限 1 改为 2、结果改为 8/3 后更新，导出 m:nary 上下限正确；极限公式打开后只剩“lim”，修改会丢内容

**导出核对**（保留）：n 元运算符 3→3 个；新的上下限 [('0', '2')]

*GenOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：公式行距压紧，二重积分下标 D 与被积式之间空隙明显大于 Word

*Euro-Office 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C13/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：公式行距压紧，积分上下限位置与 Word 略有不同；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：光标移入定积分的上下限，把 ∫₀¹ 改为 ∫₁²，积分号与被积式不变

**导出核对**（保留）：n 元运算符 3→3 个；新的上下限 [('1', '2')]

*ONLYOFFICE 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p05.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：极限退化为纯文本“limn→∞(1+1n)n = e”，积分上下限挤在积分号右侧，分式缩成脚本字号

**编辑操作**（界面判定 仅保留）：积分是整体公式对象（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑入口，无法修改积分上下限；旁边可以输入（菜单中没有：Insert → Equation）

**导出核对**（未体现）：n 元运算符 3→3 个；新的上下限 无

*docx-editor 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：结构都在，但积分号与求和号未放大，积分上下限位置与 Word 不同，公式间距偏大

**编辑操作**（界面判定 可编辑）：set formula=\int_1^2 x^2dx=\frac{7}{3} 修改积分上下限

**导出核对**（保留）：n 元运算符 3→3 个；新的上下限 [('1', '2')]

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C13/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：定积分与二重积分退化为纯文本“01x2dx=13”“Dfx, ydxdy”，lim 的下限放在右下角；往返后积分同样变成纯文本

**编辑操作**（界面判定 不可用）：积分等大型运算符公式显示为纯文本，点击不弹出公式编辑框

**导出核对**（未体现）：n 元运算符 3→1 个；新的上下限 无

*Univer 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C13/p05.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p05.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 部分 · 往返·原样: 损坏 · 往返·编辑后: 损坏

**显示与往返**：积分、求和、极限、二重积分结构与上下限正确（字体替换）；导出因“&”未转义无法打开

**编辑操作**（界面判定 部分）：经 LaTeX 公式编辑器把积分上限 1 改为 2，显示与导出 OMML 正确；只能改源码

**导出核对**（保留）：n 元运算符 3→3 个；新的上下限 [('0', '2')]

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-05-after.webp)

[← C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) · [C13-06 旧式公式对象 →](https://quirekit.github.io/docx-bench/probes/C13-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
