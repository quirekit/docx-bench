# C03-05 直接格式覆盖样式

> HTML: https://quirekit.github.io/docx-bench/probes/C03-05/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C03-05/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md

C03 样式 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 对样式段落清除直接格式，恢复为样式格式
- **测试文件**: [documents/probes/docx/C03-样式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C03-05.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 偏差 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 偏差 | 受损 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 偏差 | 可编辑 | 保留 | — |
| [WordCraft](#wordcraft) | 偏差 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 错误 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 错误 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 部分 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 错误 | 部分 | 部分 | 部分 |
| [JitWord](#jitword) | 错误 | 部分 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C03/p05.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：直接格式覆盖、取消加粗、样式加粗＋直接加粗与加粗切换属性（字符样式＋段落样式加粗后不加粗）均与 Word 一致；字体替换：楷体由 LXGW WenKai 代替

**编辑操作**（界面判定 部分）：开始 → 清除格式能去掉红色小三号的直接格式，但同时把段落样式重置为“正文”，需再在样式框里重新选“标题 1”才恢复为样式格式

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*QuireKit Classic 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C03/p05.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定（200% 复核）；“标题 1＋直接格式”与“保留样式格式”中文未加粗，楷体段落加粗正常；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：开始 → 清除格式会把段落连同标题 1 样式一起清回正文，需再在样式管理里套用标题 1 才恢复为纯样式格式；直接套用标题 1 不会清除直接格式，Ctrl+Space 无效；最终导出只剩 pStyle 无直接格式

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*WPS 网页版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C03/p06.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C03/edit/C03-05-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 偏差 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：直接格式覆盖、居中与绿色正确；“保留样式格式”与“段落样式加粗＋直接加粗”中文未显示加粗；字体替换：楷体回退为黑体类

**编辑操作**（界面判定 受损）：Ctrl+Space 无反应；开始 → 清除格式把直接格式连同“标题 1”段落样式一起清掉（导出 pStyle 消失），从样式库重新套用标题 1 得到的是内置外观的直接格式

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*MROffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 偏差 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：“切换属性示例”按切换属性显示为不加粗，与 Word 一致；但“标题 1＋直接格式”与“保留样式格式”中文未显示加粗；字体替换

**编辑操作**（界面判定 可编辑）：Format → Clear Direct Formatting：红色小三号直接格式清除，段落保持“标题 1”样式并恢复为样式格式

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除（共 3 段）

*LibreOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p05.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-05-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 偏差 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：段落样式加粗＋字符样式加粗应按切换属性变为不加粗，产品仍显示加粗；其余覆盖正确；字体替换：楷体显示为黑体类；1.5 倍行距段落行距约为 Word 两倍（文档网格，不降级）

**编辑操作**（界面判定 部分）：开始 → 清除所有格式会把段落样式一并重置为正文；Ctrl+空格无效；改为对该段重新应用“标题 1”样式才去掉红色与小三号、恢复样式格式

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*WordCraft 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p06.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：直接格式覆盖、取消加粗、样式加粗＋直接加粗与加粗切换属性均与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：选中段落后在样式窗格重新应用“标题 1”，红色与小三号直接格式被清除、恢复样式格式；“清除所有格式”会同时重置为正文（与 Word 的清除格式按钮一致）

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*GenOffice 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 错误 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：“切换属性示例”显示为加粗，Word 按切换属性取消加粗；标题 1 行距比 Word 大

*Euro-Office 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C03/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 错误 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“切换属性示例”显示为加粗，Word 按切换属性取消加粗；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：选中带直接格式的标题 1 段落按 Ctrl+空格：红色与小三号去掉，恢复标题 1 样式格式

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*ONLYOFFICE 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p05.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/edit/C03-05-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 部分）：“格式 → Clear formatting”去掉了红色小三号直接格式（rgb(255, 0, 0) → rgb(0, 0, 0)），但同时把段落样式重置为 Normal，标题 1 格式也丢失；需再从样式列表重新套用 Heading 1 才恢复为样式格式（Ctrl+Space 无效）

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*docx-editor 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p05.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：“切换属性示例”显示为加粗，Word 按切换属性取消加粗；“保留样式格式”中文未显示加粗

**编辑操作**（界面判定 部分）：没有“清除格式”命令，color/size 也不能置空（color=auto 只是另写一个覆盖值）；只能改源码：raw-set 删除该段各 run 的 w:rPr 后恢复为标题 1 样式

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*OfficeCLI 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C03/p05.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-05-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：“切换属性示例”显示为加粗，Word 按切换属性取消加粗；“保留样式格式”与“标题 1 + 直接格式”中文未显示加粗；往返后 Word 中该处也变为加粗

**编辑操作**（界面判定 部分）：开始选项卡“清除格式”能去掉直接格式，但同时把 Heading 1 样式一并清除并改成 Normal 直接格式，无法只清直接格式保留样式

**导出核对**（保留）：“标题1+直接格式”的直接格式已清除

*Univer 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C03/p05.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p05.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：“切换属性示例”显示为加粗，Word 按切换属性取消加粗；其余覆盖正确；往返后 Word 中该处也变为加粗

**编辑操作**（界面判定 部分）：“开始 → 清除”可清除直接格式，但连样式带来的格式一起清掉：标题 1 失去加粗与样式字体、继承层级 1 段落失去楷体深蓝色并保留居中，未恢复为样式格式

**导出核对**（部分）：“标题1+直接格式”只清除了部分直接格式

*JitWord 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C03/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export-edited/p02.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-05-after.webp)

[← C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md) · [C04-01 多级列表 →](https://quirekit.github.io/docx-bench/probes/C04-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
