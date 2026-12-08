# C12-06 多作者

> HTML: https://quirekit.github.io/docx-bench/probes/C12-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C12-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md

C12 审阅 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 只接受某一位作者的修订
- **测试文件**: [documents/probes/docx/C12-审阅.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C12-06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 部分 | 部分 |
| [QuireKit Classic](#classic) | 偏差 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 部分 | 部分 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 保留 | — |
| [MROffice](#mroffice) | 偏差 | 部分 | 待复核 | 待复核 |
| [WordCraft](#wordcraft) | 偏差 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 待复核 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 部分 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 待复核 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 不可用 | 丢失 | 丢失 |
| [JitWord](#jitword) | 待复核 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：界面判定：修订与批注按作者区分颜色，批注回复成串显示；往返后部分批注丢失作者缩写

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C12/p06.webp)

*往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p06.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：依据新 pages：四位作者的修订都显示，“实施日期另行通知”加粗已显示，但修订颜色按类型（插入绿、删除红）而非按作者区分；“术语”上两条批注只见锚点，卡片不在页面内

**编辑操作**（界面判定 部分）：“接受”菜单只有“接受文档中全部修订”，没有按作者筛选或接受的入口，只能逐条找到审阅者甲的修订单独接受。

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}；已清空 ['审阅者甲']，部分减少 无，未动 ['审阅者乙', '审阅者丙', '审阅者丁']

*QuireKit Classic 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C12/p06.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：四位作者的修订与批注都显示，但修订颜色全部为红色，未按作者区分；往返：部分批注作者缩写丢失，[丙3] 变成 [3]

**编辑操作**（界面判定 可编辑）：审阅→修订设置→修订筛选只看审阅者丙，逐条在卡片点对勾接受 3 条（无一键接受某作者全部），导出丙的修订消失、其他作者保留

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者甲': 1, '审阅者乙': 1, '审阅者丁': 1}；已清空 ['审阅者丙']，部分减少 无，未动 ['审阅者甲', '审阅者乙', '审阅者丁']

*WPS 网页版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C12/p06.webp)

*往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p06.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p06.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C12/edit/C12-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据界面与带页边批注的 PDF（pages-markup）：修订按作者区分颜色，两条批注按作者着色；往返后中文与数字间距略有变化

**编辑操作**（界面判定 可编辑）：编辑 → 修订 → 管理，筛选页按作者“审阅者乙”过滤后全部接受，只有乙的删除“初步”被接受，其他作者的修订保留

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者甲': 1, '审阅者丙': 1, '审阅者丁': 1}；已清空 ['审阅者乙']，部分减少 无，未动 ['审阅者甲', '审阅者丙', '审阅者丁']

*LibreOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p06.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 部分 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：12-07 补测 pages：四位作者的修订都显示，但颜色按类型而非按作者区分；“实施日期另行通知”加粗未显示，只有格式修订标记；导出需登录，往返待补跑

**编辑操作**（界面判定 部分）：审阅 → 显示标记 → 特定审阅者可只勾选“审阅者甲”，再用“接受”下拉 → 接受所有显示的更改，甲的正文插入删除（含整段插入/删除）被接受，乙、丙的修订保留；但甲的表格整行插入未被接受，导出该行 trPr 中仍有审阅者甲的 w:ins

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}；已清空 ['审阅者甲']，部分减少 无，未动 ['审阅者乙', '审阅者丙', '审阅者丁']

*MROffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C12/p06.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：依据带页边批注的 PDF（pages-markup）：修订按作者区分颜色，但丙、丁两条批注合在同一框内同色显示，批注范围高亮从段首开始

**编辑操作**（界面判定 部分）：审阅 → 显示标记只有“所有标记/无标记”，接受菜单没有按审阅者筛选或“接受所有显示的修订”；只能逐条把光标放进审阅者甲的插入再 接受，导出其余三位作者的修订保留

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}；已清空 ['审阅者甲']，部分减少 无，未动 ['审阅者乙', '审阅者丙', '审阅者丁']

