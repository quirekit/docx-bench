# C15-04 嵌入 Excel 对象

> HTML: https://quirekit.github.io/docx-bench/probes/C15-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C15-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md

C15 控件与对象 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 双击嵌入 Excel 对象修改数据，或至少能选中、移动
- **测试文件**: [documents/probes/docx/C15-控件与对象.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C15-04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 待复核 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 待复核 | 部分 | 待复核 | 待复核 |
| [WPS 网页版](#kdocs) | 待复核 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 待复核 | — | 待复核 | — |
| [MROffice](#mroffice) | 待复核 | — | 待复核 | 待复核 |
| [WordCraft](#wordcraft) | 待复核 | — | 待复核 | — |
| [GenOffice](#genoffice) | 待复核 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 待复核 | — | 待复核 | — |
| [ONLYOFFICE](#onlyoffice) | 待复核 | — | 待复核 | 待复核 |
| [docx-editor](#docx-editor) | 待复核 | 仅保留 | 待复核 | 待复核 |
| [OfficeCLI](#officecli) | 待复核 | — | 待复核 | 待复核 |
| [Univer](#univer) | 待复核 | — | 待复核 | 待复核 |
| [JitWord](#jitword) | 缺失 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 待复核 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图各方均显示；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C15/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 待复核 · 编辑: 部分 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图各方均显示

**编辑操作**（界面判定 部分）：嵌入 Excel 预览可单击选中，但双击无编辑入口、拖动不能移动，只能剪切后粘贴到下一段段首。

*QuireKit Classic 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C15/p04.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 待复核 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图正常显示；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C15/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 待复核 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: —

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图各方均显示

*LibreOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p04.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 待复核 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图显示正确

*MROffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C15/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 待复核 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: —

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图显示正常，往返后预览图仍在

*WordCraft 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p04.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 待复核 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图显示正确；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C15/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 待复核 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: —

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图正常显示；往返：预览图保留，但探针无真实嵌入工作簿

*Euro-Office 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C15/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 待复核 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；当前预览图各方均显示；往返：探针尚未在 Word 中手工制作

*ONLYOFFICE 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p04.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 待复核 · 编辑: 仅保留 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；按同类判定记为待复核

**编辑操作**（界面判定 仅保留）：嵌入对象显示为预览图，单击不能作为对象选中（“更多”菜单没有图片项）；拖动不能移动；没有双击编辑工作簿的入口（探针只带预览图，本身不可编辑）

*docx-editor 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p04.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 待复核 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；按同类判定记为待复核

*OfficeCLI 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C15/p04.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实嵌入工作簿；按同类判定记为待复核

*Univer 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C15/p04.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：探针尚未含真实嵌入工作簿，但对象预览图也未显示（只留空白）；导出不含预览图，往返后丢失

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

[← C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) · [C15-05 嵌入字体 →](https://quirekit.github.io/docx-bench/probes/C15-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
