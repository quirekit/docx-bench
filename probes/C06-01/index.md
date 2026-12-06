# C06-01 首页不同

> HTML: https://quirekit.github.io/docx-bench/probes/C06-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C06-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md

C06 页眉页脚与页码 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改首页页眉，再关闭首页不同
- **测试文件**: [documents/probes/docx/C06-页眉页脚与页码.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 参考渲染*

- ![Word 参考 p01](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![Word 参考 p02](https://quirekit.github.io/docx-bench/img/word/C06/p02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 受损 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首页与非首页页眉正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C06/p01.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C06/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首页显示“首页页眉”、页脚为空，第 2 页显示“非首页页眉”；页眉页脚按屏幕编辑习惯淡色显示；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：双击页眉进入编辑修改首页页眉文字，再在“页眉页脚选项”中取消“首页不同”，结果正确。

**导出核对**（保留）：首页页眉文字已改；首页不同已关闭

*QuireKit Classic 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C06/p01.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C06/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：首页页眉可直接改字；“首页不同”只在“页码→更多设置”对话框里，取消后同时给本节插入了页码，需再手动删除，属绕路

**导出核对**（保留）：首页页眉文字已改；首页不同已关闭

*WPS 网页版 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C06/p01.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C06/p02.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：首页与非首页页眉正确

**编辑操作**（界面判定 可编辑）：点击首页页眉追加文字；Format → Page Style → Header 勾选 Same content on first page 关闭首页不同，首页改显示普通页眉

**导出核对**（部分）：首页页眉文字未改；首页不同已关闭（首页页眉在关闭首页不同后与普通页眉相同，改动未留存）

*LibreOffice 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首页显示“首页页眉”、页脚为空，第 2 页显示“非首页页眉”；原样导出与原文件逐字节相同；编辑导出“【已编辑】”只出现在首段标题末尾，其余部件未变

**编辑操作**（界面判定 受损）：双击页眉在行尾输入文字、页眉和页脚 → 取消“首页不同”后首页改显示非首页页眉，界面效果正确；但此后文档保存失败（sectionStoryGraph is not a valid closed section story graph），无法导出；只改页眉文字时可正常导出

**导出核对**（无法判定）：没有 edit/export-ops.docx

*MROffice 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C06/p01.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C06/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：首页与非首页页眉正确

**编辑操作**（界面判定 可编辑）：双击页眉改首页页眉文字；布局 → 页边距 → 自定义页边距 → 页眉和页脚取消“首页不同”，首页改显示非首页页眉

**导出核对**（保留）：首页页眉文字已改；首页不同已关闭

*WordCraft 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首页显示“首页页眉”、页脚为空，第 2 页显示“非首页页眉”；但分页落在段落中间，“第”字留在第 1 页末，第 2 页正文从“2 页：…”开始（页眉页脚淡色显示）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：双击页眉可改首页页眉（导出保留“（已改）”）；页眉和页脚选项卡取消“首页不同”后界面暂时生效，但保存后首页不同恢复（导出仍有 titlePg），关闭首页不同没有保存下来

**导出核对**（部分）：首页页眉文字已改；首页不同仍开启

*GenOffice 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C06/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：首页与非首页页眉正确

*Euro-Office 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C06/p01.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C06/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首页与非首页页眉正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：进入首页页眉在末尾加“（已修改）”，再在页眉和页脚选项卡取消“首页不同”，本节首页改显示非首页页眉

**导出核对**（保留）：首页页眉文字已改；首页不同已关闭

*ONLYOFFICE 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p01.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首页与非首页页眉正确；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：双击首页页眉进入编辑并改字成功；页眉“Options → Different first page”取消首页不同后，第 1 页页眉显示为“C06-01 非首页页眉”

**导出核对**（保留）：首页页眉文字已改；首页不同已关闭

*docx-editor 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p01.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首页与非首页页眉正确，但第 2 页页脚错误显示下一节的“偶数页页脚 第 2 页”（Word 为空）；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：set /header[17] 的 run text 修改首页页眉，再 set /section[1] titlePage=false 关闭首页不同，首页改显示非首页页眉

**导出核对**（保留）：首页页眉文字已改；首页不同已关闭

*OfficeCLI 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C06/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C06/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C06/edit/C06-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：首页与非首页页眉正确（页眉页脚编辑态淡色显示）；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 部分）：双击页眉进入编辑，首页页眉追加“（已改）”成功，但在页眉页脚选项卡取消 Different first page 后首页页眉变为空白而非显示默认页眉

**导出核对**（保留）：首页页眉文字已改；首页不同已关闭

*Univer 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C06/p01.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C06/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：连续纸顶部显示首节的“首页页眉”，但不分页，第 2 页的“非首页页眉”无处显示；往返保留；编辑导出“【已编辑】”只出现在首段标题末尾，其余内容与原样导出一致

**编辑操作**（界面判定 部分）：双击页眉进入“页眉 仅支持文字编辑”状态，首页页眉追加文字后点完成，导出 header 中保留；但没有“首页不同”开关，无法关闭首页不同

**导出核对**（部分）：首页页眉文字已改；首页不同仍开启

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-01-after.webp)

[← C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md) · [C06-02 奇偶页不同 →](https://quirekit.github.io/docx-bench/probes/C06-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
