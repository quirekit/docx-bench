# C02-01 对齐方式

> HTML: https://quirekit.github.io/docx-bench/probes/C02-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md

C02 段落 · 常用

- **显示看什么**: 左、居中、右、两端、分散对齐
- **编辑操作**: 把居中段落改为分散对齐
- **测试文件**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C02-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 不可用 | 部分 | 部分 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 不可用 | 部分 | 部分 |
| [JitWord](#jitword) | 偏差 | 可编辑 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：对齐均生效；分散对齐末行把英文拆成字母撑开（界面行距正常，PDF 行距放大只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C02/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左/中/右/两端/分散对齐均与 Word 一致，分散对齐末行按单词撑开；编辑导出仅在本探针标题末尾出现【已编辑】

**编辑操作**（界面判定 可编辑）：开始 → 分散对齐把居中段落改为分散对齐，显示正确

**导出核对**（保留）：居中段的对齐为 distribute

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C02/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各种对齐生效；分散对齐末行把英文单词拆成字母撑开（Word 保持单词完整）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：开始 → 分散对齐按钮把居中段落改为分散对齐，导出 jc=distribute

**导出核对**（保留）：居中段的对齐为 distribute

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C02/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 可编辑）：开始 → 分散对齐按钮，导出段落 jc 为 distribute

**导出核对**（保留）：居中段的对齐为 distribute

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C02/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：往返后首行断行位置略有变化（行尾标点溢出设置变化）

**编辑操作**（界面判定 可编辑）：Format → Paragraph → Alignment：居中段改为 Justified 并把末行设为 Justified，即分散对齐

**导出核对**（保留）：居中段的对齐为 distribute

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：左、中、右、两端对齐正确；分散对齐末行把英文拆成字母逐个撑开（Word 按单词分散）；往返后两端对齐首行断行位置略变

**编辑操作**（界面判定 可编辑）：快捷键 ⌘⇧J 把居中段落改为分散对齐，显示正确；功能区和段落对话框的对齐下拉都没有分散对齐，只能靠快捷键

**导出核对**（保留）：居中段的对齐为 distribute

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左/中/右/单行分散均正确；两端对齐段首行未撑满到右边界（呈左对齐），且未压缩标点导致每行比 Word 少排一字；分散对齐末行把英文单词拆成字母逐个撑开；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：开始 → 分散对齐按钮把居中段落改为分散对齐，末行也拉满，生效

**导出核对**（保留）：居中段的对齐为 distribute

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：分散对齐未生效：多行段落末行与单行短段落按左对齐显示；往返：分散对齐被改为两端对齐，末行与单行短段落不再分散排列

**内核抽样·edit**：与 ONLYOFFICE 一致：开始选项卡与段落高级设置 → 对齐只有左、中心、右、两端对齐，没有分散对齐；原分散对齐短句未撑满

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C02/p01.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p01.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C02/edit/C02-01-before.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 不可用 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：分散对齐未生效：末行与单行短段落按左对齐显示；往返：分散对齐丢失

**编辑操作**（界面判定 不可用）：开始选项卡与段落高级设置 → 对齐只有左、中心、右、两端对齐，没有分散对齐，无法把居中段落改为分散对齐；原有分散对齐段落按两端对齐显示，单行短段落没有撑满

**导出核对**（未体现）：居中段的对齐为 center，不是分散对齐

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p01.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 部分）：工具栏对齐下拉与段落对话框只有Left/Centered/Right/Justified，没有分散对齐，只能把居中段改为两端对齐（Justified）

**导出核对**（未体现）：居中段的对齐为 both，不是分散对齐

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：对齐均生效；分散对齐末行把英文拆成字母逐个撑开；单倍行距偏紧（见 C02-03）；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 可编辑）：set 段落 align=distribute，居中段落改为分散对齐

**导出核对**（保留）：居中段的对齐为 distribute

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C02/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 不可用 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：分散对齐未生效：末行与单行短段落按左对齐显示；往返后分散对齐丢失变为左对齐；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 不可用）：分散对齐被显示成两端对齐，开始选项卡只有左/中/右/两端四种对齐、无分散对齐入口，导出也丢掉了对齐值

**导出核对**（未体现）：居中段的对齐为 center，不是分散对齐

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C02/p01.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p01.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：左/中/右/两端/单行分散均正确；分散对齐末行把英文单词拆成字母逐个撑开（Word 以单词为单位）；Word 视图不分页，导出丢失段前分页；编辑导出“【已编辑】”只出现在本探针标题末尾

**编辑操作**（界面判定 可编辑）：光标置于居中段落，“开始 → 文字对齐”下拉选分散对齐，显示与导出 jc=distribute 正确

**导出核对**（保留）：居中段的对齐为 distribute

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-01-after.webp)

[← C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md) · [C02-02 缩进 →](https://quirekit.github.io/docx-bench/probes/C02-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
