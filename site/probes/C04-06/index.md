# C04-06 项目符号

> HTML: https://quirekit.github.io/docx-bench/probes/C04-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C04-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md

C04 编号与列表 · 常用

- **显示看什么**: 符号字体、图片项目符号
- **编辑操作**: 把项目符号改为另一个符号或图片
- **测试文件**: [documents/probes/docx/C04-编号与列表.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C04-06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 部分 | 部分 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 部分 | 部分 |
| [MROffice](#mroffice) | 错误 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 部分 | — |
| [WordCraft](#wordcraft) | 错误 | 可编辑 | 部分 | — |
| [GenOffice](#genoffice) | 偏差 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 可编辑 | 部分 | 部分 |
| [docx-editor](#docx-editor) | 偏差 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 偏差 | 可编辑 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 部分 | 保留 | 保留 |
| [JitWord](#jitword) | 错误 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：界面中 Symbol 圆点、Wingdings 箭头/方块/对勾与图片项目符号均正确（缺失只出现在 PDF）；往返后图片项目符号在 Word 中明显放大

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C04/p06.webp)

*往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export/p06.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export-edited/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：Symbol 圆点、Wingdings 箭头/方块/对勾、宋体●与蓝色方块图片项目符号均正确；对勾字形略有不同（字体替换）

**编辑操作**（界面判定 可编辑）：开始 → 项目符号下拉选“菱形”，第一级符号改为 ◆

**导出核对**（保留）：“Symbol”的项目符号由 'sym-dot' 变为 '◆'

*QuireKit Classic 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C04/p06.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-06-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：界面截图判定；符号字体项目符号正确；图片项目符号（蓝色方块）显示为黑色圆点；往返：图片项目符号回开后明显放大

**编辑操作**（界面判定 可编辑）：开始 → 项目符号下拉选另一种预设符号（Wingdings 菱形），导出生效；只有 8 种预设，没有自定义符号或图片符号入口

**导出核对**（保留）：“Symbol”的项目符号由 'sym-dot' 变为 '\uf075'

*WPS 网页版 显示 (p07)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C04/p07.webp)

*往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export/p06.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export-edited/p06.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：Symbol 与 Wingdings 项目符号正确（方块偏小、偏灰）；第五级宋体●显示为小圆点；两个图片项目符号显示成普通圆点•

**编辑操作**（界面判定 可编辑）：开始 → 项目符号下拉库里选 ◆，一级符号改为菱形，导出为新的项目符号定义

**导出核对**（保留）：“Wingdi”的项目符号由 '\uf0d8' 变为 '◆'

*MROffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：显示：第五级宋体●项目符号变成小圆点，图片符号略大；往返：图片项目符号放大约一倍、所在行距变大

**编辑操作**（界面判定 可编辑）：Format → Bullets and Numbering → Unordered 把一级圆点改为方框符号，其他级别不变（Image 页可选图片符号）

**导出核对**（保留）：“Symbol”的项目符号由 'sym-dot' 变为 '\uf057'

*LibreOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p06.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C04/reopen/export/p06.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：符号字体项目符号正确，但图片项目符号显示成普通圆点•，第五级宋体●变小；往返：导出丢失图片项目符号（lvlPicBulletId 与图片），Word 中变成圆点

**编辑操作**（界面判定 可编辑）：开始 → 项目符号下拉把圆点改为菱形 ◆，即时生效；另有 Define New Bullet 自定义入口

**导出核对**（保留）：“Symbol”的项目符号由 'sym-dot' 变为 '◆'

*WordCraft 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p06.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C04/reopen/export/p06.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：Symbol 圆点、Wingdings 箭头/方块/对勾与图片项目符号均显示；图片项目符号明显大于 Word 的 9 磅，宋体●比 Word 小；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：开始 → 项目符号 → 定义新项目符号（有符号与图片两页）改为 ★，但只作用于当前段并改变缩进，同级“回到第一级”未随之变化

**导出核对**（保留）：“Symbol”的项目符号由 'sym-dot' 变为 '★'

*GenOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：符号字体项目符号正确，但图片项目符号显示成普通圆点•；往返：图片项目符号丢失，变为圆点

*Euro-Office 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C04/p06.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C04/reopen/export/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 可编辑 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：符号字体项目符号正确，但图片项目符号显示成普通圆点•；往返：图片项目符号丢失，变成圆点

**编辑操作**（界面判定 可编辑）：开始 → 项目符号下拉：把 Symbol 圆点换为项目符号库中的另一符号

**导出核对**（保留）：“Symbol”的项目符号由 'sym-dot' 变为 '§'

*ONLYOFFICE 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p06.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export/p06.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export-edited/p06.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 偏差 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：符号字体与图片项目符号正确；第五级宋体●显示为小圆点

**编辑操作**（界面判定 仅保留）：项目符号按钮只能开关列表，没有选择符号或图片项目符号的入口

**导出核对**（未体现）：各层项目符号的字符、字体和图片设置都与原文一致

*docx-editor 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p06.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：符号字体正确；图片项目符号约为 Word 的三倍大，所在行距变大

**编辑操作**（界面判定 可编辑）：set /numbering/abstractNum[@id=5]/level[0] lvlText=■ font=宋体，项目符号改为方块；没有图片项目符号的属性

**导出核对**（保留）：“Symbol”的项目符号由 'sym-dot' 变为 '■'

*OfficeCLI 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C04/p06.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C04/edit/C04-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：Symbol 字体圆点与两个图片项目符号显示为方框；第五级宋体●变成小圆点；Wingdings 箭头、方块、对勾正确

**编辑操作**（界面判定 部分）：编号下拉的项目符号预设可把符号改成 ❖，但原 Symbol 字体与图片项目符号显示为方块，无自定义符号或图片符号入口

**导出核对**（未体现）：各层项目符号的字符、字体和图片设置都与原文一致

*Univer 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C04/p06.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：Symbol 字体圆点显示为方框缺字符，两个图片项目符号也显示为方框；Wingdings 箭头、方块、对勾与宋体●正确；往返后 Symbol 圆点恢复正常，图片项目符号变成普通圆点

**编辑操作**（界面判定 部分）：无序列表没有符号库或图片项目符号入口；只能在“编号下拉 → Word 编号设置”的模板框手输 ◆ 绕路替换，导出为 decimal 格式加文字 ◆

**导出核对**（保留）：“Symbol”的项目符号由 'sym-dot' 变为 '◆'

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-06-after.webp)

[← C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md) · [C04-07 编号后的制表符与空格 →](https://quirekit.github.io/docx-bench/probes/C04-07/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
