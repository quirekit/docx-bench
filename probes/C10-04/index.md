# C10-04 超链接与书签

> HTML: https://quirekit.github.io/docx-bench/probes/C10-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md

C10 域与引用 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改超链接地址，新增一个书签并链接到它
- **测试文件**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C10-04.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 可编辑 | 部分 | — |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 偏差 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C10/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：超链接使用文档主题超链接色，书签与内部链接正确

**编辑操作**（界面判定 可编辑）：Cmd+K“编辑链接”改外部链接地址，“插入 → 书签”新增书签，再用“插入链接 → 书签”把文字链接到它。

**导出核对**（保留）：新外部地址 ['https://example.net/changed']；新书签 ['新书签']，其中被链接的 ['新书签']

*QuireKit Classic 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C10/p04.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-04-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：外部、域写法与内部书签超链接均显示为链接样式；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：右键“超链接→编辑链接”改地址；右键“插入书签”新建书签，Cmd+K 选“书签”链接到它，导出 HYPERLINK \l 与书签均在；默认书签名含全角冒号

**导出核对**（保留）：新外部地址 ['https://example.net/edited']；新书签 ['书签3：这里有一个NewMark1空']，其中被链接的 ['书签3：这里有一个NewMark1空']

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：往返后内部链接文字“返回第 1 章”变成“返回第 1 1”

**编辑操作**（界面判定 可编辑）：右键 → 编辑超链接把地址改为 https://example.net/；插入 → 书签在标题处新增 bench_new，超链接 → 文档 → 目标 bench_new 新建内部链接

**导出核对**（保留）：新外部地址 ['https://example.net']；新书签 ['bench_new']，其中被链接的 ['bench_new']

*LibreOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p04.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p04.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：外部、域写法与内部书签超链接均显示为链接样式

**编辑操作**（界面判定 可编辑）：光标放进外部链接，插入 → 插入链接对话框改地址为 https://example.net/changed；选中正文用插入 → 书签 → 插入书签添加“新书签”，再选中“外部超链接”用插入链接 → 本文档中的位置链到它，导出 hyperlink 与 bookmark 正确（书签名被加上 Mrbk_ 前缀）

**导出核对**（保留）：新外部地址 ['https://example.net/changed']；新书签 ['Mrbk_新书签']，其中被链接的 ['Mrbk_新书签']

*MROffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C10/p04.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 部分）：插入 → 书签可新建 bkx，插入超链接选“本文档中的位置”可链到 bkx；但链接对话框不读出已有地址，改外部链接只能重新选中文字再设地址（ex.org），重设后的链接与新链接都不带超链接样式

**导出核对**（保留）：新外部地址 ['ex.org']；新书签 ['bkx']，其中被链接的 ['bkx']

*WordCraft 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p04.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：超链接颜色与下划线、书签段落与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：右键 → 编辑超链接改地址；插入 → 书签 新建书签 EditBookmark，插入 → 链接 → 本文档 选中该书签生成内部链接

**导出核对**（保留）：新外部地址 ['https://example.net/edited']；新书签 ['EditBookmark']，其中被链接的 ['EditBookmark']

*GenOffice 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C10/p04.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：往返：标点压缩设置（compressPunctuation）丢失，长段落换行位置略变（不降级）

*Euro-Office 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C10/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键超链接 → 链接 → 编辑链接改地址为 https://example.net/；引用 → 书签新增“新书签”；再用引用 → 链接 → 放入文件中把一段文字链接到该书签

**导出核对**（保留）：新外部地址 ['https://example.net']；新书签 ['新书签']，其中被链接的 ['新书签']

*ONLYOFFICE 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p04.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 部分）：右键“Edit link”把地址改为 https://example.net/changed；“插入 → Bookmark…”新增书签“新书签”；链接对话框只有显示文字与 URL，没有“本文档中的位置”，只能手工输入 #新书签

**导出核对**（保留）：新外部地址 ['https://example.net/changed']；新书签 ['新书签']，其中被链接的 ['新书签']

*docx-editor 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p04.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：行距偏紧（非检查点）

**编辑操作**（界面判定 可编辑）：set hyperlink url 修改外链地址，add --type bookmark 新增书签，add --type hyperlink anchor=新增书签 链到它

**导出核对**（保留）：新外部地址 ['https://example.net/new']；新书签 ['新增书签']，其中被链接的 ['新增书签']

*OfficeCLI 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C10/p04.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：超链接颜色略偏蓝，与主题色接近

**编辑操作**（界面判定 部分）：点击超链接弹出的编辑按钮把地址改为 https://example.com/edited 成功，但插入选项卡与右键均无书签入口

**导出核对**（未体现）：新外部地址 无；新书签 无，其中被链接的 无

*Univer 显示 (p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C10/p04.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：超链接文字显示为粗体且下划线加粗；往返后外部链接保留，但屏幕提示丢失，“示例书签”“插入点书签”丢失，书签内部链接目标变成不存在的“____”

**编辑操作**（界面判定 部分）：点击超链接→编辑可改地址，导出 rels 为新地址；界面没有插入书签的入口，无法新增书签再链接到它

**导出核对**（部分）：新外部地址 ['https://example.com/docs-v2']；新书签 ['H_2209be21_1ea7_4859_8961_b1129e2b85']，其中被链接的 无

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-04-after.webp)

[← C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md) · [C10-05 日期与文档属性域 →](https://quirekit.github.io/docx-bench/probes/C10-05/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
