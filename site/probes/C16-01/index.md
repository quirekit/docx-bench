# C16-01 从右到左段落与表格

> HTML: https://quirekit.github.io/docx-bench/probes/C16-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C16-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md

C16 国际化 · 冷门

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 在阿拉伯文段落中输入文字，把段落方向改为从左到右
- **测试文件**: [documents/probes/docx/C16-国际化.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C16-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 错误 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | — | 部分 | — |
| [WordCraft](#wordcraft) | 偏差 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | — | 部分 | 部分 |
| [docx-editor](#docx-editor) | 错误 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | — | 保留 | 保留 |
| [Univer](#univer) | 错误 | — | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中阿拉伯文正确连写，段落与表格方向正确（字母断开只出现在 PDF）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C16/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：RTL 段落只做了右对齐：句号跑到右端，阿拉伯文中“Word 2016/120/2026”的排列顺序错误；RTL 表格首个单元格“المنتج”仍在最左侧，列序未翻转

**编辑操作**（界面判定 可编辑）：在阿拉伯文段落中输入“جديد”，再经“格式设置 → 段落 → 文字方向”改为从左到右，段落随之左对齐排列。

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：RTL 段落右对齐、阿拉伯文连写、数字英文方向与 RTL 表格列序均与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C16/p01.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：RTL 段落方向、句号位置、阿拉伯文中数字与英文顺序及表格列序均正确；表格单元格“1 第一列”显示为“第一列 1”（单元格段落未按 RTL 排）；原样导出与原文件逐字节相同，【已编辑】只出现在首行标题末尾

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：段落方向、阿拉伯文连写、混排顺序与 RTL 表格列序正确，但表格单元格“1 第一列”显示为“第一列 1”；往返后同样为“第一列 1”

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p01.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p01.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：从右到左段落与表格列序正确，但 RTL 表格单元格内“1 第一列”显示为“第一列 1”，数字与文字顺序颠倒

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p01.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：RTL 段落右对齐、阿拉伯文连写、混排行“Word 2016/120/2026”顺序与 RTL 表格列序及“1 第一列”均与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C16/p01.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：混排行中“Word 2016”显示为“2016 Word”；从右到左表格列顺序反了（第一列在最左），单元格内“第一列 1”顺序颠倒

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C16/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：混排行中“Word 2016”显示为“2016 Word”；RTL 表格第一列在最左侧，单元格内“第一列 1”顺序颠倒；往返：从右到左段落保留，表格的从右到左方向丢失，列顺序反了

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p01.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p01.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：阿拉伯文字母未连写且相互重叠（首段与混排行），表格内阿拉伯文字母顺序颠倒；段落方向与表格方向正确；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：在阿拉伯文段落中输入“جديد”成功；“格式 → Left-to-right text”把段落方向改为从左到右（段落对话框 Direction：Right-to-left → Left-to-right）

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：段落与表格方向正确，但表格单元格“1 第一列”显示为“第一列 1”，行高偏大；编辑导出“【已编辑】”只出现在首段标题末尾

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C16/p01.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：RTL 段落按左对齐显示，希伯来文与混排行的词序错乱；RTL 表格第一列在最左侧；往返后段落正确，但表格从右到左失效、第一列移到最左侧；编辑导出“【已编辑】”只出现在首段标题末尾

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C16/p01.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p01.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p01.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：RTL 段落按左对齐显示，句号在右端，混排行“Word 2016/120/2026”顺序错误；RTL 表格第一列在最左侧；导出丢失全部 bidi/rtl/bidiVisual，往返后段落与表格均变为从左到右；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export-edited/p01.webp)

[← C15-05 嵌入字体](https://quirekit.github.io/docx-bench/probes/C15-05/index.md) · [C16-02 中日韩与拉丁、阿拉伯混排 →](https://quirekit.github.io/docx-bench/probes/C16-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
