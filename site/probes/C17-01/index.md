# C17-01 限制编辑与只读推荐

> HTML: https://quirekit.github.io/docx-bench/probes/C17-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C17-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md

C17 文档级设置 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 按限制编辑设置：受限区域不可编辑；有权限时可解除限制
- **测试文件**: [documents/probes/docx/C17-文档级设置.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C17-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 待复核 | 待复核 |
| [QuireKit Classic](#classic) | 正确 | — | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 待复核 |
| [MROffice](#mroffice) | 正确 | — | 保留 | 待复核 |
| [LibreOffice](#libreoffice) | 正确 | — | 部分 | — |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 部分 | 待复核 |
| [docx-editor](#docx-editor) | 正确 | — | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | — | 保留 | 保留 |
| [Univer](#univer) | 缺失 | — | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：打开时按“建议只读”提示询问，可编辑例外区域以黄色括号标出，页面内容一致；往返：WPS 以限制编辑只读打开，未做往返

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C17/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页面内容一致，例外区域高亮；导出保留 documentProtection、writeProtection recommended 与例外区域；编辑导出未写入“【已编辑】”，即首段受只读保护拦截，其余内容未变；打开提示属行为，截图无法核对

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C17/p01.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 待复核

**显示与往返**：页面内容一致；打开即进入“文档保护模式”，例外区域高亮可编辑；往返：文档受保护，无法编辑，没有编辑后导出

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C17/p01.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 待复核

**显示与往返**：页面内容一致，例外区域有高亮；编辑时拒绝输入，遵守只读保护；原样与编辑导出均与原文件逐字节相同，保留 documentProtection、只读推荐、核心/扩展属性（Company/Manager）、主题字体与兼容模式；12-07 补测：文件为只读强制保护，产品拒绝输入，与 Word 行为一致，编辑导出无从判定，往返-编辑改记待复核

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C17/p01.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：页面内容一致；导出丢失只读推荐（writeProtection recommended），并新增“标记为最终”自定义属性

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p01.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p01.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页面内容一致；往返：限制编辑、只读推荐与例外区域设置均保留

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C17/p01.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页面内容一致，例外区域以黄色高亮标出（段末光标为界面标记）；打开提示与只读限制属行为，截图无法核对；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C17/p01.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页面内容一致（受保护状态与只读推荐提示无法从出图判定）

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C17/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 待复核

**显示与往返**：页面内容一致；保护与只读推荐设置均保留；往返：限制编辑和例外区域保留，“建议只读打开”丢失

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p01.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p01.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页面内容一致；导出保留保护、只读推荐与例外区域；编辑导出未写入“【已编辑】”，首段受只读保护拦截，其余内容未变

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p01.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页面内容一致；原样导出与原文件逐部件相同；编辑命令因文档只读保护报错未写入“【已编辑】”，编辑导出与原样导出一致

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C17/p01.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页面内容一致，例外区域以蓝色下划线标出（视为界面标记），但界面未按只读处理；导出保留保护、只读推荐与例外区域；编辑时未受只读保护限制，“【已编辑】”写入并只出现在首段标题末尾

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C17/p01.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：页面内容一致，但界面未按只读处理：编辑命令把“【已编辑】”写入受保护的首段标题；导出丢失 documentProtection、writeProtection 与例外区域；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C17/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

[← C16-03 复杂文字](https://quirekit.github.io/docx-bench/probes/C16-03/index.md) · [C17-02 兼容模式 →](https://quirekit.github.io/docx-bench/probes/C17-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
