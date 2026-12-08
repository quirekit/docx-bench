# C14-01 拼音指南

> HTML: https://quirekit.github.io/docx-bench/probes/C14-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C14-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md

C14 中文特殊排版 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改一处拼音文字与拼音字号
- **测试文件**: [documents/probes/docx/C14-中文特殊排版.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C14-01.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | 部分 | 丢失 | — |
| [MROffice](#mroffice) | 正确 | 部分 | 保留 | 待复核 |
| [WordCraft](#wordcraft) | 正确 | 可编辑 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 缺失 | — | 丢失 | — |
| [ONLYOFFICE](#onlyoffice) | 缺失 | 不可用 | 丢失 | 丢失 |
| [docx-editor](#docx-editor) | 缺失 | 不可用 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 不可用 | 丢失 | 保留 |
| [JitWord](#jitword) | 错误 | 不可用 | 丢失 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：与 Word 一致（字体替换）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C14/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：拼音标注位置与内容与 Word 一致；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 部分）：完整选中导入的拼音后“开始 → 拼音指南”只提示复杂导入注音暂不支持编辑，只能把“长大”重打成普通文字再加拼音，改为 cháng、字号 8 磅。

**导出核对**（保留）：拼音 11→11 处；新的拼音文字 ['cháng']；新的拼音字号（半磅）['16']

*QuireKit Classic 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C14/p01.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：拼音标注位置与多音字、词组整体标注与 Word 一致；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：开始选项卡（含溢出项）、文字效果下拉与右键都没有拼音指南入口，导出 EQ 拼音域保留

**导出核对**（无法判定）：拼音被写成 11 个 EQ 域而不是 w:ruby，只能比对域文本，无法确认是否改过

*WPS 网页版 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C14/p01.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: 部分 · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：拼音只显示零散字母（如 n、ng、è），大部分拼音字符缺失；往返后拼音文字同样残缺

**编辑操作**（界面判定 部分）：格式 → 注音对话框把“长”的注音改为 cháng；对话框无字号，只能改注音字符样式，全部注音一起变为 8 磅；原注音由多段文字组成，导入后只剩最后一段，导出同样丢失（编辑前已有）

**导出核对**（部分）：拼音 11→11 处；新的拼音文字 ['n', 'n', 'n']；新的拼音字号（半磅）['16']；同时有多处拼音文字改变，像是导出把原拼音改坏了

*LibreOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p01.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p01.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 待复核

**显示与往返**：拼音标注位置与内容与 Word 一致；点击正文后焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样导出相同；原样导出与原文件逐字节相同；pages 下 p08-p33 为旧轮次残留截图，判定只依据 p01-p07；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分）

**编辑操作**（界面判定 部分）：页面视图下该文件停在“草稿预览”无法编辑，要绕到 Web 版式；切过去后单击“长”的拼音 → 开始 → 拼音指南，把拼音改为 cháng、字号由 5 改为 8 磅，界面即时更新；导出 w:rt 为 cháng、hps=16，其余拼音不变

**导出核对**（保留）：拼音 11→11 处；新的拼音文字 ['cháng']；新的拼音字号（半磅）['16']

*MROffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C14/p01.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：与 Word 一致

**编辑操作**（界面判定 可编辑）：选中单个已标拼音的字 → 开始 → 拼音指南，对话框载入原拼音，改为 chang、字号 5 改 8 后生效；同时选两个已有拼音的字会报“只能加在纯文本上”，要逐字修改

**导出核对**（保留）：拼音 11→11 处；新的拼音文字 ['chang']；新的拼音字号（半磅）['16']

*WordCraft 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p01.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C14/edit/C14-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：拼音标注位置与内容与 Word 一致；带拼音的基础字之间略有空隙（如“拼 音”“长 大”），各行间距比 Word 紧；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：选中“行” → 格式 → 中文版式 → 拼音指南…：拼音由 háng 改为 xíng、字号由 5 改为 7 磅，界面即时更新；导出 w:rt 为 xíng、hps=14，其余拼音不变

**导出核对**（保留）：拼音 11→11 处；新的拼音文字 ['xíng']；新的拼音字号（半磅）['14']

*GenOffice 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C14/p01.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：带拼音的基础文字和拼音整体未显示（“拼音指南”“长大、银行、重复”“饕餮”均消失）；往返：拼音连同基础文字一起丢失

**内核抽样·edit**：与 ONLYOFFICE 一致：拼音指南连同底字都不显示；开始、插入选项卡都没有拼音指南入口

*Euro-Office 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C14/p01.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p01.webp)

*Euro-Office 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/euro-office/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/euro-office/C14/edit/C14-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：带拼音的基础文字和拼音整体未显示（“拼音指南”“长大、银行、重复”“饕餮”均消失）；往返：拼音连同基础文字一起丢失

**编辑操作**（界面判定 不可用）：拼音指南的拼音不显示；开始、插入选项卡中都没有拼音指南入口，无从修改

**导出核对**（未体现）：导出里没有任何拼音（原 11 处），拼音丢失

*ONLYOFFICE 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p01.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p01.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：带拼音的基础文字和拼音整体未显示（“拼音指南”“长大、银行、重复”“饕餮”均消失）；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 不可用）：带拼音的基础文字与拼音整体不显示（只剩“：每个汉字上方标注拼音。”），无法选中或修改拼音文字与字号，也没有拼音指南入口；旁边可以输入

**导出核对**（未体现）：拼音 11→11 处；新的拼音文字 无；新的拼音字号（半磅）无

*docx-editor 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p01.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：拼音标注位置与内容与 Word 一致，行距略紧；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 部分）：经通用路径 set .../ruby[1]/rt[1]/r[2] text=ǐ 改拼音文字、各 rt run size=7pt 改拼音字号；拼音指南属性 rubyPr/hps 设置报成功但未写入，ruby 在 help 中不是元素

**导出核对**（部分）：拼音 11→11 处；新的拼音文字 ['pǐn']；新的拼音字号（半磅）无

*OfficeCLI 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C14/p01.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 保留

**显示与往返**：拼音没有排在字上方，而是与基础文字一起缩成小字号排成一行（如“pīn 拼 yīn 音”）；往返后同样展开成行内小字，拼音指南丢失；编辑导出“【已编辑】”只出现在首段标题末尾

**编辑操作**（界面判定 不可用）：拼音与基础文字被展开成同一行小字，界面无拼音指南入口

**导出核对**（未体现）：导出里没有任何拼音（原 11 处），拼音丢失

*Univer 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C14/p01.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p01.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 保留

**显示与往返**：拼音没有排在字上方，而是与基础文字排成一行（如“pīn拼yīn音”）；往返后同样展开为行内文字，ruby 结构丢失；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页

**编辑操作**（界面判定 不可用）：拼音指南导入后展开成行内文字（拼音不在字上方）；没有拼音指南入口，把“zhǎng”改为“cháng”并设六号只是改普通文字，导出无 ruby

**导出核对**（未体现）：导出里没有任何拼音（原 11 处），拼音丢失

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C14/edit/C14-01-after.webp)

[← C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md) · [C14-02 带圈字符 →](https://quirekit.github.io/docx-bench/probes/C14-02/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