*WordCraft 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p06.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面：四位作者的修订按作者区分颜色（具体颜色与 Word 不同），格式修订与两条批注在批注栏显示；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：审阅 → 接受下拉列出各审阅者，选“接受 审阅者丁 的所有修订”，只接受丁的格式修订（加粗保留），甲、乙、丙的插入删除仍在；导出审阅者丁的修订全部清除；显示标记中也可按审阅者筛选

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1}；已清空 ['审阅者丁']，部分减少 无，未动 ['审阅者甲', '审阅者乙', '审阅者丙']

*GenOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C12/p06.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 待复核 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：转换器 PDF 不含批注，未在界面查看（PDF 中修订按作者区分颜色）；往返：各作者修订与批注保留，但丁对丙批注的回复关系丢失，变成独立批注

**内核抽样·edit**：与 ONLYOFFICE 一致：协作 → 同意只有“同意当前更改/同意所有更改”，显示模式也没有按审阅者筛选，只能逐条接受某位作者的修订

*Euro-Office 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C12/p06.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p06.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C12/edit/C12-06-before.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：网页界面：修订按作者区分颜色；批注只显示范围高亮，内容需打开批注侧栏；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 部分）：协作选项卡的同意只有“当前更改/所有更改”，显示模式也没有按审阅者筛选；只能用下一个逐条查看气球中的作者，手动同意审阅者甲的“第一阶段”插入，无法一次只接受某一位作者的修订

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}；已清空 ['审阅者甲']，部分减少 无，未动 ['审阅者乙', '审阅者丙', '审阅者丁']

*ONLYOFFICE 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p06.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出保留四位作者的修订、批注与时间

**编辑操作**（界面判定 可编辑）：在 Changes 面板点作者标签只显示审阅者甲，再点“Accept all changes shown”，待处理 14 → 10；重新显示全部作者后，甲的卡片剩 0 张、乙丙丁的卡片仍有 11 张

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1}；已清空 ['审阅者甲']，部分减少 无，未动 ['审阅者乙', '审阅者丙', '审阅者丁']

*docx-editor 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p06.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：修订按类型而非作者着色（作者只在悬停提示里），批注只显示图标

**编辑操作**（界面判定 可编辑）：set '/revision[@author=审阅者丙]' revision.action=accept 只接受审阅者丙的修订，其他作者的修订保留；移动修订接受后残留一个无结束标记的 moveToRangeStart

**导出核对**（保留）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者甲': 1, '审阅者乙': 1, '审阅者丁': 1}；已清空 ['审阅者丙']，部分减少 无，未动 ['审阅者甲', '审阅者乙', '审阅者丁']

*OfficeCLI 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C12/p06.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C12/edit/C12-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：导出中多作者修订与批注全部丢失，修订被直接接受

**编辑操作**（界面判定 不可用）：多作者修订不显示，无作者区分，也无按作者接受或拒绝的入口

**导出核对**（部分）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {}；已清空 ['审阅者甲', '审阅者乙', '审阅者丙', '审阅者丁']，部分减少 无，未动 无；清空了不止一位作者的修订（像是全部接受）

*Univer 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C12/p06.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p06.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p06.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 待复核 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：显示待在界面中查看；甲、乙、丙的插入/删除与作者保留，审阅者丁的格式修订（w:rPrChange）与两条批注丢失

**编辑操作**（界面判定 部分）：修订不按作者区分颜色、弹窗不显示作者，“审阅”只有全部接受/拒绝；只能逐条点修订弹窗，接受审阅者甲的插入后导出乙、丙修订仍在

**导出核对**（部分）：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1}；已清空 ['审阅者甲', '审阅者丁']，部分减少 无，未动 ['审阅者乙', '审阅者丙']；清空了不止一位作者的修订（像是全部接受）

*JitWord 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C12/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-06-after.webp)

[← C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md) · [C13-01 行内公式 →](https://quirekit.github.io/docx-bench/probes/C13-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
