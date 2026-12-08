# C08-05 预设形状与填充线条

> HTML: https://quirekit.github.io/docx-bench/probes/C08-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md

C08 图片与绘图 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改形状填充色、线型，在形状内输入文字
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 错误 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 错误 | 部分 | 部分 | — |
| [GenOffice](#genoffice) | 错误 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 部分 | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | 部分 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C08/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：渐变填充与图案填充显示为空白，“渐变填充”文字缺失，箭头阴影缺失，星形双线边框显示为粗单线

**编辑操作**（界面判定 可编辑）：选中形状后用工具条改填充色与虚线线型，“编辑文字”在形状内输入文字，结果正确。

**导出核对**（保留）：形状 8→8 个；改变：填充、线型、文字

*QuireKit Classic 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：选中形状点编辑打开右侧属性面板，填充改绿色、线条改虚线，双击形状输入文字，导出 00B050、dash 与文字

**导出核对**（保留）：形状 8→8 个；改变：填充、线型、文字

*WPS 网页版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C08/p06.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：八种形状的填充、线型与阴影一致；形状内文字显示为粗体无衬线字（原文件未设加粗，Word 为常规粗细，按字体替换记录），“无填充”三角形文字未被裁剪

**编辑操作**（界面判定 可编辑）：选中矩形后形状格式 → 形状填充下拉选红色、形状轮廓 → 虚线选“短划线”，双击形状可在形状内输入文字，导出 solidFill FF0000、prstDash dash，形状文字为“纯色填充（新）”

**导出核对**（保留）：形状 8→8 个；改变：填充、线型、文字

*MROffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C08/p05.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：星形双线边框显示为粗单线；往返后星形边框同样变为粗单线

**编辑操作**（界面判定 可编辑）：点形状文字后按 Esc 选中形状，右键 → 区域改绿色填充、线条改长点线 0.1 cm；双击三角形在其文本框末尾输入“（已改）”（文本框固定大小，文字溢出显示红色箭头）

**导出核对**（保留）：形状 8→8 个；改变：填充、线型、文字

*LibreOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p05.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：椭圆斜线图案填充显示为纯红，云形显示为椭圆，五角星双线边框显示为粗单线；往返后这三处同样丢失

**编辑操作**（界面判定 部分）：形状格式 → 形状填充改深绿、设置形状格式改 3 磅虚线轮廓；已有文字的形状可双击加字，但无字的心形没有“添加文字”入口，双击后打字会把整个嵌入形状替换掉

**导出核对**（保留）：形状 8→8 个；改变：填充、线型、文字

*WordCraft 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p05.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p05.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：八个嵌入形状每个独占一行竖排；渐变与斜线图案填充显示为纯色，三角形虚线与云形点线显示为实线，箭头阴影缺失；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：选中形状 → 形状格式：形状填充改绿色、形状轮廓改红色、粗细改 3 磅，双击形状可在形状内追加文字，导出均保留；轮廓只有颜色与粗细，没有虚线线型选项

**导出核对**（保留）：形状 8→8 个；改变：填充、线型、文字

*GenOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：五角星 4.5 磅双线边框显示为粗单线；椭圆斜线图案变为更密的深色网格；三角形内文字折成两行

*Euro-Office 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C08/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：星形 4.5 磅双线边框显示为粗单线，其余正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：单击心形选中，右侧形状设置把填充改为绿色、边框改为 1.5 磅红色虚线，再直接输入“爱心”写入形状

**导出核对**（保留）：形状 8→8 个；改变：填充、线型、文字

*ONLYOFFICE 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p05.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：填充、渐变、图案、虚线、双线与阴影与 Word 一致

**编辑操作**（界面判定 部分）：选中形状只有缩放手柄，“更多”与右键菜单都没有填充色与线型设置；在形状内文字后输入成功

**导出核对**（部分）：形状 8→8 个；改变：文字；缺：填充、线型

*docx-editor 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：八个形状纵向堆成一列，五角星、心形、云形显示为矩形，箭头无阴影

**编辑操作**（界面判定 部分）：有文本的矩形经 /body/textbox[6] set fill/line.style/line.color 改填充与虚线、add run 输入文字；五角星（/body/shape[1]）可改填充与线型，但无文本的形状 add 文字会写出违反架构的 w:p（validate 报错），无法在其中输入文字

**导出核对**（保留）：形状 8→8 个；改变：填充、线型、文字

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C08/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：斜线图案填充显示为深青纯色，三角形虚线显示为实线，星形双线显示为粗单线，箭头阴影缺失；导出后图案、虚线与阴影丢失

**编辑操作**（界面判定 部分）：选中矩形后在 Format Shape 选项卡把填充改红、线型改点线，双击形状输入文字；填充与文字导出保留，线型导出丢失

**导出核对**（部分）：形状 8→8 个；改变：填充、文字；缺：线型

*Univer 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C08/p06.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p05.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 部分 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：七个形状竖排成一列：渐变与斜线图案填充未显示，三角形虚线显示为实线，右箭头变成矩形且无阴影，心形缺失，云形变成实线灰矩形；导出后同样丢失

**编辑操作**（界面判定 部分）：可在矩形形状内的文字后输入并保留到导出；选中形状只出现控制点，没有填充色或线型入口

**导出核对**（部分）：形状 8→7 个；改变：文字；缺：填充、线型

*JitWord 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p03.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-05-after.webp)

[← C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) · [C08-06 自由曲线与箭头 →](https://quirekit.github.io/docx-bench/probes/C08-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
