# C15-01 内容控件

> HTML: https://quirekit.github.io/docx-bench/probes/C15-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C15-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md

C15 控件与对象 · 常用

- **显示看什么**: 纯文本、格式文本、下拉列表、日期、复选框
- **编辑操作**: 在纯文本控件中输入、选择下拉项、选择日期、勾选复选框
- **测试文件**: [documents/probes/docx/C15-控件与对象.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C15-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 部分 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 偏差 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 仅保留 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面与 Word 一致（已选框字形回退成近似“図”的方块字）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C15/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五种控件内容都在，复选框显示为 ☒/☐ 与 Word 一致；但“可含加粗”未显示为粗体；加粗标记在，合成加粗描边过细（0.44px），看起来像常规；旧版同样，非回归

**编辑操作**（界面判定 部分）：纯文本控件可输入、单击下拉列表控件在控件面板中选到“选项三”、单击复选框可勾选，但日期控件面板提示导入日期配置暂不可修改，无法选择日期。

**导出核对**（部分）：已体现 3/4：文字、下拉项、复选框

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C15/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：六种控件的内容正确，但控件标题标签在页面上常显并压住正文文字；“可含加粗”未加粗；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：在纯文本控件内输入、下拉选“选项三”、日期选择器选 3 月 18 日、点击勾选复选框，导出全部生效

**导出核对**（保留）：已体现 4/4：文字、下拉项、日期、复选框

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C15/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C15/edit/C15-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五种控件内容都在；格式文本中的“可含加粗”未显示加粗，复选框画成带色小图标而非 ☒/☐ 字符；原样导出与原文件逐字节相同，【已编辑】只出现在首行标题末尾

**编辑操作**（界面判定 部分）：纯文本控件末尾输入、下拉列表选“选项三”、组合框选“北区”、日期控件改为 3 月 20 日、单击勾选未选复选框，显示均生效，导出前四项 sdt 值正确；但勾选后的复选框导出 w14:checked=1 而 sdtContent 为空，☒ 被写到控件外成为普通文字

**导出核对**（部分）：已体现 3/4：文字、下拉项、日期；导出缺陷：checkbox 内容为空

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C15/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：五种控件内容都在，复选框 ☒/☐ 正确（字符略小）；但格式文本中的“可含加粗”在界面中未显示加粗；控件灰色底纹为编辑器字段标记，不计

**编辑操作**（界面判定 可编辑）：在纯文本控件中输入，下拉列表选“选项三”，日期选择器选 3 月 20 日，点击勾选复选框；导出均保留

**导出核对**（保留）：已体现 4/4：文字、下拉项、日期、复选框

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C15/edit/C15-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致，“可含加粗”加粗显示（复选框字符略小）

**编辑操作**（界面判定 可编辑）：纯文本控件内输入 xy；下拉列表点箭头选 选项三；日期控件弹出日历选 3 月 20 日；点击复选框勾选；导出 sdt 内容、fullDate 与 checked 均更新

**导出核对**（保留）：已体现 4/4：文字、下拉项、日期、复选框

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C15/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C15/edit/C15-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五种控件内容与“可含加粗”、红字均正确；复选框 ☒/☐ 字符明显偏小（字体替换）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：复选框单击可勾选，导出 w14:checked=1；纯文本控件里可以输入文字，但导出后该 w:sdt 消失，只剩普通文字；下拉列表和日期控件显示为普通文字，单击、右键都没有选项列表或日期选择器

**导出核对**（部分）：已体现 1/4：复选框；导出缺陷：纯文本

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C15/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致（复选框字符略小）

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C15/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致（复选框字符略小）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：在纯文本控件中输入文字；单击下拉控件的箭头选“选项三”；日期控件弹出日历选 2026 年 3 月 20 日；单击两个复选框分别勾选与取消勾选，均生效

**导出核对**（保留）：已体现 4/4：文字、下拉项、日期、复选框

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/edit/C15-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：纯文本控件中输入成功；下拉列表经控件旁“▾”选“选项三”成功；日期控件经日历按钮选 20 日成功；单击未选复选框后变为已选

**导出核对**（部分）：已体现 3/4：文字、下拉项、日期；导出缺陷：checkbox 内容为空

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五种控件内容都在，但格式文本中的“可含加粗”未显示加粗；复选框字符略小；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：set sdt text 在纯文本控件中输入，text=选项三 选下拉项，date.fullDate 与 text 一起设日期（只设 fullDate 显示文字不变），checked=true 勾选复选框（☐→☒）

**导出核对**（保留）：已体现 4/4：文字、下拉项、日期、复选框

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C15/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C15/edit/C15-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：五种控件内容都在；格式文本中的“可含加粗”未显示加粗，复选框字符偏小；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 可编辑）：纯文本控件输入文字、下拉列表选“选项三”、组合框选“北区”、日期控件选 20 日、勾选复选框，显示与导出 sdt 值均生效

**导出核对**（保留）：已体现 4/4：文字、下拉项、日期、复选框

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C15/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C15/edit/C15-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 仅保留 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：显示与 Word 一致（复选框字符略小）；导出把全部内容控件展平为普通文字，Word 中外观不变但控件丢失；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页

**编辑操作**（界面判定 仅保留）：内容控件显示正确但已展平为普通文字：点击复选框、下拉项与日期都没有反应，只能在纯文本处打字，导出不含任何 w:sdt

**导出核对**（未体现）：导出里没有任何内容控件（w:sdt），控件被改写成普通文字

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C15/edit/C15-01-after.webp)

[← C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) · [C15-02 重复节内容控件 →](https://quirekit.github.io/docx-bench/probes/C15-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
