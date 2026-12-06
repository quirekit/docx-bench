# C06-03 链接到前一节与断开

> HTML: https://quirekit.github.io/docx-bench/probes/C06-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md

C06 页眉页脚与页码 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 断开第二节页眉与前一节的链接后修改，再恢复链接
- **测试文件**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 参考渲染*

- ![Word 参考 p05](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![Word 参考 p06](https://quirekit.github.io/docx-bench/img/word/C06/p06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 仅保留 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：链接与断开均正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C06/p05.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C06/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第二节页眉沿用第一节，页脚为本节自己的内容

**编辑操作**（界面判定 可编辑）：在第二节页眉经“页眉页脚选项”取消“链接到前一节”后输入新文字，再重新链接，结果正确。

**导出核对**（无法判定）：第二节页眉已沿用第一节且无残留，与原文件相同；XML 无法区分“断开修改再恢复”与“没有操作”，需看操作截图

*QuireKit Classic 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C06/p05.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C06/p06.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：页眉编辑态只显示“与上一节相同”静态标签，没有断开或恢复链接的入口，导出链接关系保留

**导出核对**（无法判定）：第二节页眉已沿用第一节且无残留，与原文件相同；XML 无法区分“断开修改再恢复”与“没有操作”，需看操作截图

*WPS 网页版 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C06/p05.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C06/p06.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：链接与断开均正确；往返后正文末行被分散对齐，页眉页脚不变

**编辑操作**（界面判定 部分）：导入后每节是独立页面样式，第二节页眉可直接修改且不影响第一节；没有“链接到前一节”开关，无法恢复链接

**导出核对**（部分）：第二节页眉与第一节不同（断开并修改了，但没有恢复链接）

*LibreOffice 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p05.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p06.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第二节页眉沿用第一节，页脚显示本节自己的内容

**编辑操作**（界面判定 可编辑）：页眉和页脚选项卡取消“链接到前一节”后输入文字，再勾选恢复为前一节的页眉；单独运行导出时该节不再带 headerReference，沿用前一节

**导出核对**（无法判定）：没有 edit/export-ops.docx

*MROffice 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C06/p05.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C06/p06.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：链接到前一节的页眉与断开的页脚均正确

**编辑操作**（界面判定 仅保留）：第二节沿用第一节页眉显示正确，但插入 → 页眉、右键菜单和页面设置里都没有“链接到前一节”，断开与恢复链接都做不到

**导出核对**（无法判定）：第二节页眉已沿用第一节且无残留，与原文件相同；XML 无法区分“断开修改再恢复”与“没有操作”，需看操作截图

*WordCraft 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p06.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第二节页眉沿用第一节，页脚为本节自己的内容；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：双击第二节页眉 → 页眉和页脚 → 取消“链接到前一节”后可单独修改（加“【第二节已断开】”，第一节不变，导出保留）；但断开后再点“链接到前一节”不再生效，按钮保持未选中，无法恢复链接

**导出核对**（部分）：第二节页眉与第一节不同（断开并修改了，但没有恢复链接）

*GenOffice 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C06/p06.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：页眉链接与页脚断开均正确

*Euro-Office 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C06/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C06/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：链接与断开均正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：双击第二节页眉，取消 页眉和页脚 → 链接到上一个 后在页眉末尾加字，第一节不受影响；再勾选链接到上一个，第二节页眉恢复为与第一节相同

**导出核对**（无法判定）：第二节页眉已沿用第一节且无残留，与原文件相同；XML 无法区分“断开修改再恢复”与“没有操作”，需看操作截图

*ONLYOFFICE 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p06.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：链接与断开均正确

**编辑操作**（界面判定 可编辑）：第二节页眉（标注 Same as previous）用“Options → Unlink from previous”断开后修改：第一节页眉“C06-03 第一节页眉（第二节链接到本节）”、第二节“4（第二节断开后修改）C06-03 第一节页眉（第二节链接到本节）”；再用“Options → Link to previous”恢复链接后第二节为“C06-03 第一节页眉（第二节链接到本节）”

**导出核对**（无法判定）：第二节页眉已沿用第一节且无残留，与原文件相同；XML 无法区分“断开修改再恢复”与“没有操作”，需看操作截图

*docx-editor 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p05.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p06.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第二节页眉沿用第一节、页脚为本节内容；节前多出空白页 p06

**编辑操作**（界面判定 可编辑）：add /section[4] --type header type=default 断开第二节页眉链接并写入新文字（中间截图 unlinked），再 remove 该页眉恢复“链接到前一节”

**导出核对**（无法判定）：第二节页眉已沿用第一节且无残留，与原文件相同；XML 无法区分“断开修改再恢复”与“没有操作”，需看操作截图

*OfficeCLI 显示 (p06-p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C06/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C06/p07.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C06/p08.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：链接与断开均正确

**编辑操作**（界面判定 可编辑）：Header & Footer 选项卡取消 Link to previous 后在第二节页眉输入文字再重新勾选，显示与导出均保留改动

**导出核对**（部分）：链接已恢复，但改动残留在 第1节header.even、第2节header.even

*Univer 显示 (p05-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C06/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C06/p06.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：第一、二节的页眉页脚都不显示，无法体现链接与断开；往返保留

**编辑操作**（界面判定 不可用）：连续视图只有一个页眉层和页脚层，第一、二节的页眉页脚都不显示，也没有“链接到前一节”开关

**导出核对**（无法判定）：第二节页眉已沿用第一节且无残留，与原文件相同；XML 无法区分“断开修改再恢复”与“没有操作”，需看操作截图

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-03-after.webp)

[← C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md) · [C06-04 页码格式与重新起始 →](https://quirekit.github.io/docx-bench/probes/C06-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
