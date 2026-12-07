# C07-05 斜线表头

> HTML: https://quirekit.github.io/docx-bench/probes/C07-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md

C07 表格 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改斜线表头的文字，删除斜线
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 缺失 | 不可用 | 丢失 | — |
| [MROffice](#mroffice) | 正确 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 缺失 | 不可用 | 丢失 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 缺失 | — | 丢失 | — |
| [ONLYOFFICE](#onlyoffice) | 缺失 | 不可用 | 丢失 | 丢失 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 缺失 | 不可用 | 丢失 | 丢失 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左上斜线与反斜线均显示；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C07/p09.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左上斜线与反斜线均显示

**编辑操作**（界面判定 部分）：斜线表头文字可改、“选择边框位置 → 清除斜线”可删斜线，但点右对齐文字末尾会变成单元格选区，改后文字被单元格右边界裁切。

**导出核对**（保留）：首格文字已改；左上斜线已删，右上斜线仍在

*QuireKit Classic 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C07/p08.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：斜线单元格内可输入文字并导出保留，但单元格浮动工具栏边框下拉和表格手柄菜单都没有斜线选项，无法删除斜线

**导出核对**（部分）：首格文字已改；左上斜线仍在，右上斜线仍在；已体现 改表头文字，缺 删除斜线

*WPS 网页版 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WPS 网页版 p08](https://quirekit.github.io/docx-bench/img/kdocs/C07/p08.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：两条斜线表头都未显示；导出后 Word 中斜线也丢失

**编辑操作**（界面判定 不可用）：斜线表头的斜线不显示，Table Properties → Borders 也没有斜线选项；表头文字可改（部门→单位），斜线删不了

**导出核对**（部分）：首格文字已改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条

*LibreOffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p08.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p08.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左上斜线与最后一行反斜线均显示，文字位置一致

**编辑操作**（界面判定 部分）：斜线表头单元格的文字可直接修改；表格边框菜单和边框/底纹对话框里的“斜下框线”只会再画一次斜线（导出 tl2br 变为 1.5 磅），没有单独去掉斜线的入口，只能对该格先“无框线”再“外侧框线”，导出 tl2br 为 nil，但四边框线粗细随之改为 1.5 磅

**导出核对**（保留）：首格文字已改；左上斜线已删，右上斜线仍在

*MROffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C07/p08.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：左上斜线与反斜线单元格两条斜线都未显示；导出丢失 tl2br/tr2bl，Word 中斜线也消失

**编辑操作**（界面判定 不可用）：左上角斜线与反斜线都没有显示，单元格只是普通文字；边框对话框也没有斜线选项，无法修改或删除斜线

**导出核对**（未体现）：首格文字未改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条

*WordCraft 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p08.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C07/reopen/export/p08.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左上斜线与反斜线均显示；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：斜线表头单元格内可直接改字（“部门”改为“部门名称”）并保留；删除斜线没有可用入口：表格设计 → 边框 → 下对角线边框只能添加（未选单元格时加到整表每一格），选中单元格后“无框线”会清掉整张表的内框线，故未保留删除斜线的结果

**导出核对**（部分）：首格文字已改；左上斜线仍在，右上斜线仍在；已体现 改表头文字，缺 删除斜线

*GenOffice 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C07/p08.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：左上斜线与反斜线两条斜线表头都未显示；往返：左上斜线与反斜线两条单元格斜线丢失

**内核抽样·edit**：与 ONLYOFFICE 一致：斜线表头的斜线未显示；右键菜单与表格高级设置 → 边框与背景都没有斜线边框

*Euro-Office 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C07/p07.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C07/reopen/export/p08.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/euro-office/C07/edit/C07-05-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：两条斜线表头都未显示；往返后 Word 中斜线仍在；往返：单元格斜线丢失

**编辑操作**（界面判定 不可用）：斜线表头的斜线未显示；表格右键菜单、表格高级设置的边框与背景中都没有斜线边框，无从修改

**导出核对**（未体现）：首格文字未改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条

*ONLYOFFICE 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p08.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p08.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p08.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左上斜线与反斜线均显示

**编辑操作**（界面判定 部分）：斜线表头文字可改（“季度”后输入成功）；“更多 → Borders”只有All borders/Outside borders/Inside borders/Top border/Bottom border/Left border/Right border/No borders/Border Color/Border Color/Border style/Border width，没有斜线，无法删除斜线

**导出核对**（部分）：首格文字已改；左上斜线仍在，右上斜线仍在；已体现 改表头文字，缺 删除斜线

*docx-editor 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p08.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左上斜线与反斜线均显示

**编辑操作**（界面判定 可编辑）：set 斜线表头单元格内 run text 把“季度”改为“月份”，set 单元格 border.tl2br=none 删除左上斜线

**导出核对**（保留）：首格文字已改；左上斜线已删，右上斜线仍在

*OfficeCLI 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C07/p10.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：左上斜线与末行反斜线都未显示；导出后斜线丢失

**编辑操作**（界面判定 不可用）：斜线表头的斜线不显示，表格选项卡与右键均无斜线或对角线边框入口

**导出核对**（未体现）：首格文字未改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条

*Univer 显示 (p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C07/p08.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p08.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p08.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：左上斜线与末行反斜线都未显示；导出斜线丢失

**编辑操作**（界面判定 不可用）：斜线表头的两条斜线都不显示，表格浮动工具条与右键也没有斜线入口

**导出核对**（未体现）：首格文字未改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条

*JitWord 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p05.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p05.webp)

[← C07-04 嵌套表格](https://quirekit.github.io/docx-bench/probes/C07-04/index.md) · [C07-06 单元格边距、垂直对齐与文字方向 →](https://quirekit.github.io/docx-bench/probes/C07-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
