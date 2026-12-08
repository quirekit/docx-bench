# C08-10 艺术字

> HTML: https://quirekit.github.io/docx-bench/probes/C08-10/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-10/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md

C08 图片与绘图 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改艺术字文字与填充颜色
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-10.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 错误 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 错误 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | — | 部分 | — |
| [WordCraft](#wordcraft) | 错误 | — | 部分 | — |
| [GenOffice](#genoffice) | 错误 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 错误 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | — | 保留 | 保留 |
| [Univer](#univer) | 错误 | — | 丢失 | 丢失 |
| [JitWord](#jitword) | 错误 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：渐变与波形正确，拱形字明显缩小、弧度较小；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS 桌面版 p10](https://quirekit.github.io/docx-bench/img/wps/C08/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通粗体字

**编辑操作**（界面判定 部分）：“编辑文字”可修改艺术字文字，但“形状填充”只改文本框底色，没有修改艺术字文字填充（渐变）的入口。

*QuireKit Classic 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C08/p10.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-10-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；渐变、阴影与波形正确，拱形字明显缩小、弧度较小；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS 网页版 p11](https://quirekit.github.io/docx-bench/img/kdocs/C08/p11.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：渐变填充未显示（第一行为深灰色），拱形与波形变形生效但叠有一层模糊的未变形重影，三行均靠左而非居中

*MROffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C08/p10.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：界面：第一行渐变缺失为纯红；拱形字弧度很小并紧贴第一行；波形字被放大、几乎无波形；往返后拱形与波形形状改变

*LibreOffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p10.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p09.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：界面：第一行渐变与轮廓生效；拱形字有弧度但字形严重拉伸变形、笔画互相挤叠；波形字明显放大；往返后渐变与拱形恢复，但波形字被放大变平

*WordCraft 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p10.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p10.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：拱形与波形变形未生效，显示为普通直排字；渐变色偏暗褐，与 Word 橙到红不同；轮廓与阴影生效；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C08/p10.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：渐变与轮廓生效但字形替换为细体（字体替换）；拱形与波形有弯曲但明显弱于 Word

*Euro-Office 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C08/p10.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网页界面：渐变填充与轮廓生效（缺黑体，字形替换为细体）；拱形与波形有弯曲但明显弱于 Word；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p10.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通彩色粗体字

**编辑操作**（界面判定 部分）：艺术字文字可修改（输入成功），工具栏字体颜色能改文字颜色，但渐变、轮廓、阴影与变形本身不显示，也没有艺术字填充/效果入口

*docx-editor 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p10.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-10-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第一行显示渐变，但拱形与波形变形未生效，后两行为普通粗体字

*OfficeCLI 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C08/p10.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通彩色粗体字；导出后艺术字效果丢失

*Univer 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C08/p11.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p10.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p10.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通彩色粗体字；导出后艺术字效果丢失

*JitWord 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p06.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p06.webp)

[← C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md) · [C08-11 绘图画布 →](https://quirekit.github.io/docx-bench/probes/C08-11/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
