# C12-01 插入与删除修订

> HTML: https://quirekit.github.io/docx-bench/probes/C12-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md

C12 审阅 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 接受一处插入、拒绝一处删除
- **测试文件**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C12-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 正确 | 部分 | 待复核 | 待复核 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 待复核 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 不可用 | 丢失 | 丢失 |
| [JitWord](#jitword) | 待复核 | 可编辑 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面（所有标记）判定：插入行内显示，删除不在行内、只在右侧批注框列出；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C12/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：新 pages 画出插入下划线、删除删除线、整段删除与修订竖线（与 ui/p01 一致）；修订颜色按类型而非作者色；往返与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：光标放进修订后用“审阅 → 接受当前修订”接受“周四”插入、“拒绝当前修订”拒绝“两天”删除，结果正确。

**导出核对**（保留）：已接受的插入 ['周四']，已拒绝（恢复）的删除 ['两天']；剩余修订 4 处

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C12/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面判定（含批注栏宽屏截图）：插入下划线与修订竖线正确，但删除内容不在行内显示，只在右侧批注栏列出；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：修订卡片上直接接受“插入：周四”、拒绝“删除：两天”；导出中两处修订消失、文字按预期保留，其余修订不变

**导出核对**（保留）：已接受的插入 ['周四']，已拒绝（恢复）的删除 ['两天']；剩余修订 4 处

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C12/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据界面与带页边批注的 PDF（pages-markup）：插入删除标记与左侧修订竖线与 Word 一致；往返后中文与数字间距略有变化

**编辑操作**（界面判定 可编辑）：右键 → 接受修订接受整段插入；右键 → 拒绝修订把删除的“两天”恢复为正文

**导出核对**（保留）：已接受的插入 ['这是整段插入的新段落']，已拒绝（恢复）的删除 ['两天']；剩余修订 4 处

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：12-07 补测 pages：插入下划线、删除删除线、整段插入与整段删除、修订竖线均显示；修订颜色按类型（插入青绿、删除红）而非作者色；导出需登录，往返待补跑

**编辑操作**（界面判定 可编辑）：审阅选项卡：光标放进插入的“周四”点接受当前更改，放进删除的“两天”点拒绝当前更改，两处修订标记消失、文字按预期保留，其余修订不受影响

**导出核对**（部分）：已接受的插入 ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落']，已拒绝（恢复）的删除 ['两天']；剩余修订 0 处；导出里再没有任何修订标记，其余修订被一并接受或丢失

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C12/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据带页边批注的 PDF（pages-markup）：插入删除标记与修订竖线与 Word 一致；往返后修订作者色不同

**编辑操作**（界面判定 可编辑）：审阅 → 接受 接受了插入“请各部门提前十分钟到场”，审阅 → 拒绝 拒绝删除后“周二”恢复为正文，其余修订保持不变

**导出核对**（保留）：已接受的插入 ['请各部门提前十分钟到场']，已拒绝（恢复）的删除 ['周二']；剩余修订 4 处

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：插入下划线、删除删除线、整段插入与整段删除及修订竖线与 Word 一致；删除段末显示段落标记；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：右键插入修订 → 接受插入，右键删除修订 → 拒绝删除，“周四”变为正文、“两天”恢复，其余修订保留

**导出核对**（保留）：已接受的插入 ['周四']，已拒绝（恢复）的删除 ['两天']；剩余修订 4 处

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C12/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据转换器 PDF：插入下划线、删除删除线均显示，整段插入删除含段落标记；页边无修订竖线

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C12/p01.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网页界面：插入与删除以作者色下划线/删除线显示，整段插入删除含段落标记；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：协作 → 下一个定位到删除修订“周二”，否决后恢复为普通文字；再按下一个定位到插入修订“周四”，同意后变为普通文字；其余修订保持不变

**导出核对**（保留）：已接受的插入 ['周四']，已拒绝（恢复）的删除 ['周二']；剩余修订 6 处

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 待复核 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：显示待在界面中查看；导出保留全部 w:ins/w:del 与四位作者，Word 中与原文件一致，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：在右侧 Changes 面板对插入“请各部门提前十分钟到场”点 ✓ 接受、对删除“两天”点 × 拒绝，待处理修订 21 → 19，“两天”恢复为正文

**导出核对**（部分）：已接受的插入 ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落']，已拒绝（恢复）的删除 ['两天']；剩余修订 0 处；导出里再没有任何修订标记，其余修订被一并接受或丢失

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：HTML 预览显示插入下划线、删除删除线，但插入为绿色、删除为红色（按类型而非作者着色），没有修订竖线；往返原样保存，【已编辑】只在首段

**编辑操作**（界面判定 可编辑）：set /revision[@id=1] revision.action=accept 接受插入“周四”，set /revision[@id=3] revision.action=reject 拒绝删除“两天”

**导出核对**（保留）：已接受的插入 ['周四']，已拒绝（恢复）的删除 ['两天']；剩余修订 4 处

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C12/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：显示待在界面中查看；导出 DOCX 中 w:ins/w:del 全部消失，修订被直接接受（删除内容丢掉、插入内容变为普通文字），批注部件也被删除；【已编辑】只在首段

**编辑操作**（界面判定 不可用）：修订内容不显示修订标记，界面无审阅选项卡、无接受或拒绝修订入口

**导出核对**（部分）：已接受的插入 ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落']，已拒绝（恢复）的删除 无；剩余修订 0 处

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C12/p01.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p01.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：显示待在界面中查看；导出保留 4 处 w:ins、4 处 w:del 与作者，Word 中与原文件一致；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致

**编辑操作**（界面判定 可编辑）：点击修订弹出“插入/删除 接受 拒绝”小窗，可逐处接受插入“周四”、拒绝删除“周二”；导出两处均变为普通文字，其余修订仍保留

**导出核对**（保留）：已接受的插入 ['周四']，已拒绝（恢复）的删除 ['周二']；剩余修订 4 处

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-01-after.webp)

[← C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) · [C12-02 格式修订 →](https://quirekit.github.io/docx-bench/probes/C12-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
