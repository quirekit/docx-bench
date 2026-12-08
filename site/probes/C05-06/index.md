# C05-06 页面边框

> HTML: https://quirekit.github.io/docx-bench/probes/C05-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md

C05 页面与分节 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改页面边框线型与应用范围
- **测试文件**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C05-06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [WordCraft](#wordcraft) | 偏差 | — | 部分 | — |
| [GenOffice](#genoffice) | 缺失 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | — | 部分 | 部分 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | — | 保留 | 保留 |
| [Univer](#univer) | 正确 | — | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | — | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：粗细双线与位置一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WPS 桌面版 p10](https://quirekit.github.io/docx-bench/img/wps/C05/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四边边框位置、颜色与双线样式（外粗内细、外细内粗）与 Word 一致

**编辑操作**（界面判定 可编辑）：页面 → 页面边框：线型改为虚线，应用于改为“仅首页”

*QuireKit Classic 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C05/p11.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-06-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WPS 网页版 p12](https://quirekit.github.io/docx-bench/img/kdocs/C05/p12.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边框位置与颜色正确，但双线画成两条等粗细线，未区分外粗内细与外细内粗

*MROffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C05/p10.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：粗细双线与位置一致

*LibreOffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p10.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：页面边框画成粗单线，丢失外粗内细/外细内粗的双线（新材料裁掉了页面边框，按界面整页截图 p11 核对）；往返后双线保留，但度量基准由页面边缘改为正文，边框向内收缩

*WordCraft 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p11.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p11.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四周深蓝色双线页面边框完全未显示；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：边框位置与颜色正确，但粗细双线显示为单线（新材料裁掉了页面边框，按界面整页截图 p10 核对）

*Euro-Office 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C05/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：边框位置与颜色正确，但显示为单线，双线样式丢失；往返：页面边框的粗细双线变成单线

*ONLYOFFICE 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p10.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p11.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p11.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：粗细双线与位置一致（四角接合略有差异）

**编辑操作**（界面判定 仅保留）：没有页面边框入口（页面设置、格式菜单、插入菜单均无）

*docx-editor 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p11.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边框显示为贴着纸边的细线，粗细双线与距页边 24 磅不符；且该节前多出一页带边框的空白页

*OfficeCLI 显示 (p16-p17)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C05/p16.webp)
- ![OfficeCLI p17](https://quirekit.github.io/docx-bench/img/officecli/C05/p17.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四边深蓝粗细双线页面边框，位置与 Word 界面一致；页面未显示背景色（见 C05-10）

*Univer 显示 (p34-p35)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Univer p34](https://quirekit.github.io/docx-bench/img/univer/C05/p34.webp)
- ![Univer p35](https://quirekit.github.io/docx-bench/img/univer/C05/p35.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页面边框不显示；往返双线页面边框保留

*JitWord 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

[← C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) · [C05-07 行号 →](https://quirekit.github.io/docx-bench/probes/C05-07/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
