# C05-01 纸张与方向混排

> HTML: https://quirekit.github.io/docx-bench/probes/C05-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-01/index.md

C05 页面与分节 · 常用

- **显示看什么**: A4 纵向、A4 横向、B5 在同一文档
- **编辑操作**: 把横向节改为纵向，把 B5 节改为 A4
- **测试文件**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Microsoft Word 16.115.2 参考渲染*

- ![Word 参考 p01](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![Word 参考 p02](https://quirekit.github.io/docx-bench/img/word/C05/p02.webp)
- ![Word 参考 p03](https://quirekit.github.io/docx-bench/img/word/C05/p03.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 可编辑 | 保留 | 待复核 |
| [JitWord](#jitword) | 缺失 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：三种纸张与方向正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C05/p01.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C05/p02.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C05/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：A4 纵向、A4 横向、B5 纵向三种纸张与版心正确；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：页面 → 纸张方向把横向节改为纵向，页面 → 纸张大小把 B5 节改为 A4（应用到当前节）

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*QuireKit Classic 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C05/p01.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C05/p02.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C05/p03.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定（75% 缩放，含横向页）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：光标放在对应节内，页面 → 纸张方向把横向节改纵向、纸张大小把 B5 节改 A4，只影响本节，导出两节均为 A4 纵向

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*WPS 网页版 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C05/p01.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C05/p02.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C05/p03.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：三种纸张与方向正确；页面左侧多出行号（C05-07 的行号扩散到全文）；往返后全文带行号、段末行被分散对齐，纸张不变

**编辑操作**（界面判定 可编辑）：Format → Page Style → Page：横向节改为 Portrait，B5（JIS）节改为 A4，各节页面随之变化

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*LibreOffice 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p02.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p03.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：A4 纵向、A4 横向、B5 纵向三种纸张与版心正确；页面上多出文字水印（见 C05-09）；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：布局 → 纸张方向改纵向、纸张大小改 A4，导出该节 pgSz 为 A4 纵向

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*MROffice 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C05/p01.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C05/p02.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C05/p03.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：A4 纵向、A4 横向、B5 三种纸张与方向正确；往返后标点压缩设置（compressPunctuation）变为不压缩，正文换行位置略有变化，纸张不变

**编辑操作**（界面判定 可编辑）：布局 → 纸张方向把第 2 页横向节改为纵向，布局 → 纸张大小把第 3 页 B5 节改为 A4，只影响所在节

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*WordCraft 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p02.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p03.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：A4 纵向、A4 横向、B5 纵向三种纸张与版心正确；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：布局 → 纸张方向把第 2 节横向改为纵向，布局 → 纸张大小把第 3 节 B5 改为 A4，只作用于所在节

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*GenOffice 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C05/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C05/p02.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C05/p03.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：A4 纵向、A4 横向、B5 三种纸张与方向正确；行距偏紧（文档网格未生效，见 C05-05），各页均显示文档背景色

*Euro-Office 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C05/p01.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C05/p02.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C05/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：三种纸张与方向正确；行距偏紧（文档网格）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：布局 → 方向把横向节改为纵向；布局 → 大小把 B5 节改为 A4；均只作用于光标所在节

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*ONLYOFFICE 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p01.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p02.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p03.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：A4 纵向、A4 横向、B5 纵向三种纸张与版心正确；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：在“文件 → Page setup”中按“This section”把横向节改为纵向、把 B5 节改为 A4（前 4 页尺寸 794×1123、794×1123、794×1123、794×1123）

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*docx-editor 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p01.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p02.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p03.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：三种纸张与方向正确（文字水印扩散到全文见 C05-09）；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：set /section[2] orientation=portrait 并互换宽高把横向节改为纵向，set /section[3] pageWidth/pageHeight 把 B5 改为 A4；方向与纸张要自己同时给宽高

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*OfficeCLI 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C05/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C05/p02.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C05/p03.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 待复核

**显示与往返**：产品页截图只截到各页下半部，无法核对纸张与方向；原样导出三种纸张保留；编辑导出“【已编辑】”落在第 3 段（第 1 页正文段）末尾而非首段标题末尾，疑为脚本定位，待复核

**编辑操作**（界面判定 可编辑）：右键 Section Settings 把 B5 节宽高改为 793.7×1122.5px、把横向节的 Orientation 改为 Portrait，两页均按新尺寸重排

**导出核对**（保留）：横向节现为 11906×16838，B5 节现为 11906×16838（纵向、A4）

*Univer 显示 (p01-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C05/p01.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C05/p02.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C05/p03.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：Word 视图为一整张不分页的连续纸，A4 纵向、A4 横向、B5 三种纸张与方向都不显示，三页内容连排在同一宽度内；往返三种纸张保留；编辑导出“【已编辑】”只出现在首段标题末尾，其余内容与原样导出一致

**编辑操作**（界面判定 不可用）：连续单页视图，横向节与 B5 节都不显示；右侧“页面设置”只有整篇一套方向与纸张，没有分节，无法单独把横向节改纵向、B5 节改 A4

**导出核对**（未体现）：横向节现为 16838×11906，B5 节现为 10318×14570，与原文件相同

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-01-after.webp)

[← C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md) · [C05-02 页边距与装订线 →](https://quirekit.github.io/docx-bench/probes/C05-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
