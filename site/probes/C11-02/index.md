# C11-02 跨页续排的长脚注

> HTML: https://quirekit.github.io/docx-bench/probes/C11-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C11-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md

C11 脚注与尾注 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改跨页长脚注的文字
- **测试文件**: [documents/probes/docx/C11-脚注与尾注.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C11-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 偏差 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 部分 | 部分 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 部分 | — |
| [MROffice](#mroffice) | 错误 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 偏差 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 偏差 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 可编辑 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 可编辑 | 保留 | 保留 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 偏差 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：跨页续排生效，续页脚注区仍是短分隔线，缺“（转下页）”通知；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p03-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C11/p03.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C11/p04.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C11/p05.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C11/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：新节另起一页，长脚注跨页续排，有“（转下页）”通知，续接分隔线与 Word 一致；本节脚注 2 位置正确

**编辑操作**（界面判定 可编辑）：点击长脚注引用后经“插入 → 注释 → 编辑注释”进入脚注正文，修改文字后脚注跨页续排正常。

**导出核对**（保留）：长脚注 763→768 字，相似度 1.00

*QuireKit Classic 显示 (p03-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C11/p03.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C11/p04.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C11/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：长脚注跨页续排生效，但缺“（转下页）”续接通知；往返：“（转下页）”续页提示丢失，footnotes 中没有 continuationNotice

**编辑操作**（界面判定 可编辑）：在页面底部长脚注开头直接输入“【脚注已改】”，导出 footnotes 中修改生效且其余内容保留

**导出核对**（保留）：长脚注 763→769 字，相似度 1.00

*WPS 网页版 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C11/p03.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C11/p04.webp)

*往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p03.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p03.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：跨页续排生效，缺“（转下页）”；编号为带圈数字且延续上节（⑥⑦），应为每节重新编号的阿拉伯数字；往返后同样编号错误且通知丢失

**编辑操作**（界面判定 可编辑）：直接点进页底长脚注，在开头输入“（已改）”，脚注重排后仍续排到下一页

**导出核对**（保留）：长脚注 763→767 字，相似度 1.00

*LibreOffice 显示 (p03-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p03.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p04.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p05.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p03.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：长脚注跨页续排生效，但正文末行“长脚注的引用位于本段¹，其后强制分页”被脚注区压住、只露出上半截；缺“（转下页）”，续接分隔线为通栏长线（Word 为短线）

**编辑操作**（界面判定 可编辑）：在页底脚注区单击跨页长脚注文字即可直接修改，导出 footnotes.xml 中该脚注为“这是一条很长的（已改）脚注…”

**导出核对**（保留）：长脚注 763→767 字，相似度 1.00

*MROffice 显示 (p03-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C11/p04.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C11/p05.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：跨页续排与“（转下页）”正确，但编号显示为带圈①②（应为阿拉伯数字 1、2）且未上标，续接分隔线为通栏（Word 为短线）

**编辑操作**（界面判定 可编辑）：在页面底部直接点入长脚注插入 LFN，脚注仍跨页续排并保留“转下页”提示

**导出核对**（保留）：长脚注 763→766 字，相似度 1.00

*WordCraft 显示 (p03-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p03.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p04.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p05.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：含长脚注引用的末行被推到下一页，长脚注整条排在 p04，没有跨页续排，也没有“（转下页）”通知和续接分隔线；p05 本节脚注 2 正确。p04 界面截图左侧被裁，结合导出页核对；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：双击跨页长脚注弹出“编辑脚注”纯文本框，在开头加“【已改】”后确定；导出 footnotes.xml 已写入且三段结构保留，但界面上的脚注不刷新，要重新打开文件才显示新文字；脚注只能按纯文本改，不能改格式

**导出核对**（保留）：长脚注 763→767 字，相似度 1.00

*GenOffice 显示 (p03-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C11/p04.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C11/p05.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：跨页续排生效，但缺“（转下页）”通知，续接分隔线为通栏，本探针前多出一页空白（p03）；往返：标点压缩设置（compressPunctuation）丢失，长段落换行位置略变（不降级）

*Euro-Office 显示 (p04-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C11/p04.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C11/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C11/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：跨页续排生效，但缺“（转下页）”通知，续接分隔线为通栏（Word 为短线），本探针前多出一页空白；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：直接在页面底部脚注区单击，在长脚注开头和续排到下一页的部分各加入文字，脚注随之重排

**导出核对**（保留）：长脚注 763→776 字，相似度 0.99

*ONLYOFFICE 显示 (p03-p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p03.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p04.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p06.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 可编辑）：在跨页长脚注续排部分末尾点击并输入“（改）”成功，脚注仍续排在下一页

**导出核对**（保留）：长脚注 763→766 字，相似度 1.00

*docx-editor 显示 (p03-p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p03.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p04.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：长脚注没有跨页续排，在正文后整段重复显示多次，无续接分隔线和“（转下页）”，探针标题与正文被分到不同页并夹着大量空白页

**编辑操作**（界面判定 可编辑）：set /footnote[@footnoteId=7]/p[1]/r[3] text= 修改长脚注首段文字，续排的后两段保留；直接 set 脚注 text 会清空后两段，需改 run

**导出核对**（部分）：长脚注 763→388 字，相似度 0.67；脚注内容被大幅改写或缩短（原有文字丢失）

*OfficeCLI 显示 (p03-p24)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C11/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C11/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C11/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C11/p06.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：长脚注跨页续排并带“（转下页）”，下一页先续排再接本页脚注 2；第二页正文与续排同页（Word 续排单独一页，分页不同）

**编辑操作**（界面判定 可编辑）：点击页面底部脚注区可直接在续排的长脚注末尾输入文字，显示与导出 footnotes.xml 均生效

**导出核对**（保留）：长脚注 763→769 字，相似度 1.00

*Univer 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C11/p03.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C11/p04.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：长脚注及其引用标记不显示，续排与“（转下页）”无从体现；导出中脚注全部丢失

**编辑操作**（界面判定 不可用）：长脚注及其引用标记都不显示，也没有脚注入口，无法修改脚注文字

**导出核对**（未体现）：导出里本探针没有脚注引用

*JitWord 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C11/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-02-after.webp)

[← C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md) · [C11-03 尾注位置 →](https://quirekit.github.io/docx-bench/probes/C11-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
