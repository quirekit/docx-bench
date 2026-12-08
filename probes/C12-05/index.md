# C12-05 批注、回复与已解决

> HTML: https://quirekit.github.io/docx-bench/probes/C12-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md

C12 审阅 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 回复一条批注，把一条批注标为已解决
- **测试文件**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C12-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 部分 | 部分 |
| [QuireKit Classic](#classic) | 待复核 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 部分 | 部分 |
| [LibreOffice](#libreoffice) | 正确 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 待复核 | 可编辑 | 待复核 | 待复核 |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 待复核 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 待复核 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 不可用 | 丢失 | 丢失 |
| [JitWord](#jitword) | 待复核 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：界面判定：批注、回复与已解决（灰显）都在批注栏显示；往返后批注丢失作者缩写（[甲1] 变为 [1]）

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C12/p05.webp)

*往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p05.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：新 pages 只画出两处批注锚点下划线，批注卡片不在页面内，界面截图只有首页，无法核对回复与已解决状态；往返后 Word 中回复与已解决（淡显）均保留

**编辑操作**（界面判定 可编辑）：在“批注与修订”面板点开批注卡片输入回复并发送，再用“审阅 → 标为已解决”，线程新增回复并标为已解决。

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 1 条

*QuireKit Classic 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C12/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：两条批注与回复在批注栏显示，但已解决的线程与未解决的外观相同（Word 淡显）；往返：批注作者缩写丢失，[甲1] 变成 [1]

**编辑操作**（界面判定 可编辑）：在批注卡片输入框回复并发送，点卡片上的对勾标为已解决；导出中回复挂在原批注下（paraIdParent）且 done=1

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 2 条

*WPS 网页版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C12/p05.webp)

*往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p05.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p05.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据界面与带页边批注的 PDF（pages-markup）：批注、回复与已解决标记显示在页边批注栏

**编辑操作**（界面判定 部分）：批注右键 → 回复批注、已解决会话可用，导出回复挂在第一条批注下、整串 done=1；但回复正文被自动加上“Reply to 审阅者丁 (2026/03/06, 16:30): …”引用，作者与内容都不是被回复的批注

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 2 条

*LibreOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p05.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：12-07 补测 pages 只画出两处批注锚点底纹，批注卡片不在页面内，无法核对回复与已解决状态；导出需登录，往返待补跑

**编辑操作**（界面判定 可编辑）：审阅 → 批注打开批注窗格，在第一条批注下的“回复……”框输入并点回复，再把光标放进批注范围点功能区“解决”，窗格显示“重新打开”

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 2 条

*MROffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C12/p05.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据带页边批注的 PDF（pages-markup）：批注与回复成串显示，但已解决批注未灰显，批注范围高亮从段首开始（应只覆盖被批注文字）

**编辑操作**（界面判定 可编辑）：批注卡片 → 答复 输入回复并 Post，再点 解决 把第一条批注标为已解决；导出含新回复且第一条 done=1。卡片上已解决状态只体现在按钮变为“重新打开”，没有变灰

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 1 条

*WordCraft 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p05.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面：第一条批注与回复在批注栏成串显示；已解决的第二条批注（含回复）整条隐藏，Word 中淡显；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：右键 → 回复批注 在批注卡片中回复，右键 → 解决批注 把该批注及回复标为已解决（批注从侧栏隐藏）

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 2 条

*GenOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C12/p05.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 待复核 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：转换器 PDF 不含修订与批注，未在界面查看；往返：批注内容与作者保留，但回复关系与已解决状态丢失（commentsExtended 的 paraId 全写成 00000001），回复变成独立批注、已解决不再灰显

*Euro-Office 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C12/p05.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网页界面：批注范围高亮，但页面不显示批注框，内容、回复与已解决状态需打开批注侧栏查看；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：左侧批注面板：在第一条批注下“添加回复”输入回复并提交；再点该批注的解决按钮标为已解决；原已解决批注仍显示为已解决

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 1 条

*ONLYOFFICE 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p05.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出保留 6 条批注、3 条回复关系与 2 条已解决状态

**编辑操作**（界面判定 可编辑）：点开第一条批注卡片，在“Reply…”框输入回复并回车成功，再点 ✓（Resolve）标为已解决，卡片变为可“Reopen”

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 2 条

*docx-editor 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：批注只以高亮和图标显示，内容需悬停才能看到，回复不成线程，已解决状态没有显示

**编辑操作**（界面判定 可编辑）：add --type comment parentId=32 回复第一条批注，set comment done=true 标为已解决

**导出核对**（保留）：新增回复 1 条；新标为已解决的批注 1 条

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C12/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：导出中 comments.xml、commentsExtended.xml 等批注部件与批注范围全部丢失

**编辑操作**（界面判定 不可用）：批注只显示锚点下划线，不显示批注卡片，界面无回复、解决或新建批注入口

**导出核对**（未体现）：新增回复 0 条；新标为已解决的批注 0 条

*Univer 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C12/p05.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p05.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 待复核 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：显示待在界面中查看；导出 comments.xml 为空，4 处批注范围与引用、回复关系、已解决状态（commentsExtended.xml）全部丢失

**编辑操作**（界面判定 不可用）：导入后批注只剩正文高亮，评论列表显示 0 条、点击高亮也看不到批注内容，无法回复或标为已解决；导出不含任何批注

**导出核对**（未体现）：新增回复 0 条；新标为已解决的批注 0 条

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-05-after.webp)

[← C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md) · [C12-06 多作者 →](https://quirekit.github.io/docx-bench/probes/C12-06/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
