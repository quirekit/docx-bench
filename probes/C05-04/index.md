# C05-04 分栏

> HTML: https://quirekit.github.io/docx-bench/probes/C05-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md

C05 页面与分节 · 常用

- **显示看什么**: 两栏、不等宽三栏、分隔线、栏中分栏符
- **编辑操作**: 把两栏改为三栏，开关分隔线，插入分栏符
- **测试文件**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C05-04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 部分 | 部分 | 部分 |
| [JitWord](#jitword) | 缺失 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：栏宽、分隔线、分栏符正确，界面中三栏节完整排在一页；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p09-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C05/p09.webp)
- ![WPS 桌面版 p10](https://quirekit.github.io/docx-bench/img/wps/C05/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两栏、分隔线、分栏符生效，但不等宽三栏第二栏文字按约 3.5 cm（第一栏宽度）折行，应为 4.59 cm，导致文字溢入第三栏

**编辑操作**（界面判定 可编辑）：页面 → 分栏：两栏改为三栏，取消分隔线；插入 → 分栏符在栏中插入分栏符

**导出核对**（保留）：栏数 2→3，分隔线 True→False，分栏符 1→2

*QuireKit Classic 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C05/p09.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；两栏、不等宽三栏与分隔线正确，但单栏标题与分栏内容被拆到两页（连续分节符另起页）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：页面→分栏→更多设置把两栏改三栏并取消分隔线，插入→分页→分栏符插入分栏符，导出 num=3 与 column break

**导出核对**（保留）：栏数 2→3，分隔线 True→False，分栏符 1→2

*WPS 网页版 显示 (p09-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS 网页版 p09](https://quirekit.github.io/docx-bench/img/kdocs/C05/p09.webp)
- ![WPS 网页版 p10](https://quirekit.github.io/docx-bench/img/kdocs/C05/p10.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：栏宽与分栏符正确，但扩散的行号压在两栏栏间文字上，且空的第三栏前多画一条分隔线

**编辑操作**（界面判定 可编辑）：Format → Columns 把两栏改为三栏并把分隔线设为实线；cmd+shift+Enter 插入分栏符，后文转入下一栏

**导出核对**（部分）：栏数 2→3，分隔线 True→True，分栏符 1→2；已体现 三栏、分栏符

*LibreOffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p08.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两栏、不等宽三栏栏宽与分栏符正确，但两组分栏的栏间分隔线均未显示

**编辑操作**（界面判定 可编辑）：布局 → 分栏 → 更多栏对话框选三栏并取消分隔线，布局 → 分隔符 → 栏插入分栏符，导出 cols num=3、无 sep，并新增一处 column 分隔符（插在光标所在行首，位于两栏段落中部）

**导出核对**（保留）：栏数 2→3，分隔线 True→False，分栏符 1→2

*MROffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C05/p08.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：两栏与不等宽三栏、分栏符正确，但空的第三栏前多画一条分隔线

**编辑操作**（界面判定 可编辑）：布局 → 栏 → 更多栏：两栏改为三栏并取消分隔线，布局 → 分隔符 → 栏在第一栏中插入分栏符，后文转入下一栏

**导出核对**（保留）：栏数 2→3，分隔线 True→False，分栏符 1→2

*WordCraft 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p09.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两栏节未平衡且右栏起点下移，左栏末两行与下方三栏节的“【三栏】第一栏宽…”文字重叠；三栏的分隔线向上伸入两栏区域；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：格式 → 分栏…：把两栏节改为三栏并取消“分隔线”；布局 → 分隔符 → 分栏符 在该节第二段插入分栏符，均生效，导出为 cols num=3（无 sep）与 column 型换行（功能区“分栏”下拉只有一/二/三栏，分隔线要从菜单栏对话框改）

**导出核对**（保留）：栏数 2→3，分隔线 True→False，分栏符 1→2

*GenOffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：两栏与不等宽三栏、分隔线、栏中分栏符一致（三栏节分隔线略长）

*Euro-Office 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C05/p08.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两栏与不等宽三栏、分隔线、分栏符一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：布局 → 列 → 自定义列：两栏改为三栏并取消分隔线；在“第三栏宽 6.33 cm”前用 布局 → 换行符 → 插入分栏符，后文移到下一栏

**导出核对**（保留）：栏数 2→3，分隔线 True→False，分栏符 1→2

*ONLYOFFICE 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p08.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两栏、不等宽三栏、分隔线、分栏符与 Word 一致

**编辑操作**（界面判定 仅保留）：没有分栏设置入口（页面设置、格式菜单均无），“插入 → Break”也没有分栏符，无法改为三栏、开关分隔线或插入分栏符

**导出核对**（未体现）：栏数 2→2，分隔线 True→True，分栏符 1→1

*docx-editor 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p09.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：分栏范围错乱：标题与说明段被排入第一栏，等宽两栏嵌在页面右侧再分栏；不等宽三栏另起一页

**编辑操作**（界面判定 可编辑）：set /section[11] columns=3 把两栏改为三栏，set sep=false 关闭分隔线（sep 未列在 help 中，columns.separator 只读），add --type pagebreak type=column 在两栏段末插入分栏符

**导出核对**（保留）：栏数 2→3，分隔线 True→False，分栏符 1→2

*OfficeCLI 显示 (p12-p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C05/p12.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C05/p13.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：产品页截图被截断，只见一栏宽约一字的窄栏，无法判定；导出后分栏宽度保留但两处栏间分隔线丢失

**编辑操作**（界面判定 部分）：右键 Section Settings 把两栏改 3 栏、Insert → Breaks → Column Break 插入分栏符，但导出仍是 2 栏且无新增分栏符；分隔线下拉无可选项，导出还丢了原有分隔线

**导出核对**（部分）：栏数 2→2，分隔线 True→False，分栏符 1→2；已体现 分栏符

*Univer 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C05/p09.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p09.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p09.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两栏、不等宽三栏、分隔线与栏中分栏符都不显示，全部按单栏排版；往返分栏保留

**编辑操作**（界面判定 不可用）：两栏、三栏与分隔线都按单栏显示；“插入 → 分栏”只会插入新的分栏布局块（已撤销），不能改本节栏数、开关分隔线或插入分栏符

**导出核对**（未体现）：栏数 2→2，分隔线 True→True，分栏符 1→1

*JitWord 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C05/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-04-after.webp)

[← C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) · [C05-05 文档网格 →](https://quirekit.github.io/docx-bench/probes/C05-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
