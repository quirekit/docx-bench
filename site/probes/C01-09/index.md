# C01-09 着重号

> HTML: https://quirekit.github.io/docx-bench/probes/C01-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C01-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md

C01 字符格式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 给一段文字加着重号
- **测试文件**: [documents/probes/docx/C01-字符格式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C01-09.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 错误 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 部分 | 保留 | 保留 |
| [MROffice](#mroffice) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 偏差 | 仅保留 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 缺失 | — | 丢失 | — |
| [ONLYOFFICE](#onlyoffice) | 缺失 | 不可用 | 丢失 | 丢失 |
| [docx-editor](#docx-editor) | 缺失 | 不可用 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 缺失 | 不可用 | 丢失 | 丢失 |
| [JitWord](#jitword) | 缺失 | 不可用 | 丢失 | 丢失 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C01/p09.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：点式着重号正确，逗号式着重号未显示

**编辑操作**（界面判定 可编辑）：格式设置 → 文本 → 着重号选“圆点”，逗号形着重号改为圆点

**导出核对**（部分）：只把已有着重号文字改了类型（dot），没有给新文字加

*QuireKit Classic 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 部分）：开始选项卡、右键→字体面板与下划线样式里都没有着重号入口，只能用格式刷从已有着重号文字复制，导出 em=dot

**导出核对**（保留）：新增 7 个字着重号，类型 dot

*WPS 网页版 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WPS 网页版 p09](https://quirekit.github.io/docx-bench/img/kdocs/C01/p09.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：逗号式着重号离字稍远

**编辑操作**（界面判定 可编辑）：字体对话框“着重号”下拉选“点”，页面显示字下点；导出写成 underDot（样本原为 dot），仍是着重号

**导出核对**（保留）：新增 10 个字着重号，类型 underDot

*MROffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C01/p09.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-09-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：点式着重号画在字上方（Word 在下方）

**编辑操作**（界面判定 可编辑）：Format → Character → Font Effects → Emphasis mark 选 Dot，可选在文字上方或下方；导出为 w:em dot

**导出核对**（保留）：新增 4 个字着重号，类型 dot

*LibreOffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p09.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-09-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：点式着重号画在字上方（Word 在下方），逗号形着重号画成字上方的小点

**编辑操作**（界面判定 仅保留）：点式着重号显示正确；功能区、字体对话框（⌘D）和右键菜单都没有着重号入口，加不了着重号

**导出核对**（未体现）：没有新增或改类型的着重号

*WordCraft 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p09.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：点式着重号在字下方、逗号式着重号在字上方，与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：右键 → 字体… → 着重号下拉选“点”，给“着重号与 Word 一致”一段加点式着重号，界面显示字下圆点，导出为 em dot

**导出核对**（保留）：新增 10 个字着重号，类型 dot

*GenOffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C01/p09.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 缺失 · 编辑: — · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：点式与逗号式着重号均未显示；往返：点式与逗号式着重号丢失

*Euro-Office 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C01/p09.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p09.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：两种着重号均未显示；往返：着重号丢失

**编辑操作**（界面判定 不可用）：着重号未显示；开始选项卡与 段落高级设置 → 字体 中都没有着重号设置，无从修改

**导出核对**（未体现）：没有新增或改类型的着重号

*ONLYOFFICE 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p09.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p09.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p09.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：两种着重号均未显示（往返中仍保留）

**编辑操作**（界面判定 不可用）：着重号本身不显示，且格式菜单、工具栏与右键菜单都没有着重号入口

**导出核对**（未体现）：没有新增或改类型的着重号

*docx-editor 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p09.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：点式着重号画在字上方（Word 在下方），逗号式正确

**编辑操作**（界面判定 可编辑）：set run em=dot 给“着重号（逗号）：”标签文字加点式着重号

**导出核对**（保留）：新增 8 个字着重号，类型 dot

*OfficeCLI 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C01/p09.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C01/edit/C01-09-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：两种着重号均未显示；往返后着重号丢失

**编辑操作**（界面判定 不可用）：着重号不显示，开始选项卡、右键与段落把手菜单也无着重号入口

**导出核对**（未体现）：没有新增或改类型的着重号

*Univer 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C01/p09.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p09.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p09.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 丢失 · 往返·编辑后: 丢失

**显示与往返**：点式与逗号式着重号均未显示；导出不含着重号

**编辑操作**（界面判定 不可用）：导入的点式与逗号式着重号都不显示；“开始”的下划线、大小写等下拉与各功能区均无着重号入口

**导出核对**（未体现）：没有新增或改类型的着重号

*JitWord 显示 (p02-p03)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-09-after.webp)

[← C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md) · [C01-10 隐藏文字 →](https://quirekit.github.io/docx-bench/probes/C01-10/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
