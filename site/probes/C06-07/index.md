# C06-07 页眉边框线与距边界距离

> HTML: https://quirekit.github.io/docx-bench/probes/C06-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md

C06 页眉页脚与页码 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改页眉边框线与页眉距边界距离
- **测试文件**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C06-07.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 部分 | 部分 | 部分 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：边框与距边界距离一致（位置下移约 4 磅）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WPS 桌面版 p14](https://quirekit.github.io/docx-bench/img/wps/C06/p14.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页眉页脚距边界正确，页眉深蓝双线下边框正确（页眉区按编辑界面惯例淡显）

**编辑操作**（界面判定 部分）：页眉工具条“距顶端”可改距离，但打开“边框与底纹”或右键都会退出页眉编辑，无法修改页眉边框线。

**导出核对**（部分）：页眉边框 未变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→1134

*QuireKit Classic 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C06/p14.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；页眉页脚在编辑视图中按惯例淡化显示，双线与单线边框位置正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：页眉横线由双线改为虚线、页面设置页眉边距 1→2 厘米，导出 bottom=dashed 与 header=1134

**导出核对**（保留）：页眉边框 已变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'dashed', '4', '1f3864'), ('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→1134

*WPS 网页版 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WPS 网页版 p14](https://quirekit.github.io/docx-bench/img/kdocs/C06/p14.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-07-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页眉双线下边框、页脚单线上边框与距边界距离一致

**编辑操作**（界面判定 可编辑）：Format → Page Style → Page 上边距（页眉距边界）由 1 cm 改为 1.5 cm；在页眉段落用 Format → Paragraph → Border 把双线下边框改为红色

**导出核对**（保留）：页眉边框 已变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('bottom', 'double', '6', 'ff4000')]）；页眉距边界 567→850

*LibreOffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p14.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-07-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页眉深蓝双线下边框、页脚单线上边框与距边界 1 cm 一致（双线画为两条细线）

**编辑操作**（界面判定 可编辑）：页眉和页脚选项卡“页眉距顶端”改为 2 厘米，开始 → 边框/底纹 → 样式把所编辑页的页眉下边框改为单线 1.5 磅；单独运行导出为 header 1134，该页页眉 pBdr bottom single sz 12

**导出核对**（无法判定）：没有 edit/export-ops.docx

*MROffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C06/p14.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页眉双线下边框、页脚单线上边框与距边界距离一致（双线略细）

**编辑操作**（界面判定 部分）：页眉中开始 → 边框 → 边框和底纹把下边框由双线改为粗线；页面设置里没有页眉/页脚距边界，距离改不了

**导出核对**（部分）：页眉边框 已变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('bottom', 'thick', '6', '1f3864')]）；页眉距边界 567→567

*WordCraft 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p14.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页眉 1 cm 与深蓝双线下边框位置正确（双线显示为两条细淡线）；页脚距页面底边约 2 cm，明显高于 Word 的 1 cm；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：页眉和页脚 → 页眉顶端距离由 1 厘米改为 2 厘米，生效并导出 header=1134；页眉边框只能用开始 → 段落边框下拉按位置设置（改为上框线后原双线下边框被替换），在页眉中格式 → 边框和底纹… 对话框整体禁用，线型与颜色无法修改

**导出核对**（保留）：页眉边框 已变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('top', 'single', '4', 'auto')]）；页眉距边界 567→1134

*GenOffice 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页眉页脚距边界与页脚单线正确，但页眉深蓝双线下边框显示为单条细线

*Euro-Office 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C06/p14.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：页眉页脚距边界正确，但页眉双线下边框显示为单条细线；往返：页眉的双线下边框变成单线

**编辑操作**（界面判定 部分）：双击页眉，页眉和页脚 → 页眉顶端距离由 28.35 改为 45 磅，页眉下移；右键页眉段落 → 段落高级设置 → 边框和填充把下框线改为 1.5 磅红色。边框只有粗细和颜色，没有双线等线型，原双线下框线显示为单线

**导出核对**（保留）：页眉边框 已变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'single', '12', 'ff0000'), ('bottom', 'single', '6', '1f3864')]）；页眉距边界 567→900

*ONLYOFFICE 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p14.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export/p14.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export-edited/p14.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页眉双线下边框、页脚单线上边框与距边界距离一致

**编辑操作**（界面判定 部分）：页眉“Options → Header distance from edge”可把页眉距边界从 0.39 改为 0.6 英寸；页眉段落边框线没有入口（段落对话框与格式菜单都无边框设置）

**导出核对**（部分）：页眉边框 未变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→864

*docx-editor 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p14.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页眉双线下边框、页脚单线上边框与距边界距离一致；节前多出空白页 p19

**编辑操作**（界面判定 可编辑）：set 页眉段落 pbdr.bottom=single;12;C00000 把深蓝双线下边框改为红色单线，set /section[9] marginHeader=1.5cm 修改页眉距边界

**导出核对**（保留）：页眉边框 已变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('bottom', 'single', '12', 'c00000')]）；页眉距边界 567→850

*OfficeCLI 显示 (p19-p20)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![OfficeCLI p19](https://quirekit.github.io/docx-bench/img/officecli/C06/p19.webp)
- ![OfficeCLI p20](https://quirekit.github.io/docx-bench/img/officecli/C06/p20.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-07-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：页眉双线下边框、页脚单线上边框与距边界距离一致

**编辑操作**（界面判定 部分）：Header & Footer 选项卡 Header top margin 37.8 改 50，导出 header=750；页眉页脚选项卡与段落设置都没有边框入口，页眉下边框线改不了

**导出核对**（部分）：页眉边框 未变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→750

*Univer 显示 (p14)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C06/p14.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：纸底显示末节页脚及其单线上边框，距边界接近 1 cm；但本节页眉及其深蓝双线下边框不显示（纸顶是首节页眉）；往返保留

**编辑操作**（界面判定 不可用）：本节页眉及其双线下边框不显示；双击页脚只进入“仅支持文字编辑”状态，没有页眉页脚边框线或距边界距离的设置

**导出核对**（未体现）：页眉边框 未变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→567

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C06/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-07-after.webp)

[← C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md) · [C07-01 横向与纵向合并 →](https://quirekit.github.io/docx-bench/probes/C07-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
