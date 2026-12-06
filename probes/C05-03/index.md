# C05-03 分节符类型

> HTML: https://quirekit.github.io/docx-bench/probes/C05-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md

C05 页面与分节 · 常用

- **显示看什么**: 下一页、连续、奇数页、偶数页
- **编辑操作**: 把一个分节符从下一页改为连续，新插入一个奇数页分节符
- **测试文件**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 参考渲染*

- ![Word 参考 p05](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Word 参考 p06](https://quirekit.github.io/docx-bench/img/word/C05/p06.webp)
- ![Word 参考 p07](https://quirekit.github.io/docx-bench/img/word/C05/p07.webp)
- ![Word 参考 p08](https://quirekit.github.io/docx-bench/img/word/C05/p08.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 错误 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 错误 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 部分 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：分节符类型正确；界面不显示奇偶页分节补的空白页，与 Word 页面视图一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05-p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C05/p05.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C05/p06.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C05/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C05/p08.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：连续节同页，奇数页节前插入空白第 6 页，第 3 节在第 7 页、第 4 节在第 8 页

**编辑操作**（界面判定 部分）：插入 → 分节符能新插入奇数页分节符；已有分节符的类型（下一页改连续）在分节符菜单、右键菜单和页面设置里都没有修改入口

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*QuireKit Classic 显示 (p05-p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C05/p05.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C05/p06.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C05/p07.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C05/p08.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；“连续”分节符被当作下一页，第 2 节另起一页；奇偶页分节位置正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：插入 → 分页下拉 → 奇数页分节符新插入成功（导出 oddPage）；没有修改已有分节符类型的入口，退格删除下一页分节符会合并段落并让上一节丢失页面设置，无法改为连续

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*WPS 网页版 显示 (p05-p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C05/p05.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C05/p06.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C05/p07.webp)
- ![WPS 网页版 p08](https://quirekit.github.io/docx-bench/img/kdocs/C05/p08.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：未插入空白页，第 3 节落在偶数第 6 页、第 4 节落在奇数第 7 页；往返后由 Word 重新排出空白页，但段末行被分散对齐、全文带行号

**编辑操作**（界面判定 部分）：没有“分节符类型”入口：取消段落 Text Flow 的分页只能并入上一节（本节页面设置随之丢失），奇数页分节靠 Insert → More Breaks → Manual Break 选 Right Page 页面样式实现

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*LibreOffice 显示 (p05-p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p05.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p06.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p07.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇数页分节符未插入空白页：第 3 节落在偶数第 6 页、第 4 节落在奇数第 7 页，整篇比 Word 少 1 页

**编辑操作**（界面判定 可编辑）：页面设置对话框“版式”页把节的起始位置改为接续本页（导出 continuous），布局 → 分隔符插入奇数页分节符（导出 oddPage）

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*MROffice 显示 (p05-p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C05/p06.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C05/p07.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：下一页、连续、奇数页、偶数页分节正确，奇数页前补出空白偶数页

**编辑操作**（界面判定 部分）：布局 → 分隔符 → 奇数页在第 2 节末插入奇数页分节符，后文移到下一奇数页（总页数 17→19）；页面设置没有“节的起始位置”，已有分节符无法从下一页改为连续

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*WordCraft 显示 (p05-p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p06.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p08.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：连续节同页，奇数页节前插入空白第 6 页，第 3 节在第 7 页、第 4 节在第 8 页；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：布局 → 分隔符 → 奇数页可在第 1 节末插入新分节符，第 2 节随之移到下一奇数页；已有“下一页”分节符没有改类型的入口（分隔符菜单只能插入，文件 → 页面设置无可见对话框）

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*GenOffice 显示 (p05-p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C05/p05.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C05/p06.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C05/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C05/p08.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：奇数页、偶数页分节符按下一页处理：未插入空白页，第 3 节落在偶数第 6 页、第 4 节落在奇数第 7 页

*Euro-Office 显示 (p05-p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C05/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C05/p06.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C05/p07.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇数页、偶数页分节符按下一页处理：未插入空白页，第 3 节落在偶数第 6 页、第 4 节落在奇数第 7 页；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 部分）：布局 → 换行符 → 插入分节符 → 奇数页可新插入奇数页分节符；已有分节符没有修改类型的入口（没有“节的起始位置”设置），下一页改连续只能删掉分节符后重插

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*ONLYOFFICE 显示 (p05-p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p07.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：连续节同页，奇数页节前插入空白第 6 页，第 3 节在第 7 页、第 4 节在第 8 页

**编辑操作**（界面判定 仅保留）：分节符类型不能修改（页面设置没有节类型），“插入 → Break”只有Page break、Section break (next page)、Section break (continuous)，没有奇数页分节符

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*docx-editor 显示 (p05-p08)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p05.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p06.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p07.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p08.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：奇偶页分节本身落在正确奇偶页，但全文每个分节符都按奇数页处理，在各节前多插空白页（p04、p06、p11、p14 等），全文 27 页

**编辑操作**（界面判定 可编辑）：set /section[5] type=continuous 把第 1 节的下一页分节符改为连续，add --type section --prop type=oddPage 在第 3 节后新插入奇数页分节符

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*OfficeCLI 显示 (p04-p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C05/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C05/p07.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-03-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：产品页截图只截到页面下半部，无法确认分节与空白页；产品自报共 39 页

**编辑操作**（界面判定 部分）：右键 Section Settings 的 Section start 可把分节类型改为 Continuous，但插入菜单与右键均无插入分节符的入口

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*Univer 显示 (p05-p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C05/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C05/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C05/p07.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C05/p08.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：连续纸上看不到分节与分页，奇数页、偶数页分节及其空白页不体现；往返四个节与空白第 6 页保留

**编辑操作**（界面判定 不可用）：连续视图不显示分节与分页；“插入”只有分割线/分隔线/分栏，没有分节符入口，无法把下一页改连续或插入奇数页分节符

**导出核对**（无法判定）：核对出错：NameError: name '_stype' is not defined

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-03-after.webp)

[← C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md) · [C05-04 分栏 →](https://quirekit.github.io/docx-bench/probes/C05-04/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
