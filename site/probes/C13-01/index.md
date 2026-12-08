# C13-01 行内公式

> HTML: https://quirekit.github.io/docx-bench/probes/C13-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md

C13 公式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改行内公式中的一个字母
- **测试文件**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C13-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 部分 | — |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 错误 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 可编辑 | 部分 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 损坏 | 损坏 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面结构正确，数字与上标因测试机缺数学字体回退为斜体（字体替换不扣分；PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C13/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：行内分式、根式、下标与基线对齐正确；斜分式 3/8 字号明显小于 Word；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：双击行内公式打开公式编辑器，在“LaTeX 源码”中把 mc² 改为 mv² 后确定，公式更新。

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=mv^{2}')]

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C13/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：行内分式、根式、下标与基线对齐正确，线性与斜分式正确；公式数字显示为斜体（字体替换，非检查点）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：点进行内公式删去 m 输入 M，导出 E=Mc2

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=Mc^{2}')]

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C13/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：行内分式未缩小、撑大行距，斜分式显示为上下分式；往返后斜分式变成上下分式

**编辑操作**（界面判定 可编辑）：双击公式进入公式编辑器，命令窗口把 m 改成 M；用 Esc 退出（点公式外部会让 LibreOffice 崩溃）

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=Mc^{2}')]

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p01.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：行内分式、根式、下标与基线对齐正确；斜分式 3/8 字号明显小于 Word；原样导出与原文件逐字节相同，【已编辑】只出现在首行标题末尾

**编辑操作**（界面判定 可编辑）：双击公式打开公式编辑器，把 m 改为 M 后点页面外提交，导出 OMML 为 E=Mc²

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=Mc^{2}')]

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C13/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：斜分式 3/8 被缩成小号上下标字形，比 Word 的全尺寸斜分式明显偏小；其余行内公式一致

**编辑操作**（界面判定 可编辑）：点进行内公式进入公式编辑（出现 公式 选项卡），删掉 m 输入 n，E=mc² 改为 E=nc²，退出后基线与字号正常

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=nc^{2}')]

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：质能方程、行内分式、根式、下标正确；线性分式 1/4 被显示成上下叠排的竖式分式，斜分式 3/8 也显示成竖式小分式（Word 为斜杠样式）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：双击行内公式弹出 LaTeX 编辑框（带预览），把 E=mc² 的 m 改为 M 后更新，导出仍是 OMML 上标结构；注意行内线性分式 1/4 打开后 LaTeX 只剩“1”，改这类公式会丢内容

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=Mc^{2}')]

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致（整篇行距偏紧，文档网格所致不降级）

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C13/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：单击行内公式 E=mc² 中 m 之后，选中 m 改为 M，公式其余部分不变

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=Mc^{2}')]

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：线性分式与斜分式丢失斜线，显示成“14”“38”，读作别的数字；公式为字体替换，段距偏紧；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 仅保留）：公式是整体对象：单击只能把光标放在公式前后，双击把整个公式选中（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑器（插入菜单、右键与双击均无公式入口），无法只改其中一个字母；旁边可以输入（菜单中没有：Insert → Equation）

**导出核对**（未体现）：公式 6→6 个；改动 无

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：线性分式 1/4 与斜分式 3/8 都显示成上下分式（HTML 预览，公式为字体替换）；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：set 行内公式 formula=E=mv^2，整式用 LaTeX 重写，把 c 改为 v

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=mv^{2}')]

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C13/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 保留

**显示与往返**：行内分式未缩小、撑大行距，线性分式 1/4 与斜分式 3/8 都显示成上下分式；往返后两者同样变成上下分式；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：点击行内公式弹出 LaTeX 编辑框，E=mc² 改 E=Mc² 后点 Update，导出 OMML 保留

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=Mc^{2}')]

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C13/p01.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 损坏 · 往返·编辑后: 损坏

**显示与往返**：Word 视图为一整张连续纸不分页（不降级）；行内分式、根式、下标正确，但线性分式 1/4 与斜分式 3/8 都显示成上下分式；导出 DOCX 的 word/document.xml 中公式文本“&”未转义，XML 不合法，原样与编辑导出 Word 都报错无法打开

**编辑操作**（界面判定 部分）：双击公式打开“LaTeX公式编辑器”，把源码 E=mc^2 改为 E=Mc^2 后插入，显示与导出 OMML 正确；只能改 LaTeX 源码

**导出核对**（保留）：公式 6→6 个；改动 [('E=mc^{2}', 'E=Mc^{2}')]

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-01-after.webp)

[← C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md) · [C13-02 显示公式与公式编号 →](https://quirekit.github.io/docx-bench/probes/C13-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
