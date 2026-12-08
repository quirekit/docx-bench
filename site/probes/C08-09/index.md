# C08-09 SmartArt

> HTML: https://quirekit.github.io/docx-bench/probes/C08-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C08-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md

C08 图片与绘图 · 一般

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改 SmartArt 中一个节点的文字，增加一个节点
- **测试文件**: [documents/probes/docx/C08-图片与绘图.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C08-09.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 缺失 | 仅保留 | 待复核 | 待复核 |
| [WPS 网页版](#kdocs) | 正确 | — | 保留 | 保留 |
| [MROffice](#mroffice) | 缺失 | — | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 缺失 | — | 待复核 | — |
| [WordCraft](#wordcraft) | 缺失 | — | 保留 | — |
| [GenOffice](#genoffice) | 缺失 | — | 保留 | 保留 |
| [Euro-Office](#euro-office) | 正确 | — | 待复核 | — |
| [ONLYOFFICE](#onlyoffice) | 正确 | — | 待复核 | 待复核 |
| [docx-editor](#docx-editor) | 缺失 | 不可用 | 待复核 | 待复核 |
| [OfficeCLI](#officecli) | 缺失 | — | 待复核 | 待复核 |
| [Univer](#univer) | 缺失 | — | 待复核 | 待复核 |
| [JitWord](#jitword) | 缺失 | — | 待复核 | 待复核 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：三个等宽色块“需求、设计、实现”白字居中，与 Word 界面一致

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C08/p09.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 缺失 · 编辑: 仅保留 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度）

**编辑操作**（界面判定 仅保留）：SmartArt 只能整体选中，无操作工具条，双击也不能进入文字编辑或增加节点。

*QuireKit Classic 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C08/p09.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：三个等宽色块“需求、设计、实现”白字居中，与 Word 界面一致

*WPS 网页版 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WPS 网页版 p10](https://quirekit.github.io/docx-bench/img/kdocs/C08/p10.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度）

*MROffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C08/p09.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 缺失 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: —

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度）

*LibreOffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p09.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度）

*WordCraft 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p09.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 缺失 · 编辑: — · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度）

*GenOffice 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C08/p09.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 正确 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: —

**显示与往返**：三个等宽色块“需求、设计、实现”白字居中，与 Word 界面一致（块色略偏青）

*Euro-Office 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C08/p09.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 正确 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：三个等宽色块“需求、设计、实现”白字居中，与 Word 界面一致（块色略偏青）

*ONLYOFFICE 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p09.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 缺失 · 编辑: 不可用 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度）

**编辑操作**（界面判定 不可用）：SmartArt 区域只有空白占位框，节点与文字都不显示，无法修改节点文字或增加节点（探针中的 SmartArt 尚未在 Word 中制作，Word 参考页同样为空，见显示维度“待复核”）

*docx-editor 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p09.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 缺失 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示，也未保留占位高度

*OfficeCLI 显示 (p09)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C08/p09.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 缺失 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度）

*Univer 显示 (p10)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C08/p10.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示，也未保留占位高度

*JitWord 显示 (p05)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

[← C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md) · [C08-10 艺术字 →](https://quirekit.github.io/docx-bench/probes/C08-10/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
