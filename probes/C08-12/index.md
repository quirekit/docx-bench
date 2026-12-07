# C08-12 VML 旧式形状

> HTML: https://quirekit.github.io/docx-bench/probes/C08-12/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-12/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md

C08 图片与绘图 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 移动或修改 VML 形状的填充色
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-12.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 缺失 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 部分 | — |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 部分 | — |
| [GenOffice](#genoffice) | 错误 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 错误 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 缺失 | 不可用 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 部分 | 丢失 | 丢失 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WPS 桌面版 p14](https://quirekit.github.io/docx-bench/img/wps/C08/p14.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 缺失 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：VML 形状未渲染，只显示“已保留的图形”占位框，并与正文重叠

**编辑操作**（界面判定 部分）：单击 VML 矩形可用“形状填充”改色，但 VML 椭圆与三角形只显示“已保留的图形”占位，无法修改。

**导出核对**（保留）：形状 5→5 个；新出现的填充色：['f5b942']；VML 位置样式改变：无（只比较 XML）

*QuireKit Classic 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C08/p12.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：选中 VML 三角形，在右侧属性面板把填充改为黄色，导出 fillcolor=#FFFF00

**导出核对**（保留）：形状 5→5 个；新出现的填充色：['ffff00']；VML 位置样式改变：['roundRect', 'line']（只比较 XML）

*WPS 网页版 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WPS 网页版 p13](https://quirekit.github.io/docx-bench/img/kdocs/C08/p13.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-12-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：浮动圆角矩形右移、阴影缺失，正文从其右侧也绕排；往返后矩形文本框移到右侧、阴影丢失

**编辑操作**（界面判定 可编辑）：VML 三角形可选中，右键 → 区域改紫色填充，导出 fillcolor="purple"

**导出核对**（保留）：形状 5→5 个；新出现的填充色：['800080']；VML 位置样式改变：无（只比较 XML）

*LibreOffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p12.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p11.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-12-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：VML 形状均显示，但矩形文本框被排到椭圆与三角形下方另起一行，浮动圆角矩形显示为直角

**编辑操作**（界面判定 可编辑）：VML 椭圆可单击选中，形状格式 → 形状填充改为绿色，导出为 00B050；导出时该椭圆由 VML 改写为 DrawingML 形状

**导出核对**（保留）：形状 5→5 个；新出现的填充色：['00b050']；VML 位置样式改变：无（只比较 XML）

*MROffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C08/p12.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-12-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：VML 矩形、椭圆渐变、三角形正确；浮动圆角矩形右移下移、阴影缺失，正文从其右侧也绕排，紫色虚线箭头显示为实线；往返后同样变化

**编辑操作**（界面判定 可编辑）：选中 VML 三角形，形状格式 → 形状填充由绿色改为深青色

**导出核对**（保留）：形状 5→5 个；新出现的填充色：['156082']；VML 位置样式改变：无（只比较 XML）

*WordCraft 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p12.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p12.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-12-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：三个 VML 形状竖排且椭圆渐变显示为纯色；紫色虚线箭头只显示“嵌入对象”占位；浮动圆角矩形移到页面下方并与正文重叠、不环绕；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：选中 VML 矩形文本框 → 形状填充选黄色，界面立即变黄；保存后导出的 v:rect 仍是 fillcolor=#deebf7，修改未写回

**导出核对**（未体现）：形状 5→5 个；新出现的填充色：无；VML 位置样式改变：无（只比较 XML）

*GenOffice 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：矩形文本框、三角形与浮动圆角矩形环绕正确；椭圆渐变为上浅下深（Word 为左浅右深），虚线箭头末端箭头偏大；往返：浮动圆角矩形的灰色阴影丢失

*Euro-Office 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C08/p12.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网页界面：VML 矩形文本框、三角形与浮动圆角矩形的环绕正确；椭圆渐变方向为上浅下深，Word 为左浅右深；虚线箭头末端箭头略大于 Word。；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：单击 VML 三角形选中，右侧形状设置把填充由绿色改为红色

**导出核对**（保留）：形状 5→5 个；新出现的填充色：['ff0000', 'ffffff']；VML 位置样式改变：无（只比较 XML）

*ONLYOFFICE 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p12.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-12-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 错误 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：矩形文本框与圆角矩形显示，椭圆与三角形只显示“Unsupported shape”占位，圆角矩形右侧正文被挤成一字宽的竖列

**编辑操作**（界面判定 仅保留）：VML 椭圆、三角形只显示“Unsupported shape”占位；VML 矩形文本框可选中，拖动后位置 {"x":96,"y":193,"w":203,"h":75} → {"x":96,"y":193,"w":203,"h":75}；没有填充色入口

**导出核对**（未体现）：形状 5→5 个；新出现的填充色：无；VML 位置样式改变：无（只比较 XML）

*docx-editor 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p12.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：所有 VML 形状均未渲染，只剩其中的文字

**编辑操作**（界面判定 不可用）：自家 HTML 预览不渲染 VML 形状（显示维度为缺失），打开确认后未做修改；VML 形状只能经通用路径读取，没有填充色等属性

**导出核对**（未体现）：形状 5→5 个；新出现的填充色：无；VML 位置样式改变：无（只比较 XML）

*OfficeCLI 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C08/p12.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 部分 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：只显示椭圆，矩形文本框与三角形缺失，矩形框文字压在标题上，圆角矩形无填充边框，虚线箭头缺失；导出后这些形状丢失

**编辑操作**（界面判定 部分）：VML 椭圆可选中，在 Format Shape 选项卡把填充改绿并拖动；填充改动导出保留，但原形状显示有误，导出也改写成 DrawingML 嵌入形状

**导出核对**（部分）：形状 5→1 个；新出现的填充色：['0da471']；VML 位置样式改变：无（只比较 XML）；改动在，但其余形状在导出中丢失

*Univer 显示 (p13)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C08/p13.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p12.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p12.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：矩形文本框、渐变椭圆、三角形、浮动圆角矩形与虚线箭头全部不显示，只剩文本框文字；导出后这些形状丢失

**编辑操作**（界面判定 不可用）：VML 矩形、渐变椭圆、三角形、浮动圆角矩形与虚线箭头都不显示，只剩文本框文字，无法移动或改填充色

**导出核对**（未体现）：导出里没有这些形状（原 5 个），形状丢失

*JitWord 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C08/p06.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p07.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p07.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-12-after.webp)

[← C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) · [C09-01 柱形图与条形图 →](https://quirekit.github.io/docx-bench/probes/C09-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
