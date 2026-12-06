# C06-02 奇偶页不同

> HTML: https://quirekit.github.io/docx-bench/probes/C06-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md

C06 页眉页脚与页码 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 分别修改奇数页与偶数页页脚
- **测试文件**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 参考渲染*

- ![Word 参考 p03](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![Word 参考 p04](https://quirekit.github.io/docx-bench/img/word/C06/p04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇偶页页眉页脚正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C06/p03.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C06/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇数页右对齐、偶数页左对齐的页眉页脚与页码正确

**编辑操作**（界面判定 可编辑）：双击页脚分别修改奇数页与偶数页页脚文字，两套页脚各自生效。

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*QuireKit Classic 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C06/p03.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C06/p04.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：进入页脚编辑后奇数页、偶数页页脚分别改字，导出各自保存

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*WPS 网页版 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C06/p03.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C06/p04.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：奇偶页页眉页脚正确

**编辑操作**（界面判定 可编辑）：直接点击奇数页（Right Page Footer）与偶数页（Left Page Footer）页脚分别插入文字，互不影响

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*LibreOffice 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p03.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p04.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇数页页眉页脚右对齐、偶数页左对齐，页码 1、2 正确

**编辑操作**（界面判定 可编辑）：双击奇数页、偶数页页脚分别在行尾追加文字，单独导出时 footer2（奇数页）与 footer1（偶数页）都带新文字

**导出核对**（无法判定）：没有 edit/export-ops.docx

*MROffice 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C06/p03.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C06/p04.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：奇偶页页眉页脚与对齐正确

**编辑操作**（界面判定 可编辑）：双击页脚分别在奇数页页脚和偶数页页脚加字，两套页脚各自生效

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*WordCraft 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p03.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p04.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇数页右对齐、偶数页左对齐的页眉页脚与页码正确；同样“第”字被留在上一页末尾，第 2 页正文缺“第”字（第 1 页为短页，页脚紧随正文）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：双击页脚分别给奇数页、偶数页页脚加字，导出两者各自保留；但改完退出后该页脚在界面上不再显示，且在页眉页脚模式下切到另一页脚时输入会落到别处，需先关闭页眉页脚再双击

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*GenOffice 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C06/p04.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：奇偶页页眉页脚与对齐正确

*Euro-Office 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C06/p03.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C06/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇偶页页眉页脚正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：进入页脚分别在奇数页页脚与偶数页页脚末尾追加文字，两套页脚各自保留

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*ONLYOFFICE 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p03.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p04.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇偶页页眉页脚与页码正确

**编辑操作**（界面判定 可编辑）：双击奇数页页脚与偶数页页脚分别输入文字（奇数页成功、偶数页成功）

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*docx-editor 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p03.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p04.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇偶页页眉页脚交替正确，但节前多一页空白页，页码未从 1 开始（显示第 3/4/5 页）

**编辑操作**（界面判定 可编辑）：set /footer[5]（奇数页）与 /footer[12]（偶数页）中文字 run 的 text，页码域保留

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*OfficeCLI 显示 (p03-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C06/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C06/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C06/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇偶页页眉页脚与页码正确

**编辑操作**（界面判定 可编辑）：双击页脚进入编辑，奇数页页脚与偶数页页脚分别输入文字，显示与导出（奇改/偶改）均正确

**导出核对**（保留）：奇数页页脚已改；偶数页页脚已改

*Univer 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C06/p03.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C06/p04.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：只在纸顶显示首节页眉、纸底显示末节页脚，本节奇偶页页眉页脚与页码都不显示；往返保留

**编辑操作**（界面判定 不可用）：连续视图整篇只显示一个页眉层和一个页脚层（来自最后一节），奇数页与偶数页页脚都不显示，无法分别修改

**导出核对**（未体现）：奇数页页脚未改；偶数页页脚未改

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-02-after.webp)

[← C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md) · [C06-03 链接到前一节与断开 →](https://quirekit.github.io/docx-bench/probes/C06-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
