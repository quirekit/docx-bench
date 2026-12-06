# C03-01 样式继承链

> HTML: https://quirekit.github.io/docx-bench/probes/C03-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C03-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md

C03 样式 · 常用

- **显示看什么**: 基于样式的多级继承与覆盖
- **编辑操作**: 修改中间层级样式的字体，派生样式随之变化
- **测试文件**: [documents/probes/docx/C03-样式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C03-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 偏差 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 仅保留 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：继承链正确，标题字体替换；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C03/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：多级继承正确：层级 2、3 的 1.5 倍行距生效，层级 2 加粗、层级 3 覆盖为不加粗倾斜红色均正确；字体替换：楷体由 LXGW WenKai 代替；编辑导出仅在本探针标题末尾出现【已编辑】

**编辑操作**（界面判定 可编辑）：格式设置 → 段落 → 段落样式 → 样式管理 → 修改“继承层级 1”的中文字体为黑体并保存，层级 2、3 随之变化

**导出核对**（保留）：“继承层级1”的样式字体改为 Times New Roman+黑体，派生的“继承层级3”随之变化

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C03/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；继承层级 1～3 的楷体、加粗、倾斜红色与缩进均正确；标题 2 被推到下一页（分页差异不计）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：样式下拉 → 样式管理 → 继承层级 2 的编辑按钮，中文字体由楷体改为黑体，派生的继承层级 3 随之变为黑体，导出样式链正确

**导出核对**（保留）：“继承层级2”的样式字体改为 Times New Roman+黑体，派生的“继承层级3”随之变化

*WPS 网页版 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C03/p01.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C03/p02.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：继承与覆盖基本正确，但层级 3 的中文未显示倾斜；字体替换

**编辑操作**（界面判定 可编辑）：Styles → Edit Style 把“标题 1”中文字体改为苹方，基于它的派生标题随之变化

**导出核对**（保留）：“一级标题”的样式字体改为 Times New Roman+PingFang SC，派生的“派生标题”随之变化

*LibreOffice 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：继承与覆盖基本正确（颜色、字号、1.5 倍行距、层级 3 不加粗与倾斜）；层级 2 与标题 1、派生标题的中文未显示加粗（仅数字加粗）；字体替换：楷体回退为黑体类；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 部分）：样式窗格“在文档中”页修改“继承层级 2”：样式基准灰显且错误显示为正文，单一字体框把 CSS 字体串写进 rFonts，层级 3 看不出变化，修改后弹出“文件问题”提示

**导出核对**（保留）：“继承层级2”的样式字体改为 "SimHei", "黑体", "Heiti SC", "PingFang SC", "Microsoft YaHei", sans-serif+楷体，派生的“继承层级3”随之变化

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：继承与覆盖（颜色、加粗、字号、缩进、倾斜）正确；字体替换：楷体显示为黑体类；标题 1 与 1.5 倍行距段落的行距约为 Word 两倍（文档网格取整差异，不降级），标题 2 被挤到下一页

**编辑操作**（界面判定 可编辑）：样式库右键“标题 1”→ 修改：字体改为 Courier New，标题 1 与基于它的派生标题中的西文字符一起变化；修改样式对话框只有一个字体框，不分中西文

**导出核对**（保留）：“一级标题”的样式字体改为 Courier New+宋体，派生的“派生标题”随之变化

*WordCraft 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：多级继承正确：层级 2 加粗与 1.5 倍行距、层级 3 不加粗倾斜红色并左缩进均生效；标题 2 中文未加粗（数字加粗）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：样式窗格 → 修改…：把“继承层级 2”的东亚字体由楷体改为黑体，基于它的“继承层级 3”随之变为黑体

**导出核对**（保留）：“继承层级2”的样式字体改为 Times New Roman+黑体，派生的“继承层级3”随之变化

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C03/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：继承与覆盖正确；字体替换（楷体回退）；派生标题行距与段前距明显比 Word 大

**内核抽样·edit**：与 ONLYOFFICE 一致：选中层级 2 段落改字体为 Andale Mono，右键 → 格式化为样式 → 更新样式，派生的层级 3 随之变化；没有修改样式对话框

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C03/p01.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/euro-office/C03/edit/C03-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：继承与覆盖正确；字体替换；派生标题行距比 Word 大；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：选中层级 2 段落改字体为黑体，右键 → 格式化为样式 → 更新样式；派生的层级 3 随之变为黑体。没有修改样式对话框，只能“按所选内容更新样式”

**导出核对**（保留）：“继承层级2”的样式字体改为 黑体+黑体，派生的“继承层级3”随之变化

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：继承与覆盖正确；字体替换：楷体回退为黑体类；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 仅保留）：样式列表（Normal、Heading 1、Heading 2、Probe Title、Probe Check、派生标题、继承层级 1、继承层级 2、继承层级 3、无基准样式）只能套用样式，右键与格式菜单都没有“修改样式”入口，无法修改中间层级样式的字体

**导出核对**（未体现）：标题1/继承层级各组的生效字体都未变

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：继承与覆盖正确；字体替换：楷体回退为黑体类；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 可编辑）：set /styles/21（继承层级 2）font.ea=黑体，基于它的继承层级 3 随之变为黑体

**导出核对**（保留）：“继承层级2”的样式字体改为 Times New Roman+黑体，派生的“继承层级3”随之变化

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C03/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：继承与覆盖基本正确（层级 2 楷体加粗显示正确）；但“一级标题（标题 1）”与派生标题中文未显示加粗（与同页、同字号常规字粗细相当，仅数字加粗）；字体替换：楷体回退为黑体类；派生标题行距比 Word 大；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 仅保留）：开始选项卡 Heading 下拉只能套用 Normal/Title/Heading 1–5，菜单、右键与面板均无新建或修改样式定义的入口

**导出核对**（未体现）：标题1/继承层级各组的生效字体都未变

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C03/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：继承与覆盖正确；派生标题与继承层级行距比 Word 大约两成；Word 视图不分页，导出丢失段前分页；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 仅保留）：样式继承显示基本正确，可在周围输入；但“开始”只有段落/一级至六级标题的节点类型下拉，没有修改样式定义的入口，无法改中间层级样式字体

**导出核对**（未体现）：标题1/继承层级各组的生效字体都未变

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C03/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-01-after.webp)

[← C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md) · [C03-02 文档默认格式与正文样式 →](https://quirekit.github.io/docx-bench/probes/C03-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
