# C08-02 环绕方式

> HTML: https://quirekit.github.io/docx-bench/probes/C08-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md

C08 图片与绘图 · 常用

- **显示看什么**: 四周型、紧密型、穿越型、上下型、衬于文字下方、浮于文字上方
- **编辑操作**: 把四周型改为上下型，拖动浮动图片，正文随之重排
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 偏差 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 受损 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 部分 | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：六种环绕正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C08/p02.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C08/p03.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：六种环绕均生效，紧密型与穿越型沿圆形轮廓绕排

**编辑操作**（界面判定 部分）：“文字环绕”可把四周型改为上下型且正文重排，但拖动四周型或上下型图片放手后回到原位，只有浮于文字上方的图片能拖动。

**导出核对**（部分）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 无（仅比较 XML 偏移，重排效果无法判断）

*QuireKit Classic 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C08/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：右键“文字环绕”改为上下型，拖动浮动图片后正文重新排开，导出为 wrapTopAndBottom 并带新位置

**导出核对**（保留）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 [1]（仅比较 XML 偏移，重排效果无法判断）

*WPS 网页版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C08/p02.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：六种环绕与 Word 一致

**编辑操作**（界面判定 可编辑）：右键 → 环绕 → 无（上下型）后正文移到图片下方；先单击选中再拖动可移动图片，正文随之重排

**导出核对**（保留）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 [1]（仅比较 XML 偏移，重排效果无法判断）

*LibreOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：四周型、上下型、衬于文字下方、浮于文字上方正确，但紧密型与穿越型按矩形外框绕排、不贴合圆形轮廓，紧密型段末行被下方圆形的绕排区挤到右侧；“【…型】”加粗未显示

**编辑操作**（界面判定 部分）：选中四周型图片后图片 → 自动换行改为上下型并拖动图片，正文随之重排；但切换环绕后图片跳离原位置，导出的垂直偏移（约 3.5 厘米）与实际拖动距离不符

**导出核对**（保留）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 [1]（仅比较 XML 偏移，重排效果无法判断）

*MROffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C08/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：六种环绕与 Word 一致

**编辑操作**（界面判定 可编辑）：右键 → 环绕文字把四周型改为上下型，正文移到图下；拖动紧密型圆形到段落中间，文字从两侧绕排

**导出核对**（保留）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 [2]（仅比较 XML 偏移，重排效果无法判断）

*WordCraft 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：六种环绕均生效；紧密型与穿越型按矩形外框绕排，未沿圆形轮廓，文字与圆的间距偏大；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：图片格式 → 环绕文字 → 上下型环绕可把四周型改成上下型（图片同时被移到居中）；紧密型圆形能拖到段落中间并重排，但设为两侧环绕的图片左边留空，文字只排在右侧

**导出核对**（保留）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 [2]（仅比较 XML 偏移，重排效果无法判断）

*GenOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：六种环绕均生效，但穿越型首行中间出现大段空白

*Euro-Office 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C08/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：六种环绕生效；穿越型首行中间出现大段空白；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：选中四周型图片，布局 → 环绕 → 上下型，正文移到图片下方；再用鼠标把图片拖向右下，正文随之重排

**导出核对**（保留）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 [1]（仅比较 XML 偏移，重排效果无法判断）

*ONLYOFFICE 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：六种环绕与 Word 一致

**编辑操作**（界面判定 可编辑）：拖动四周型浮动图片（页内位置 96,168 → 346,208），正文绕排随之重排（段首文字横坐标 229 → 97）；再用“更多 → Wrap text → Top and Bottom”改为上下型（段首文字横坐标 → 97）

**导出核对**（保留）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 [1]（仅比较 XML 偏移，重排效果无法判断）

*docx-editor 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：衬于文字下方与浮于文字上方的两张图片跑到页面顶部压住标题与第一段

**编辑操作**（界面判定 受损）：set picture wrap=topandbottom 改为上下型可用；set hPosition=6cm 移动图片时未去掉原有 hAlign，positionH 里同时写出 align 与 posOffset，违反架构（validate 报错），hAlign 又不能 set

**导出核对**（保留）：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 [1]（仅比较 XML 偏移，重排效果无法判断）

*OfficeCLI 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C08/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：产品页截图只截到放大的局部，无法判定；导出后四周型、紧密型、穿越型对象移到页边，衬于文字下方与浮于文字上方的图片位置偏移

**编辑操作**（界面判定 可编辑）：图片浮动工具栏环绕按钮把四周型改为 Top and Bottom，并拖动图片换位，文字按上下型重排

**导出核对**（未体现）：第一张图环绕 wrapSquare；位置/尺寸变化的图片 无（仅比较 XML 偏移，重排效果无法判断）

*Univer 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C08/p02.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：四周型、紧密型、穿越型图片都靠左压在正文上，文字不环绕，紧密型从右侧移到左侧，上下型图片靠左而非居中；衬于下方与浮于上方正确；导出后紧密型移到左侧、上下型靠左

**编辑操作**（界面判定 部分）：图片浮动条可把四周型改为“块级图片”（等同上下型，正文移到图片下方）；拖动浮动图片能移动位置，但正文不随之环绕、图片压在文字上，导出为 wrapNone（紧密/穿越型环绕本就丢失）

**导出核对**（部分）：第一张图环绕 嵌入型；位置/尺寸变化的图片 [2, 3]（仅比较 XML 偏移，重排效果无法判断）

*JitWord 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C08/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-02-after.webp)

[← C08-01 嵌入型图片](https://quirekit.github.io/docx-bench/probes/C08-01/index.md) · [C08-03 定位基准 →](https://quirekit.github.io/docx-bench/probes/C08-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
