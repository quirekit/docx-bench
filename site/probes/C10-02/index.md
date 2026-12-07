# C10-02 题注

> HTML: https://quirekit.github.io/docx-bench/probes/C10-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C10-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md

C10 域与引用 · 常用

- **显示看什么**: 图 1-1、表 2-3 按章节编号
- **编辑操作**: 插入一个新题注，后续题注编号更新
- **测试文件**: [documents/probes/docx/C10-域与引用.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C10-02.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 可编辑 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 仅保留 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 错误 | 部分 | 丢失 | — |
| [MROffice](#mroffice) | 正确 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 正确 | 部分 | 保留 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 保留 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | 可编辑 | 保留 | 保留 |
| [docx-editor](#docx-editor) | 正确 | 仅保留 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 正确 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 正确 | 仅保留 | 保留 | 保留 |
| [JitWord](#jitword) | 正确 | 仅保留 | 部分 | 部分 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C10/p02.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：图 1-1、表 2-1~2-3 编号正确，段间距略大

**编辑操作**（界面判定 可编辑）：在表格中经“插入 → 引用 → 题注”插入新的“表”题注，后续表题注编号依次加一。

**导出核对**（保留）：“表”题注 3→4 个，序号 [1, 2, 3, 4]

*QuireKit Classic 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C10/p02.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-02-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：图 1-1、表 2-1~2-3 按章节编号正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 仅保留）：插入选项卡（含溢出项）、右键与效率选项卡都没有题注入口，内置浏览器剪贴板不可用也无法复制题注，导出 SEQ 域保留

**导出核对**（未体现）：题注数 4→4，没有新题注

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 错误 · 编辑: 部分 · 往返·原样: 丢失 · 往返·编辑后: —

**显示与往返**：题注章节号显示为“Error: Reference source not found”；往返后 Word 中显示“错误!文档中没有指定样式的文字”

**编辑操作**（界面判定 部分）：插入 → 题注（类别“表”，按 1 级章节编号）插入“表 2-2: 新增表格”，后续题注顺延为 2-3、2-4；但原题注的 STYLEREF 章节号显示 Error: Reference source not found，设章节编号后原题注又多出一段“2-”，新题注左对齐、用冒号分隔，与原题注格式不一致

**导出核对**（部分）：“表”题注 3→4 个，序号 [1, 2, 3, 4]；题注显示错误文字 图 Error: Reference s

*LibreOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p02.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p02.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：图 1-1、表 2-1～2-3 按章节编号正确

**编辑操作**（界面判定 部分）：引用 → 插入题注可在表格上方插入“表”题注，后面的题注随之顺延（原表 2-3 变为表 2-4）；但对话框里“包含章节号”不可勾选（提示先启用标题编号），新题注只能是“表 3 新增表”，导出为 SEQ 表 \* Arabic，不带章节号

**导出核对**（保留）：“表”题注 3→4 个，序号 [1, 2, 3, 4]

*MROffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C10/p02.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**编辑操作**（界面判定 部分）：引用 → 插入题注只有 图/表格/公式 内置标签，插入得到英文 Table 1，接不上文档的“表”编号（新建标签需输入中文，本轮未能验证）；复制已有题注再全选 F9 更新域后，后续题注正确顺延为表 2-3、2-4

**导出核对**（保留）：“表”题注 3→4 个，序号 [1, 2, 3, 4]

*WordCraft 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p02.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：图 1-1、表 2-1~2-3 按章节编号正确；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：光标放在“2.1 示例表格”标题末尾 → 插入 → 题注…：标签选“表”、输入说明后插入，新题注为“表 2-1 新增题注”，后面三个题注自动改为 2-2、2-3、2-4，引用表题注的 REF 结果同步变为“表 2-4”；导出为 STYLEREF+SEQ 域，结果值正确

**导出核对**（部分）：“表”题注 3→4 个，序号 [21, 2, 3, 4]；序号不连续或重复，后续编号未顺延

*GenOffice 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C10/p02.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

本探针未测。

*Euro-Office 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C10/p02.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体

**编辑操作**（界面判定 可编辑）：右键表格 → 插入标题：添加标签“表”、位置选在之前、勾选包括章节编号，插入“表 2-2 新增清单”，其后两个表题注自动顺延为 2-3、2-4

**导出核对**（保留）：“表”题注 3→4 个，序号 [1, 2, 3, 4]

*ONLYOFFICE 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p02.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 仅保留）：插入菜单与右键菜单都没有“题注”入口，无法插入新题注，也没有更新域让后续编号刷新；旁边可以输入（菜单中没有：Insert → Caption）

**导出核对**（未体现）：题注数 4→4，没有新题注

*docx-editor 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p02.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**编辑操作**（界面判定 部分）：add paragraph style=a3 后用 add --type field styleref/seq 拼出新题注“图 X-Y”；refresh（无 Word 走 HTML 后备）不计算 SEQ/STYLEREF，新题注显示“«1»-1”，原“图 1-1”未顺延为 1-2

**导出核对**（部分）：“图”题注 1→2 个，序号 [1, 1]；序号不连续或重复，后续编号未顺延

*OfficeCLI 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C10/p02.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 正确 · 编辑: 仅保留 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：图 1-1、表 2-1~2-3 编号正确，标题与表格间距略紧

**编辑操作**（界面判定 仅保留）：题注能显示并保留，但 Insert 选项卡与右键均无插入题注入口，编号是静态文字

**导出核对**（未体现）：题注数 4→4，没有新题注

*Univer 显示 (p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C10/p02.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 正确 · 编辑: 仅保留 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：图 1-1、表 2-1~2-3 编号正确；往返后 Word 中显示一致，但 STYLEREF/SEQ 题注域被固化为静态文字

**编辑操作**（界面判定 仅保留）：题注显示正确但为静态文字；“插入”只有目录、引用（引用块）等，没有插入题注入口，无法插入新题注并顺延编号

**导出核对**（未体现）：题注数 4→4，没有新题注

*JitWord 显示 (p01-p02)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C10/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)

*往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-02-after.webp)

[← C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md) · [C10-03 交叉引用 →](https://quirekit.github.io/docx-bench/probes/C10-03/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
