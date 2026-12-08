# C01-13 主题字体与主题颜色

> HTML: https://quirekit.github.io/docx-bench/probes/C01-13/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-13/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md

C01 字符格式 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 把主题颜色文字改为另一主题色，主题字体改为另一主题字体
- **测试文件**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C01-13.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 部分 | 部分 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | — | 保留 | 保留 |
| [Univer](#univer) | 正确 | — | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | — | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题颜色正确；字体替换；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C01/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题颜色正确；字体替换：主题字体“等线 Light”缺失，英文回退为衬线 Times 类字形

**编辑操作**（界面判定 部分）：字体颜色与字体只能选固定颜色/字体：改成了蓝色与 Noto 宋体，但颜色板和字体列表都没有主题颜色、主题字体，不能改为另一主题色或主题字体

*QuireKit Classic 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C01/p13.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题颜色正确；主题标题字体被替换；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WPS 网页版 p13](https://quirekit.github.io/docx-bench/img/kdocs/C01/p13.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题颜色正确；字体替换：主题字体“等线 Light”显示为常规粗细无衬线字形

*MROffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C01/p13.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：主题颜色正确；字体替换：界面中主题字体中文为宋体类、英文为衬线字形

*LibreOffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p13.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：主题颜色正确；字体替换：主题标题字体中文显示为黑体类、西文为无衬线

*WordCraft 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p13.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题颜色正确；字体替换：主题字体“等线 Light”缺失，中文回退为宋体类、英文回退为无衬线字形；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C01/p13.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：主题颜色正确；字体替换：主题标题字体中文回退为宋体类、英文为无衬线体

*Euro-Office 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C01/p13.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：主题颜色正确；字体替换：中文回退为宋体类；往返：主题颜色保留，主题中文字体丢失，标题中文字形改变

*ONLYOFFICE 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p13.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p13.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p13.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题颜色正确；字体替换：主题字体“等线 Light”回退为无衬线字形

**编辑操作**（界面判定 部分）：主题颜色经字体颜色的 Theme Colors 改为 Accent 2；字体列表没有“+标题/+正文”主题字体项，只能改成具体字体

*docx-editor 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p13.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-13-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-13-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题颜色正确，主题标题字体未解析，预览直接按 Times New Roman 显示

*OfficeCLI 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C01/p13.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题颜色正确；字体替换：主题字体“等线 Light”回退为无衬线字形

*Univer 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C01/p13.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：主题字体与主题颜色显示正确；导出把主题引用写成固定颜色和字体，Word 中外观不变

*JitWord 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

[← C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md) · [C02-01 对齐方式 →](https://quirekit.github.io/docx-bench/probes/C02-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
