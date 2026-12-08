# C01-06 字符间距与缩放

> HTML: https://quirekit.github.io/docx-bench/probes/C01-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md

C01 字符格式 · 常用

- **显示看什么**: 加宽 3 磅、紧缩 1 磅、缩放 200% 与 50%
- **编辑操作**: 把加宽 3 磅改为紧缩 1 磅，把缩放 200% 改为 150%
- **测试文件**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C01-06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 错误 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 部分 | 部分 | 部分 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 错误 | 部分 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C01/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：格式设置 → 文本 → 字符间距输入 -1 磅、字符缩放输入 150%，显示随之改变

**导出核对**（部分）：加宽行间距 ['60']（要 -20），缩放行 ['150']（要 150）

*QuireKit Classic 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C01/p06.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：右侧文本面板缩放下拉 200%→150% 正确，但字符间距紧缩只能按厘米两位小数输入，最小 0.04 厘米导出为紧缩 1.15 磅而非 1 磅

**导出核对**（部分）：加宽行间距 ['-23']（要 -20），缩放行 ['150']（要 150）

*WPS 网页版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C01/p06.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：字体对话框高级页把字符间距填 -1 磅（紧缩）、对“缩放文字 Scale”把缩放填 150%，导出 spacing 为 -20、w 由 200 改为 150

**导出核对**（保留）：加宽行间距 ['-20']（要 -20），缩放行 ['150']（要 150）

*MROffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C01/p06.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 可编辑）：Format → Character → Position：字符间距由 3 磅改为 -1 磅、缩放宽度由 200% 改为 150%，界面即时生效

**导出核对**（保留）：加宽行间距 ['-20']（要 -20），缩放行 ['150']（要 150）

*LibreOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p06.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 部分）：字体对话框（⌘D）把加宽 3 磅改为间距 -1 磅（紧缩）生效；功能区、字体对话框和段落工具里都没有字符缩放入口，200%→150% 做不到

**导出核对**（部分）：加宽行间距 ['-20']（要 -20），缩放行 ['200']（要 150）

*WordCraft 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p06.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：加宽 3 磅与紧缩 1 磅正确；缩放 200% 与 50% 未拉伸或压扁字形，只改变字距，50% 一行文字互相重叠；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：右键 → 字体… → 高级：把“加宽 3 磅”一行的间距改为紧缩 1 磅、把缩放 200% 改为 150%，导出为 spacing -20 与 w 150（缩放在界面上仍按加字距显示，属显示问题）

**导出核对**（保留）：加宽行间距 ['-20']（要 -20），缩放行 ['150']（要 150）

*GenOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：加宽 3 磅与紧缩 1 磅生效，缩放 200% 与 50% 未生效，按 100% 显示

*Euro-Office 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C01/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：加宽与紧缩生效，缩放 200% 与 50% 未生效，按 100% 显示；往返：字符加宽、紧缩保留，200%/50% 缩放丢失

**编辑操作**（界面判定 部分）：选中“加宽 3 磅”示例，右键 → 段落高级设置 → 字体 → 字符间距改为 -1 磅，文字收紧；对话框没有字符缩放项，原 200%、50% 缩放也未显示，无法修改缩放

**导出核对**（部分）：加宽行间距 ['-20']（要 -20），缩放行 ['None']（要 150）

*ONLYOFFICE 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p06.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p06.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p06.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：没有字符间距与缩放入口（无字体对话框），无法把加宽改为紧缩或修改缩放；旁边可以输入

**导出核对**（未体现）：加宽行间距 ['60']（要 -20），缩放行 ['200']（要 150）

*docx-editor 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p06.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：加宽与紧缩生效，缩放 200% 与 50% 未生效，按 100% 显示

**编辑操作**（界面判定 可编辑）：set run charSpacing=-1pt 把加宽 3 磅改为紧缩 1 磅，set run w=150 把缩放 200% 改为 150%；w 未列在 help 中，按 rPr 元素名直接写入 w:w（自家 HTML 预览不显示缩放，已在导出 XML 核对 w:w=150）

**导出核对**（保留）：加宽行间距 ['-20']（要 -20），缩放行 ['150']（要 150）

*OfficeCLI 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C01/p06.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：字符间距与缩放能显示并原样导出，但开始选项卡、右键与段落设置均无字符间距、缩放或位置入口，无法修改

**导出核对**（未体现）：加宽行间距 ['60']（要 -20），缩放行 ['200']（要 150）

*Univer 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C01/p06.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：加宽与紧缩正确，缩放 200% 画成字间加宽而非字形拉宽，缩放 50% 字符相互重叠挤成一团；往返后 Word 中缩放正常

**编辑操作**（界面判定 部分）：选中加宽段经“开始 → 字间距”选 -1pt、缩放 200% 段经“字符缩放”下拉选 150%，导出 spacing=-20、w=150 正确；但编辑器中 150% 用整体拉伸绘制，字符相互重叠

**导出核对**（保留）：加宽行间距 ['-20']（要 -20），缩放行 ['150']（要 150）

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-06-after.webp)

[← C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md) · [C01-07 突出显示与字符底纹 →](https://quirekit.github.io/docx-bench/probes/C01-07/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
