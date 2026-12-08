# C12-02 格式修订

> HTML: https://quirekit.github.io/docx-bench/probes/C12-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md

C12 审阅 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 接受一处格式修订
- **测试文件**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C12-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 偏差 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 偏差 | 可编辑 | 待复核 | 待复核 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 待复核 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 部分 | 部分 |
| [docx-editor](#docx-editor) | 待复核 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 不可用 | 丢失 | 丢失 |
| [JitWord](#jitword) | 待复核 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面判定：格式修订在批注框列出，与 Word 所有标记一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C12/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：依据新 pages：格式修订标记与修订竖线已显示，“这几个字改为加粗”已描边加粗；段落格式修订那一段没有修订竖线（Word 有）

**编辑操作**（界面判定 可编辑）：光标放进加粗格式修订后“审阅 → 接受当前修订”，修订标记消失且加粗保留。

**导出核对**（保留）：字符格式修订剩余 2 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '仍是修订'}

*QuireKit Classic 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C12/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：格式变化生效，两段都有修订竖线，格式修订在批注栏逐条列出；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：点修订气泡，在卡片上点对勾接受“加粗”格式修订，导出中该 rPrChange 消失

**导出核对**（保留）：字符格式修订剩余 2 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '仍是修订'}

*WPS 网页版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C12/p02.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据界面与带页边批注的 PDF（pages-markup）：格式修订用蓝色加粗标示，原有红色斜体外观被覆盖

**编辑操作**（界面判定 可编辑）：右键 → 接受修订接受“改为加粗”的格式修订，文字保留加粗、修订标记消失

**导出核对**（部分）：字符格式修订剩余 0 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '已接受'}；其余字符格式修订也已消失（被一并接受或导出丢失）

*LibreOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：12-07 补测 pages：格式修订以紫色底纹与下划线标出，段落居中与首行缩进生效；“这几个字改为加粗”未显示加粗；导出需登录，往返待补跑

**编辑操作**（界面判定 可编辑）：光标放进“这几个字改为加粗”后点审阅 → 接受当前更改，该处格式修订标记消失，另两处格式修订仍在；导出该处 rPrChange 去掉且 w:b 保留，其余两处 rPrChange 不变

**导出核对**（保留）：字符格式修订剩余 2 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '仍是修订'}

*MROffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C12/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据带页边批注的 PDF（pages-markup）：新格式正确显示并带修订竖线

**编辑操作**（界面判定 可编辑）：审阅 → 接受：光标置于加粗格式修订后接受，加粗保留、修订气泡消失，其余格式修订不受影响

**导出核对**（保留）：字符格式修订剩余 2 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '仍是修订'}

*WordCraft 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：加粗、红色斜体、取消下划线新格式正确显示，格式修订以波浪下划线标示并带修订竖线；段落格式修订段有修订竖线，居中与首行缩进正确；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：选中“这几个字改为加粗” → 审阅 → 接受下拉 → 接受所选内容中的全部修订，状态栏提示已接受 1 处，导出该处 rPrChange 去掉、加粗保留，其余格式修订不变；直接点“接受”按钮对选区无反应，右侧气球框未及时消失

**导出核对**（保留）：字符格式修订剩余 2 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '仍是修订'}

*GenOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C12/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 待复核 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：转换器 PDF 不含修订与批注，未在界面查看（页面只显示新格式，无格式修订标示）

*Euro-Office 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C12/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：网页界面：格式修订以彩色框标示并带修订竖线，新格式（加粗、红色斜体、取消下划线）正确显示；往返：段落格式修订丢失

**编辑操作**（界面判定 可编辑）：协作 → 下一个定位到“这几个字改为加粗”的格式修订，同意后保持加粗、修订标记消失，其余格式修订不变

**导出核对**（保留）：字符格式修订剩余 2 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '仍是修订'}

*ONLYOFFICE 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p02.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export/p02.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export-edited/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出保留 4 处 w:rPrChange 与 w:pPrChange

**编辑操作**（界面判定 可编辑）：在 Changes 面板对第一处格式修订（加粗）点 ✓ 接受，待处理修订 19 → 18，文字仍为加粗（font-weight 700）

**导出核对**（保留）：字符格式修订剩余 2 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '仍是修订'}

*docx-editor 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：字符格式修订以虚下划线标出，但段落格式修订没有任何标记，也没有修订竖线

**编辑操作**（界面判定 可编辑）：set /revision[@id=8] revision.action=accept 接受“这几个字改为加粗”的格式修订

**导出核对**（保留）：字符格式修订剩余 2 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '仍是修订'}

*OfficeCLI 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C12/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：导出中 w:rPrChange/w:pPrChange 全部丢失，格式修订被直接接受

**编辑操作**（界面判定 不可用）：格式修订被直接接受，不显示修订标记，界面也无审阅选项卡

**导出核对**（部分）：字符格式修订剩余 0 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '已接受'}；其余字符格式修订也已消失（被一并接受或导出丢失）

*Univer 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C12/p02.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 待复核 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：显示待在界面中查看；导出中 3 处 w:rPrChange 与 1 处 w:pPrChange 全部丢失，格式变化被直接接受

**编辑操作**（界面判定 不可用）：格式修订直接按修改后的格式显示，没有修订标记，点击也不弹出接受/拒绝小窗，无法接受某一处格式修订

**导出核对**（部分）：字符格式修订剩余 0 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '已接受'}；其余字符格式修订也已消失（被一并接受或导出丢失）

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-02-after.webp)

[← C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md) · [C12-03 移动修订 →](https://quirekit.github.io/docx-bench/probes/C12-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
