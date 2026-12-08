# C04-02 中文编号

> HTML: https://quirekit.github.io/docx-bench/probes/C04-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md

C04 编号与列表 · 常用

- **显示看什么**: 一、 / （一） / 1. / （1） / ①
- **编辑操作**: 把一级编号格式改为“第一、”，修改起始值
- **测试文件**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C04-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 偏差 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 可编辑 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编号格式与位置一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C04/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五级中文编号格式正确，但第二级（一）与第四级（1）编号后文字起点比 Word 靠左约 8～13 磅（编号后制表位计算不同）

**编辑操作**（界面判定 可编辑）：开始 → 编号下拉 → 自定义…：编号样式改为“第%1、”、起始编号改为 3，显示“第三、”“第四、”

**导出核对**（保留）：一级编号 chineseCounting “第%1、”，起始值 3

*QuireKit Classic 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：中文编号显示正确；开始 → 编号下拉只有预设编号，右键只有重新编号/继续编号/撤销自动编号，没有自定义编号格式与起始值入口

**导出核对**（未体现）：一级编号 chineseCounting “%1、”，起始值 1

*WPS 网页版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C04/p02.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：开始 → 编号下拉“定义新编号格式…”选一, 二, 三，前文字填“第”、后文字“、”，起始值 2，显示“第二、”，导出带 startOverride 2

**导出核对**（保留）：一级编号 chineseCounting “第%1、”，起始值 2

*MROffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C04/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：编号格式正确，但第一级“一、”后多出约 20 磅制表间隔，“总则”“职责”明显右移

**编辑操作**（界面判定 可编辑）：Format → Bullets and Numbering → Customize：一级编号加前缀“第”成“第一、”式，起始值改为 3，显示“第三、”

**导出核对**（保留）：一级编号 chineseCountingThousand “第%1、”，起始值 3

*LibreOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：编号格式正确，但第一级“一、”后多出一个制表间隔，“总则”“职责”明显右移

**编辑操作**（界面判定 部分）：多级列表 → 定义新的多级列表：一级格式改为“第%1、”、起始编号改为 3，当前段显示“第三、”；但只作用于当前段，同列表的“二、职责”仍为原格式，列表被拆开；编号样式下拉没有中文数字

**导出核对**（保留）：一级编号 chineseCounting “第%1、”，起始值 3

*WordCraft 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五级中文编号格式与位置一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：开始 → 编号 → 定义新的编号格式：可选中文数字、设起始值 2、格式“第%1、”，但只作用于当前段（另起新列表、缩进变化），同级“二、职责”未随之变为“第三、”

**导出核对**（保留）：一级编号 chineseCounting “第%1、”，起始值 2

*GenOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：一、/（一）/1./（1）/① 格式与位置一致；行距偏紧（文档网格）

*Euro-Office 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C04/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：一、/（一）/1./（1）/① 格式与位置一致；行距偏紧（文档网格）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：开始 → 编号下拉 → 列表设置：数字格式改为“第一、”；右键 → 设置编号值把起始值改为 3，后续一级编号随之变为第四、

**导出核对**（保留）：一级编号 chineseCounting “第%1、”，起始值 3

*ONLYOFFICE 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：编号只有项目符号/编号开关与增减缩进，没有定义编号格式或设置起始值的入口（右键菜单与“更多 → List formatting”均无），无法改为“第一、”

**导出核对**（未体现）：一级编号 chineseCounting “%1、”，起始值 1

*docx-editor 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编号格式正确，但第一级伸入左边距、各级缩进与 Word 不同，编号后为窄空格

**编辑操作**（界面判定 可编辑）：set /numbering/abstractNum[@id=1]/level[0] lvlText=第%1、 start=3，一级编号改为“第三、”起

**导出核对**（保留）：一级编号 chineseCounting “第%1、”，起始值 3

*OfficeCLI 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C04/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第五级 ①② 显示为普通数字 1、2；第一级“一、”后多出制表间隔

**编辑操作**（界面判定 仅保留）：中文编号能显示，但开始选项卡编号下拉只有 6 个西文预设，无“第一、”格式和起始值设置，右键也无编号选项

**导出核对**（未体现）：一级编号 chineseCounting “%1、”，起始值 1

*Univer 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C04/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五级中文编号格式正确，但第二级（一）与第四级（1）编号和文字比 Word 靠左约 12～22 磅

**编辑操作**（界面判定 可编辑）：“开始 → 编号下拉 → Word 编号设置”把一级模板改为“第%1、”、起始值改 3 并应用，显示“第三、”“第四、”，导出 lvlText/start 正确

**导出核对**（保留）：一级编号 chineseCounting “第%1、”，起始值 3

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-02-after.webp)

[← C04-01 多级列表](https://quirekit.github.io/docx-bench/probes/C04-01/index.md) · [C04-03 标题编号与标题样式关联 →](https://quirekit.github.io/docx-bench/probes/C04-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
