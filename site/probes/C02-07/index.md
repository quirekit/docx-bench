# C02-07 分页控制

> HTML: https://quirekit.github.io/docx-bench/probes/C02-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md

C02 段落 · 常用

- **显示看什么**: 孤行控制、与下段同页、段中不分页、段前分页
- **编辑操作**: 开关“与下段同页”和“段中不分页”，给一段加段前分页
- **测试文件**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C02-07.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 部分 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 待复核 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C02/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C02/p08.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C02/p09.webp)
- ![WPS 桌面版 p10](https://quirekit.github.io/docx-bench/img/wps/C02/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段前分页、孤行控制、与下段同页、段中不分页均与 Word 一致

**编辑操作**（界面判定 可编辑）：格式设置 → 段落 → 分页：关闭“与下段同页”、打开“段中不分页”，并给一段勾选“段前分页”，分页随之变化

**导出核对**（保留）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 1 处

*QuireKit Classic 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C02/p07.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C02/p08.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C02/p09.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C02/p10.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-07-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：右侧段落面板取消“与下段同页”并勾选“段中不分页”“段前分页”，导出 keepLines 与 pageBreakBefore 生效

**导出核对**（部分）：与下段同页切换 0 处，段中不分页切换 1 处，新增段前分页 1 处

*WPS 网页版 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C02/p07.webp)
- ![WPS 网页版 p08](https://quirekit.github.io/docx-bench/img/kdocs/C02/p08.webp)
- ![WPS 网页版 p09](https://quirekit.github.io/docx-bench/img/kdocs/C02/p09.webp)
- ![WPS 网页版 p10](https://quirekit.github.io/docx-bench/img/kdocs/C02/p10.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段前分页、孤行控制、与下段同页、段中不分页均与 Word 一致；软回车前的行未像 Word 那样两端撑开

**编辑操作**（界面判定 可编辑）：段落对话框“换行和分页”取消与下段同页、段中不分页，给“填充行 10”勾选段前分页，导出 keepNext、keepLines 已去掉，pageBreakBefore 已写入

**导出核对**（保留）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 1 处

*MROffice 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C02/p07.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C02/p08.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C02/p09.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C02/p10.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-07-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：往返后中西文间多出空隙，分页不变

**编辑操作**（界面判定 可编辑）：Format → Paragraph → Text Flow：勾选 Keep with next paragraph、取消 Allow to split（段中不分页）、Insert 段前分页，界面即时分页

**导出核对**（部分）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 0 处

*LibreOffice 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p08.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p09.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p10.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：段前分页、孤行控制、与下段同页、段中不分页均正确；两端对齐时把多余空白集中在数字两侧空格处

**编辑操作**（界面判定 可编辑）：段落对话框 → 换行和分页：给说明段勾选与下段同页、段中不分页、段前分页，段落随即移到下一页

**导出核对**（保留）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 1 处

*WordCraft 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p08.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p09.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p10.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-07-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段前分页、孤行控制、与下段同页、段中不分页均与 Word 一致；Word 把带换行符的两端对齐行撑满，GenOffice 未撑开；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：右键 → 段落… → 换行和分页：取消“与下段同页”和“段中不分页”，给“填充行 20”勾“段前分页”，版面随之重排，导出为 keepNext/keepLines val=0 与 pageBreakBefore

**导出核对**（保留）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 1 处

*GenOffice 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C02/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C02/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C02/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C02/p10.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-07-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：分页控制与 Word 一致；两端对齐时多余空白集中在数字两侧的空格处，与 Word 逐字均分不同

*Euro-Office 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C02/p07.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C02/p08.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C02/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C02/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：分页控制正确；探针段落两端对齐时把多余空白集中在数字两侧的空格处，与 Word 逐字均分不同；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键 → 段落高级设置 → 换行符和分页符：取消一段的“与下段同页”和另一段的“段中不分页”，并给“填充行 10”勾选段前分页，分页随之重排

**导出核对**（保留）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 1 处

*ONLYOFFICE 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p07.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p08.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p10.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-07-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段前分页、孤行控制、与下段同页、段中不分页均与 Word 一致

**编辑操作**（界面判定 可编辑）：在段落对话框“Pagination”关闭“Keep with next”（原 true）、关闭“Keep lines together”（原 true，之后该段拆在第 10/11 页），给“填充行 10”勾选“Page break before”（回读 true）

**导出核对**（保留）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 1 处

*docx-editor 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p07.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p08.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p09.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p10.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段前分页生效；预览行高略大使分页整体后移，孤行控制、与下段同页、段中不分页三段未落在页边界，无法从页面核对

**编辑操作**（界面判定 可编辑）：set 段落 keepNext=false 关闭“与下段同页”、keepLines=false 关闭“段中不分页”（=true 可再打开），pageBreakBefore=true 给“填充行 05”加段前分页

**导出核对**（保留）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 1 处

*OfficeCLI 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C02/p07.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C02/p08.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C02/p09.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C02/p10.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-07-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段前分页、孤行控制、与下段同页、段中不分页均与 Word 一致

**编辑操作**（界面判定 仅保留）：分页控制属性能保留，但段落设置无与下段同页、段中不分页、段前分页开关；Insert → Breaks 也没有分页符

**导出核对**（未体现）：与下段同页切换 0 处，段中不分页切换 0 处，新增段前分页 0 处

*Univer 显示 (p07-p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C02/p07.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C02/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C02/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C02/p10.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：Word 视图不分页，段前分页、孤行控制、与下段同页、段中不分页均无从体现；导出丢失段前分页、与下段同页、段中不分页，且“段中不分页”段落被写成两端对齐后在 Word 中各行被拉开

**编辑操作**（界面判定 不可用）：连续视图不分页，段前分页、孤行控制、与下段同页、段中不分页都无从体现；段落缩进、行距等面板也没有这些开关

**导出核对**（部分）：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 0 处

*JitWord 显示 (p03-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C02/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C02/p05.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p03.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-07-after.webp)

[← C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) · [C02-08 首字下沉与悬挂 →](https://quirekit.github.io/docx-bench/probes/C02-08/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
