# C08-06 自由曲线与箭头

> HTML: https://quirekit.github.io/docx-bench/probes/C08-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md

C08 图片与绘图 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改曲线的线条颜色与箭头样式
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [WordCraft](#wordcraft) | 错误 | — | 部分 | — |
| [GenOffice](#genoffice) | 错误 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 偏差 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | — | 保留 | 保留 |
| [Univer](#univer) | 错误 | — | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | — | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C08/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：曲线、连接线与各类箭头与 Word 一致

**编辑操作**（界面判定 部分）：可用“形状轮廓”改曲线颜色，但轮廓线型中没有箭头样式入口。

*QuireKit Classic 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C08/p06.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C08/p07.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：折线多边形、贝塞尔曲线、肘形与曲线连接线及各类箭头与 Word 一致

*MROffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C08/p06.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致

*LibreOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p06.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：贝塞尔曲线变形为折线、直线起点圆点变为箭头、左右箭头变为右箭头、弧形箭头变为灰色矩形；往返后曲线变形、左右箭头与弧形箭头同样丢失

*WordCraft 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p06.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p06.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：各对象每个独占一行竖排；红色曲线与肘形连接线末端箭头缺失，黑色直线起点圆点变成箭头，绿色虚线曲线显示为无箭头实线；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：形状与线型正确，但线端箭头明显大于 Word

*Euro-Office 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C08/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：线端箭头明显大于 Word；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p06.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：曲线、连接线与箭头均显示，但红色贝塞尔曲线形状失真

**编辑操作**（界面判定 仅保留）：可选中曲线（缩放手柄），但“更多”与右键菜单没有线条颜色与箭头样式设置

*docx-editor 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p06.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：自由曲线与连接线显示为矩形框，箭头缺失，形状纵向堆叠

*OfficeCLI 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C08/p06.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：所有箭头头部缺失，绿色虚线曲线显示为实线且方向不同；导出后箭头与虚线丢失

*Univer 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C08/p07.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p06.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p06.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：折线多边形、直线箭头、肘形连接线与绿色虚线曲线显示，但红色贝塞尔曲线、橙色左右箭头与灰色弧形箭头缺失；导出后这三个对象丢失

*JitWord 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p04.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p04.webp)

[← C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) · [C08-07 组合对象 →](https://quirekit.github.io/docx-bench/probes/C08-07/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
