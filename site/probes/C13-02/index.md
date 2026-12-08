# C13-02 显示公式与公式编号

> HTML: https://quirekit.github.io/docx-bench/probes/C13-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md

C13 公式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改显示公式内容，修改公式编号
- **测试文件**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C13-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 损坏 | 损坏 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面结构正确，数字与上标因测试机缺数学字体回退为斜体（字体替换不扣分；PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C13/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：显示公式居中、编号 (1)(2) 右对齐，与 Word 一致

**编辑操作**（界面判定 可编辑）：双击显示公式在公式编辑器中把 c² 改为 d²，再选中制表位后的编号“(1)”改为“(3)”，均生效。

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]；编号 ['1', '2']→['3', '2']

*QuireKit Classic 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C13/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：显示公式居中，编号 (1)(2) 右对齐，与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：在显示公式中选中字母改为 g（F=ga），并把编号 (1) 改为 (3)，导出均正确

**导出核对**（保留）：公式内容改动 [('F=ma', 'F=ga')]；编号 ['1', '2']→['3', '2']

*WPS 网页版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C13/p02.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：公式 (2) 的分式按显示尺寸放大，编号与公式行高变化

**编辑操作**（界面判定 可编辑）：双击显示公式在命令窗口把 c 改成 d；公式编号是普通文字，直接改为 (3)

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]；编号 ['1', '2']→['3', '2']

*LibreOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：显示公式居中、编号 (1)(2) 右对齐，与 Word 一致（字体替换）

**编辑操作**（界面判定 可编辑）：公式编辑器里在末尾追加“+d”并导出；公式编号 (1) 是正文文字，直接改为 (3)

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=c^{2}+d')]；编号 ['1', '2']→['3', '2']

*MROffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C13/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致

**编辑操作**（界面判定 可编辑）：点进显示公式，在带上标的底数后连按两次退格（第一次只选中）再输入，a²+b²=c² 改为 d²+b²=c²；编号是正文文字，(1) 直接改为 (3)。选中底数后直接输入会插在旁边而不替换，编辑中新字符暂不显示

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'd^{2}+b^{2}=c^{2}')]；编号 ['1', '2']→['3', '2']

*WordCraft 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：显示公式居中、编号 (1)(2) 右对齐，与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：选中显示公式点右侧“编辑”按钮，把 c² 改为 d² 后更新，导出 OMML 正确；编号“(1)”是普通文字，直接改为“(3)”并导出保留

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]；编号 ['1', '2']→['3', '2']

*GenOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C13/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致，公式与编号位置正确（行距偏紧）

*Euro-Office 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C13/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：单击显示公式 a²+b²=c² 中的 c 改为 d；公式右侧编号 (1) 是普通文字，直接改为 (3)

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]；编号 ['1', '2']→['3', '2']

*ONLYOFFICE 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：显示公式居中、编号右对齐与 Word 一致（字体替换）

**编辑操作**（界面判定 部分）：编号“(1)”是普通文字，选中数字改为 3 成功；公式本身是整体对象（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑入口，无法修改显示公式内容（菜单中没有：Insert → Equation）

**导出核对**（部分）：公式内容改动 无；编号 ['1', '2']→['3', '2']

*docx-editor 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：结构与编号正确（字体替换），公式上下间距偏大

**编辑操作**（界面判定 可编辑）：set /body/oMathPara[1] formula=a^2+b^2=d^2 修改显示公式，set 编号 run text=(3) 修改公式编号（制表符保留）

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]；编号 ['1', '2']→['3', '2']

*OfficeCLI 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C13/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：公式 (2) 的分式按显示尺寸放大，比 Word 高出一截

**编辑操作**（界面判定 可编辑）：点击显示公式在 LaTeX 编辑框把 c² 改 d²，编号 (2) 作为普通文字改 (3)，导出 OMML 与编号均保留

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]；编号 ['1', '2']→['1', '3']

*Univer 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C13/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 损坏 · 往返·编辑后: 损坏

**显示与往返**：无编号显示公式居中正确，但带编号的两个公式没有居中、编号紧跟公式而非右对齐，公式 (2) 的分式缩成行内尺寸；导出因“&”未转义无法打开

**编辑操作**（界面判定 部分）：经 LaTeX 公式编辑器把显示公式 c² 改为 d²，公式编号 (1) 直接改字为 (3)，导出正确；只能改源码，编号是普通文字

**导出核对**（保留）：公式内容改动 [('a^{2}+b^{2}=c^{2}', 'a^{2}+b^{2}=d^{2}')]；编号 ['1', '2']→['3', '2']

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-02-after.webp)

[← C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md) · [C13-03 分式、根式、上下标 →](https://quirekit.github.io/docx-bench/probes/C13-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
