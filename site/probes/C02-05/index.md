# C02-05 制表位

> HTML: https://quirekit.github.io/docx-bench/probes/C02-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md

C02 段落 · 常用

- **显示看什么**: 左、居中、右、小数点对齐与前导符
- **编辑操作**: 新增一个小数点对齐制表位并设前导符，删除一个制表位
- **测试文件**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C02-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 错误 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 错误 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 部分 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 仅保留 | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：对齐正确；短横线前导符画在基线、中点前导符画成句点；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C02/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左/居中/右与小数点对齐制表位正确，点、短横线、下划线、中点四种前导符均显示；前导符两端留白略多于 Word

**编辑操作**（界面判定 部分）：格式设置 → 段落 → 制表位…：能新增带点线前导符的制表位并删除一个，但对齐方式只有起始/居中/末尾，没有小数点对齐；已有小数点制表位的段落对话框不允许编辑

**导出核对**（部分）：新增制表位 [('right', 6803, 'dot')]；删除制表位 [('center', 4513, 'none')]（新增的不是带前导符的小数点制表位）

*QuireKit Classic 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C02/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：小数点对齐与四种前导符正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：视图→标尺后双击制表位打开“设置制表位”，新增 30 字符小数点对齐带点前导符制表位并删除原制表位，导出 decimal 与 leader=dot

**导出核对**（保留）：新增制表位 [('decimal', 6300, 'dot')]；删除制表位 [('decimal', 4513, 'none')]

*WPS 网页版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C02/p05.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左、中、右与小数点对齐正确；点、短横线、中点三种前导符未显示，下划线前导符画在该行下方偏低位置

**编辑操作**（界面判定 可编辑）：段落 → 制表位对话框新增 12 厘米小数点对齐、点前导符，并清除原 7.96 厘米制表位，导出 tab 为 decimal 6803、leader dot，原 4513 已删

**导出核对**（保留）：新增制表位 [('decimal', 6803, 'dot')]；删除制表位 [('decimal', 4513, 'none')]

*MROffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C02/p05.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：Format → Paragraph → Tabs：删除 1.48 cm 制表位，新增 12 cm 小数点对齐制表位并设点状前导符

**导出核对**（保留）：新增制表位 [('decimal', 6803, 'dot')]；删除制表位 [('left', 840, 'none')]

*LibreOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p05.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：左、中、右制表位与四种前导符正确，但界面中小数点对齐制表位仍按右对齐排，各数字小数点未对齐

**编辑操作**（界面判定 可编辑）：段落对话框 → 制表位：新增 12 cm 小数点对齐制表位并设点状前导符，清除 7.96 cm 居中制表位，排版随之变化

**导出核对**（保留）：新增制表位 [('decimal', 6803, 'dot')]；删除制表位 [('center', 4513, 'none')]

*WordCraft 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p05.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左/居中/右制表位与点、短横线、下划线、中点四种前导符正确；小数点对齐制表位按右对齐显示，各数字小数点未对齐；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：右键 → 段落… → 制表位…：给“数量”一段新增 10 厘米小数点对齐制表位并选点状前导符，选中原 7.96 厘米制表位点“清除”删除，均生效，导出为 decimal 5669 leader=dot（小数点制表位在界面上仍按右对齐显示，属显示问题）

**导出核对**（保留）：新增制表位 [('decimal', 5669, 'dot')]；删除制表位 [('decimal', 4513, 'none')]

*GenOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C02/p05.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：小数点对齐制表位未生效，数字紧贴标签；左、居中、右对齐与前导符正确

*Euro-Office 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C02/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：小数点对齐制表位未生效，数字紧贴标签；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 部分）：右键 → 段落高级设置 → 标签：新增 300 磅右对齐带点状前导符的制表位并删除原 225.638 磅制表位，生效；但对齐只有左、中心、右三种，没有小数点对齐，原小数点对齐制表位也无法设回

**导出核对**（部分）：新增制表位 [('right', 6000, 'dot')]；删除制表位 [('decimal', 4513, 'none')]（新增的不是带前导符的小数点制表位）

*ONLYOFFICE 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p05.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：在段落对话框“制表位”中新增 5.5 英寸小数点对齐、点状前导符制表位，并点 Clear 删除一个原有制表位（原 3 个，新增后 4 个，删除后 3 个）

**导出核对**（保留）：新增制表位 [('decimal', 7920, 'dot')]；删除制表位 [('left', 840, 'none')]

*docx-editor 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：前导符正确；左对齐与居中制表位位置右移，小数点对齐制表位未生效

**编辑操作**（界面判定 可编辑）：remove /body/p/tab[1] 删除原小数点对齐制表位，add --type tab pos=6800 val=decimal leader=dot 新增带点状前导符的小数点对齐制表位

**导出核对**（保留）：新增制表位 [('decimal', 6800, 'dot')]；删除制表位 [('decimal', 4513, 'none')]

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C02/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 仅保留 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：左/居中/右对齐与前导符正确，小数点对齐制表位未生效，数字按左对齐排；往返后小数点对齐变为左对齐

**编辑操作**（界面判定 仅保留）：制表位排版能保留，但段落设置只有对齐、缩进、间距、行距，无制表位入口，标尺也不显示

**导出核对**（未体现）：新增制表位 无；删除制表位 无

*Univer 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C02/p05.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p05.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：自定义制表位全部未生效，按默认制表位排列：居中、右对齐、小数点对齐位置错误，右对齐前导符（点、短横线、下划线、中点）均未显示；往返后制表位保留

**编辑操作**（界面判定 不可用）：自定义制表位未生效、前导符不显示；没有标尺，段落缩进面板与右键菜单也没有制表位入口，无法新增或删除制表位

**导出核对**（未体现）：新增制表位 无；删除制表位 无

*JitWord 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-05-after.webp)

[← C02-04 段前段后](https://quirekit.github.io/docx-bench/probes/C02-04/index.md) · [C02-06 段落边框与底纹 →](https://quirekit.github.io/docx-bench/probes/C02-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
