# C16-03 复杂文字

> HTML: https://quirekit.github.io/docx-bench/probes/C16-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C16-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md

C16 国际化 · 冷门

- **显示看什么**: 印地语、泰语
- **编辑操作**: 在印地语、泰语段落中输入文字并删除一个字
- **测试文件**: [documents/probes/docx/C16-国际化.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C16-03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | — | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | — | 保留 | — |
| [GenOffice](#genoffice) | 正确 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | — | 保留 | 保留 |
| [Univer](#univer) | 错误 | — | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | — | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面中天城文与泰文字形组合正确（逐字分散只出现在 PDF），泰文在“ภา|ษา”处折行与 Word 相同；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C16/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：天城文连字与泰文声调叠放正确；断行位置与 Word 不同（Word 本身也在词中断行）；页面上有拼写检查波浪线

**编辑操作**（界面判定 可编辑）：在印地语与泰语段落中输入新词后按退格删除一个字（整个字形簇），结果正确。

*QuireKit Classic 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C16/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C16/edit/C16-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：泰文声调叠放与断行正确；天城文辅音连字未组合（स्ते、न्दी、प्र 显示为带半音符号的分开字形）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

*WPS 网页版 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C16/p03.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：天城文连字与泰文声调叠放正确；泰文按词断行，断行位置与 Word 不同（Word 本身在词中断行）

*MROffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C16/p03.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：字形正确，泰文按词断行

*LibreOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p03.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致，天城文组合与泰文按词断行正确

*WordCraft 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p03.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：天城文连字与泰文声调叠放正确；泰文按词断行，断行位置与 Word 不同（Word 本身在词中断行）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

*GenOffice 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C16/p03.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：天城文与泰文字形组合正确，泰文按词断行（行距偏紧）

*Euro-Office 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C16/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致（行距略紧）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

*ONLYOFFICE 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p03.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：天城文连字与泰文声调叠放正确，断行与 Word 一致

**编辑操作**（界面判定 可编辑）：在印地语句末输入“नया”成功后退格一次得“ नय”；在泰语句末输入“ใหม่”成功后退格一次得“กใหม”，均按一个字符删除

*docx-editor 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C16/edit/C16-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：字形组合正确，泰文按词断行；行距偏紧，天城文顶线压到上一行中文

*OfficeCLI 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C16/p03.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：天城文与泰文字形正确，但泰文长句不换行，超出页面右边界被截断

*Univer 显示 (p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C16/p03.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：天城文连字与泰文声调叠放正确，泰文按词断行（Word 在词中断行），行距偏大

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

[← C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md) · [C17-01 限制编辑与只读推荐 →](https://quirekit.github.io/docx-bench/probes/C17-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
