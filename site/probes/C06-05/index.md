# C06-05 第 X 页共 Y 页

> HTML: https://quirekit.github.io/docx-bench/probes/C06-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md

C06 页眉页脚与页码 · 常用

- **显示看什么**: PAGE、NUMPAGES、SECTIONPAGES
- **编辑操作**: 在页脚插入“第 X 页 共 Y 页”
- **测试文件**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 参考渲染*

- ![Word 参考 p11](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![Word 参考 p12](https://quirekit.github.io/docx-bench/img/word/C06/p12.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 仅保留 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 错误 | 受损 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 仅保留 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：PAGE、NUMPAGES、SECTIONPAGES 正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WPS 桌面版 p11](https://quirekit.github.io/docx-bench/img/wps/C06/p11.webp)
- ![WPS 桌面版 p12](https://quirekit.github.io/docx-bench/img/wps/C06/p12.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“第 3/4 页 共 14 页；本节共 2 页”正确

**编辑操作**（界面判定 仅保留）：“第 x 页共 y 页”页脚显示正确，但页脚编辑时点击功能区会退出页脚，页码位置不可用，无法在页脚插入页码或总页数域。

**导出核对**（未体现）：“第 X 页 共 Y 页”2→2 处，PAGE 域 2→2，NUMPAGES 域 2→2

*QuireKit Classic 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C06/p11.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C06/p12.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：页脚编辑状态下页码菜单不可用，无法在光标处插入 PAGE/NUMPAGES；只能用页码对话框的“第 1 页 共 x 页”预设，它把现有页脚整体当页码挪位置，不能自由插入

**导出核对**（保留）：“第 X 页 共 Y 页”2→4 处，PAGE 域 2→4，NUMPAGES 域 2→4

*WPS 网页版 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WPS 网页版 p11](https://quirekit.github.io/docx-bench/img/kdocs/C06/p11.webp)
- ![WPS 网页版 p12](https://quirekit.github.io/docx-bench/img/kdocs/C06/p12.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：PAGE、NUMPAGES、SECTIONPAGES 正确

**编辑操作**（界面判定 可编辑）：在页脚新起一行，用 Insert → Field → Page Number / Page Count 插入“第 X 页 共 Y 页”，显示第 3 页 共 14 页

**导出核对**（保留）：“第 X 页 共 Y 页”2→3 处，PAGE 域 2→3，NUMPAGES 域 2→3

*LibreOffice 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p11.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p12.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：PAGE 与 NUMPAGES 正确（第 3/4 页 共 14 页），但 SECTIONPAGES 显示为 14，Word 为“本节共 2 页”

**编辑操作**（界面判定 受损）：在页脚回车输入“第 ”，页码 → 插入页码、页码 → 总页数，页面显示“第 9页 共 14页”；但随后保存报“保存冲突 / Collaboration state must be reconciled”，单独做这一项也无法导出

**导出核对**（无法判定）：没有 edit/export-ops.docx

*MROffice 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C06/p12.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：PAGE、NUMPAGES、SECTIONPAGES 正确

**编辑操作**（界面判定 仅保留）：原有 PAGE/NUMPAGES/SECTIONPAGES 页脚显示正确；插入 → 页码 → “第 X 页，共 Y 页”在正文与页脚中点击都没有插入任何内容，存盘后 XML 也无新域

**导出核对**（未体现）：“第 X 页 共 Y 页”2→2 处，PAGE 域 2→2，NUMPAGES 域 2→2

*WordCraft 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p11.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p12.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“第 3/4 页 共 14 页；本节共 2 页”正确；但“第”字被留在第 11 页末尾，下一页正文缺“第”字；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：双击页脚，在末尾输入文字并用 页眉和页脚 → 页码 → 当前位置、总页数 插入域，得到“第3页 共14页”；每次插入后视图会跳到别的页

**导出核对**（保留）：“第 X 页 共 Y 页”2→3 处，PAGE 域 2→3，NUMPAGES 域 2→3

*GenOffice 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C06/p12.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：PAGE、NUMPAGES、SECTIONPAGES 正确

*Euro-Office 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C06/p11.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C06/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：PAGE、NUMPAGES、SECTIONPAGES 正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：插入 → 页眉和页脚 → 编辑页脚，在页脚新起一行输入“第 ”，页眉和页脚 → 页码 → 到当前位置插入页码，再输入“ 页 共 ”并插入“页数”，得到“第 X 页 共 Y 页”

**导出核对**（保留）：“第 X 页 共 Y 页”2→3 处，PAGE 域 2→3，NUMPAGES 域 2→3

*ONLYOFFICE 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p11.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p12.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：PAGE、NUMPAGES、SECTIONPAGES 正确

**编辑操作**（界面判定 可编辑）：在第 12 页页脚新起一行输入“第 ”“ 页 共 ”“ 页”，中间用页脚“Options → Insert current page number / Insert total page count”插入域，结果显示“第 4 页 共 14 页”

**导出核对**（保留）：“第 X 页 共 Y 页”2→3 处，PAGE 域 2→3，NUMPAGES 域 2→3

*docx-editor 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p11.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p12.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：三个域都生效，但受页码不重新起始与多余空白页影响显示“第 14/15/16 页 共 20 页”，Word 为“第 3/4 页 共 14 页”

**编辑操作**（界面判定 可编辑）：add 页脚段落，再 add --type field fieldType=page / numpages 与文字 run，拼出“第 X 页 共 Y 页”

**导出核对**（保留）：“第 X 页 共 Y 页”2→3 处，PAGE 域 2→3，NUMPAGES 域 2→3

*OfficeCLI 显示 (p14-p16)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C06/p14.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C06/p15.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C06/p16.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：PAGE、NUMPAGES、SECTIONPAGES 正确

**编辑操作**（界面判定 部分）：页眉页脚选项卡 Page number 可插入 Current page 并显示 3，但插入域后继续输入和插入 Total pages 落到错误位置，结果为“第 3 页 页 共 14”

**导出核对**（部分）：“第 X 页 共 Y 页”2→2 处，PAGE 域 2→3，NUMPAGES 域 2→3；新增了域但没有组成完整的“第 X 页 共 Y 页”

*Univer 显示 (p11-p12)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C06/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C06/p12.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：含 PAGE、NUMPAGES、SECTIONPAGES 的页脚不显示；往返保留

**编辑操作**（界面判定 不可用）：页脚只能编辑纯文字（提示“仅支持文字编辑，页码域不可编辑”），“插入”也没有页码/页数域，无法插入“第 X 页 共 Y 页”

**导出核对**（未体现）：“第 X 页 共 Y 页”2→2 处，PAGE 域 2→2，NUMPAGES 域 2→2

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-05-after.webp)

[← C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md) · [C06-06 页眉中的图片、表格与浮动对象 →](https://quirekit.github.io/docx-bench/probes/C06-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
