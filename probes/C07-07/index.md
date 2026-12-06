# C07-07 固定列宽与根据内容调整

> HTML: https://quirekit.github.io/docx-bench/probes/C07-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md

C07 表格 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 拖动列边框改列宽，切换为“根据内容调整”
- **测试文件**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C07-07.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 部分 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p11)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WPS 桌面版 p11](https://quirekit.github.io/docx-bench/img/wps/C07/p11.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：固定列宽、根据内容与根据窗口三表与 Word 一致（屏幕上有拼写检查波浪线）

**编辑操作**（界面判定 部分）：悬停列边界出现手柄可拖动改列宽，但表格设置与菜单中没有“根据内容调整”入口。

**导出核对**（部分）：列宽 [1200, 3000, 4826]→[1200, 2100, 4826]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整

*QuireKit Classic 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C07/p10.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：列边框有拖动光标但自动化拖动未生效，改用右键“列宽”输入把第 2 列加宽；“自动调整”只有适应页面宽度、平均分布行/列，没有“根据内容调整”

**导出核对**（部分）：列宽 [1200, 3000, 4826]→[1200, 3600, 4826]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整

*WPS 网页版 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WPS 网页版 p10](https://quirekit.github.io/docx-bench/img/kdocs/C07/p10.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致

**编辑操作**（界面判定 部分）：表格 → 属性 → 列改第 1 列宽度可行，拖动列边框未生效；表格 → 大小 → 最佳列宽按内容一次性调宽，没有持续的“根据内容调整”开关，导出仍为 tblLayout fixed

**导出核对**（部分）：列宽 [1200, 3000, 4826]→[3059, 2068, 3899]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整

*LibreOffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p10.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-07-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：固定列宽、根据内容与根据窗口三表与 Word 一致

**编辑操作**（界面判定 可编辑）：鼠标拖动第一列右边框把列加宽，再右键 → 自动调整 → 根据内容调整表格，导出表格宽度与单元格宽度变为 auto、固定布局取消

**导出核对**（保留）：列宽 [1200, 3000, 4826]→[4320, 2400, 4560]；布局 fixed→autofit

*MROffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C07/p10.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-07-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：固定列宽、根据内容与根据窗口调整均与 Word 一致

**编辑操作**（界面判定 可编辑）：拖动第一列右边框加宽；表布局 → 自动调整 → 根据内容自动调整，长单词列随内容加宽

**导出核对**（保留）：列宽 [1200, 3000, 4826]→[3038, 1994, 3994]；布局 fixed→autofit

*WordCraft 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p10.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-07-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：固定列宽、根据内容与根据窗口三表与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：拖动列边框可改列宽；表格布局 → AutoFit → AutoFit Contents 把固定列宽表格改为根据内容调整，长单词列随之加宽

**导出核对**（保留）：列宽 [1200, 3000, 4826]→[3045, 1995, 3990]；布局 fixed→autofit

*GenOffice 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C07/p10.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-07-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：固定列宽、根据内容与根据窗口调整均与 Word 一致

*Euro-Office 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C07/p09.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：鼠标拖动第一、二列间的边框加宽第一列；右侧表格设置勾选“根据内容自动调整大小”，固定列宽表格改为随内容调整

**导出核对**（保留）：列宽 [1200, 3000, 4826]→[1962, 2238, 4826]；布局 fixed→autofit

*ONLYOFFICE 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p10.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-07-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：固定列宽、根据内容与根据窗口三表与 Word 一致

**编辑操作**（界面判定 部分）：拖动第一列右边框改列宽（80→120px）；右键菜单与“更多”都没有“根据内容调整”

**导出核对**（部分）：列宽 [1200, 3000, 4826]→[1800, 2400, 4826]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整

*docx-editor 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p10.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：固定列宽、根据内容与根据窗口三表与 Word 一致

**编辑操作**（界面判定 部分）：set 各单元格 width 改列宽（tblGrid 随之同步），set 表格 layout=autofit 切换为根据内容调整；表格宽度不接受 auto，只能写 width=0，列宽仍按原值

**导出核对**（保留）：列宽 [1200, 3000, 4826]→[1200, 4200, 3626]；布局 fixed→autofit

*OfficeCLI 显示 (p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C07/p12.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：固定列宽、根据内容与根据窗口三表与 Word 一致

**编辑操作**（界面判定 仅保留）：固定列宽能显示，但拖动列边框未改变列宽，表格选项卡只有平均分布与列类型，无“根据内容调整”或列宽数值入口

**导出核对**（未体现）：列宽 [1200, 3000, 4826]→[1200, 3000, 4826]；布局 fixed→fixed

*Univer 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C07/p10.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：固定列宽、根据内容与根据窗口三表与 Word 一致

**编辑操作**（界面判定 部分）：拖动列边框可改列宽（第一列 2.12→3.7 cm，导出 gridCol 随之改变）；界面没有“根据内容调整/自动调整”入口

**导出核对**（部分）：列宽 [1200, 3000, 4826]→[2100, 3000, 4830]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整

*JitWord 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-07-after.webp)

[← C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) · [C07-08 浮动表格与文字环绕 →](https://quirekit.github.io/docx-bench/probes/C07-08/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
