# C13-03 分式、根式、上下标

> HTML: https://quirekit.github.io/docx-bench/probes/C13-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md

C13 公式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改分式的分子，给根式加次数
- **测试文件**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C13-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 不可用 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 损坏 | 损坏 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面结构正确，数字与上标因测试机缺数学字体回退为斜体（字体替换不扣分；PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C13/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：结构正确，但分子中的嵌套分式 1/2 缩成脚本字号（Word 接近正文字号），第一、二个公式间距偏紧

**编辑操作**（界面判定 可编辑）：双击分式公式把分子 x+1 改为 x+2，双击根式公式把 √(x+y) 改为三次根式，均生效。

**导出核对**（保留）：出现新的分子 ['x+2']；有次数的根式 1→2

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C13/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：分式、嵌套分式、根式与上下标结构正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 不可用）：在分式分子内输入的字符不显示且原字符被删（已撤销恢复），公式内右键与工具栏都没有根式次数入口

**导出核对**（未体现）：出现新的分子 无；有次数的根式 1→1

*WPS 网页版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C13/p03.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：结构正确，但分子中的嵌套分式 1/2 缩成脚本字号（Word 接近正文字号）

**编辑操作**（界面判定 部分）：分子 x+1 可直接改为 x+2；根式不能就地加次数，只能用 公式 → 结构 → 根式 → n 次根 模板替换后重新输入 3 和 x+y，导出 m:deg 为 3

**导出核对**（保留）：出现新的分子 ['x+2']；有次数的根式 1→2

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：e 的上标中负号移入分子（-t/τ）；往返后同样改为 -t/τ，x+1 间距变化

**编辑操作**（界面判定 可编辑）：公式编辑器命令窗口把分子改成 x+2、第一个根式改为四次根

**导出核对**（保留）：出现新的分子 ['x+2', '−t']；有次数的根式 1→2

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p03.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p03.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：三个公式之间行距压紧几乎相贴，嵌套分式 1/2 字号偏小

**编辑操作**（界面判定 可编辑）：分子 x+1 中的 1 退格后改为 2；在根式上右键 → Show Degree 后输入 4，√(x+y) 变为四次根式

**导出核对**（保留）：出现新的分子 ['x+2']；有次数的根式 1→2

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：分式、嵌套分式、根式、上下标结构正确；三个公式之间没有段距、挤在一起，√(x+y) 后多出空隙；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：公式编辑框中把分式分子 x+1 改为 x+2，把 √(x+y) 改为 \sqrt[4]{x+y} 加次数 4；导出为 m:f 与带 m:deg 的 m:rad，结构正确

**导出核对**（保留）：出现新的分子 ['x+2']；有次数的根式 1→2

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C13/p03.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：三个公式行距压紧，立方根次数“3”位置偏高、离根号较远

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C13/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：三个公式行距压紧，立方根指数“3”位置偏高；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：光标移入分式分子把 x+1 改为 x+2；右键根式 → 显示度数，在出现的次数框输入 4，√(x+y) 变为四次根式

**导出核对**（保留）：出现新的分子 ['x+2']；有次数的根式 1→2

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p03.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：显示公式中的分式整体缩成脚本字号（x+1/x−1 很小），三个公式行距压紧

**编辑操作**（界面判定 仅保留）：分式与根式是整体公式对象（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑入口，无法修改分子或给根式加次数；旁边可以输入（菜单中没有：Insert → Equation）

**导出核对**（未体现）：出现新的分子 无；有次数的根式 1→1

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：结构正确，但三个公式之间间距明显偏大，嵌套分式 1/2 缩成脚本字号（字体替换）

**编辑操作**（界面判定 可编辑）：set formula 重写：分式分子 x+1 改为 x+2，\sqrt[4]{x+y} 给根式加次数 4

**导出核对**（保留）：出现新的分子 ['x+2']；有次数的根式 1→2

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C13/p03.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：分子中的嵌套分式 1/2 缩成脚本字号，三个公式行距压紧

**编辑操作**（界面判定 可编辑）：LaTeX 编辑框把分子 x+1 改 x+2、给根式加次数 3，导出 OMML 均保留

**导出核对**（保留）：出现新的分子 ['x+2']；有次数的根式 1→2

*Univer 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C13/p03.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 损坏 · 往返·编辑后: 损坏

**显示与往返**：结构正确，但分子中的嵌套分式 1/2 缩成脚本字号，三个公式行距压紧；导出因“&”未转义无法打开

**编辑操作**（界面判定 部分）：经 LaTeX 公式编辑器把分子 x+1 改为 x+2、给根式加次数 4，显示与导出（m:deg=4）正确；只能改源码

**导出核对**（保留）：出现新的分子 ['x+2']；有次数的根式 1→2

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-03-after.webp)

[← C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md) · [C13-04 矩阵与分段函数 →](https://quirekit.github.io/docx-bench/probes/C13-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
