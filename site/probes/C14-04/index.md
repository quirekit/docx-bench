# C14-04 双行合一

> HTML: https://quirekit.github.io/docx-bench/probes/C14-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C14-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md

C14 中文特殊排版 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改双行合一的文字与括号
- **测试文件**: [documents/probes/docx/C14-中文特殊排版.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C14-04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 缺失 | 不可用 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 错误 | — | 保留 | 待复核 |
| [LibreOffice](#libreoffice) | 正确 | — | 部分 | — |
| [WordCraft](#wordcraft) | 缺失 | — | 保留 | — |
| [GenOffice](#genoffice) | 错误 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 缺失 | — | 丢失 | — |
| [ONLYOFFICE](#onlyoffice) | 缺失 | — | 丢失 | 丢失 |
| [docx-editor](#docx-editor) | 缺失 | 不可用 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 缺失 | — | 保留 | 保留 |
| [Univer](#univer) | 缺失 | — | 丢失 | 丢失 |
| [JitWord](#jitword) | 缺失 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致，括号略大（字体替换）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C14/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：双行合一未生效，文字按单行普通文字显示，括号也未显示

**编辑操作**（界面判定 不可用）：双行合一文字可直接改写且保留属性，但显示为普通单行文字，没有双行合一及括号的设置入口。

*QuireKit Classic 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C14/p04.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四种括号的双行合一与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C14/p04.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 待复核

**显示与往返**：双行合一的两行文字被叠印在同一行内无法辨认，括号按正文字号单行显示；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分）

*MROffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C14/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：显示正确；往返后花括号组被拆成两段（ABCD 与“双行”分开）

*LibreOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p04.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：双行合一未生效，按单行普通文字显示且括号丢失；往返：双行合一与括号保留

*WordCraft 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p04.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：双行合一的两行文字被上下拉开，分别排到正文行的上方与下方，中间留空；括号按正文字号单行显示未包住两行，四行的行距被撑大近一倍；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C14/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：双行合一未生效，四组均按单行普通文字显示且括号消失；往返：双行合一丢失，括号消失，变成单行普通文字

*Euro-Office 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C14/p04.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：双行合一未生效，按单行普通文字显示；往返：双行合一丢失，变成单行

*ONLYOFFICE 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p04.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p04.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p04.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：双行合一未生效，文字按单行显示、括号也未显示

**编辑操作**（界面判定 不可用）：双行合一不生效，文字按单行显示、括号也不显示；文字改动可以输入，但没有双行合一入口，无法修改括号

*docx-editor 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p04.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：双行合一未生效，文字按单行显示、括号也未显示

*OfficeCLI 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C14/p04.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：双行合一未生效，文字按单行显示、括号也未显示；往返后双行合一丢失，变成普通文字

*Univer 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C14/p04.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p04.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p04.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：双行合一未生效，文字按单行显示、括号未显示；往返后双行合一丢失，变成普通文字

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

[← C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) · [C14-05 合并字符 →](https://quirekit.github.io/docx-bench/probes/C14-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
