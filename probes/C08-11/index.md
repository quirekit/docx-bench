# C08-11 绘图画布

> HTML: https://quirekit.github.io/docx-bench/probes/C08-11/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-11/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md

C08 图片与绘图 · 冷门

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 在绘图画布中移动一个形状，连接线随之调整
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-11.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 仅保留 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [MROffice](#mroffice) | 正确 | — | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | — | 部分 | — |
| [GenOffice](#genoffice) | 错误 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | — | 部分 | 部分 |
| [docx-editor](#docx-editor) | 缺失 | 不可用 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | — | 保留 | 保留 |
| [Univer](#univer) | 偏差 | — | 部分 | 部分 |
| [JitWord](#jitword) | 正确 | — | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C08/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：画布、底色、形状、连接线与画布内图片均正确；形状内文字为无衬线字形（字体替换）

**编辑操作**（界面判定 仅保留）：绘图画布只能整体选中，无工具条，双击也不能选中其中的形状移动。

*QuireKit Classic 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C08/p11.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-11-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WPS 网页版 p12](https://quirekit.github.io/docx-bench/img/kdocs/C08/p12.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致

*LibreOffice 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p11.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：画布底色、边框、三个流程图形状、连接线与图片一致；形状内文字显示为粗体（原文件未设加粗，按字体替换记录）

*MROffice 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C08/p11.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：画布底色、边框、连接线与图片正确，但“开始”“结束”的终止符形状显示为圆角矩形；往返后形状同样变为圆角矩形

*WordCraft 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p11.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p11.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：画布浅灰底色与边框缺失，三个形状竖排堆叠，两条连接线脱离形状落在下方，画布内图片缺失；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：画布内对象正确，画布浅灰底色与灰色边框未显示；往返：画布浅灰底色与灰色边框丢失

*Euro-Office 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C08/p11.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p11.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：画布内对象正确，画布浅灰底色与边框未显示；往返：画布的底色和边框丢失

*ONLYOFFICE 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p11.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p11.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p11.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：画布只显示“Unsupported drawing canvas”占位框

**编辑操作**（界面判定 不可用）：绘图画布只显示“Unsupported drawing canvas”占位框，其中形状无法显示与选中

*docx-editor 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p11.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-11-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：画布显示为一整块蓝色“开始”矩形，其余形状、连接线与图片缺失

*OfficeCLI 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C08/p11.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：画布、底色、形状与图片正确，但两条连接线缺少箭头；导出后箭头丢失

*Univer 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C08/p12.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p11.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p11.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：画布底色、边框、三个形状、两条带箭头连接线与图片与 Word 一致

*JitWord 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C08/p06.webp)

[← C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md) · [C08-12 VML 旧式形状 →](https://quirekit.github.io/docx-bench/probes/C08-12/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
