# C13-06 旧式公式对象

> HTML: https://quirekit.github.io/docx-bench/probes/C13-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md

C13 公式 · 常用

- **显示看什么**: Equation 3.0 / MathType OLE 显示预览图
- **编辑操作**: 修改旧式公式对象，或至少能选中、移动
- **测试文件**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C13-06.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 待复核 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 待复核 | 部分 | 待复核 | 待复核 |
| [WPS 网页版](#kdocs) | 待复核 | 可编辑 | 保留 | 保留 |
| [MROffice](#mroffice) | 待复核 | 可编辑 | 待复核 | 待复核 |
| [LibreOffice](#libreoffice) | 待复核 | 部分 | 待复核 | — |
| [WordCraft](#wordcraft) | 待复核 | 可编辑 | 待复核 | — |
| [GenOffice](#genoffice) | 待复核 | 可编辑 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 待复核 | — | 待复核 | — |
| [ONLYOFFICE](#onlyoffice) | 待复核 | 可编辑 | 待复核 | 待复核 |
| [docx-editor](#docx-editor) | 待复核 | 仅保留 | 待复核 | 待复核 |
| [OfficeCLI](#officecli) | 待复核 | 部分 | 待复核 | 待复核 |
| [Univer](#univer) | 待复核 | 不可用 | 待复核 | 待复核 |
| [JitWord](#jitword) | 缺失 | 不可用 | 损坏 | 损坏 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 待复核 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；当前预览图各方均显示；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C13/p06.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 待复核 · 编辑: 部分 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；当前预览图各方均显示

**编辑操作**（界面判定 部分）：旧式公式对象可单击选中，但双击无编辑入口、拖动不能移动，只能用剪切粘贴把它移到段首。

**导出核对**（保留）：对象在段落中的位置变化（前文 7→0 字）；预览图仍在，内容未改（样本预期不可编辑）

*QuireKit Classic 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C13/p06.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；当前预览图正常显示；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：旧式公式的预览图可选中并拖到行尾，导出位置变化；探针只含预览图，没有可双击编辑的 OLE 对象

**导出核对**（保留）：对象在段落中的位置变化（前文 7→26 字）；预览图仍在，内容未改（样本预期不可编辑）

*WPS 网页版 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C13/p06.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；另 mroffice 连当前预览图也未显示，对象位置为空白

**编辑操作**（界面判定 可编辑）：旧式公式对象（只带预览图）可单击选中并拖到段末，导出 w:pict 移到段末且只有一份；该对象本身没有编辑入口，符合样本预期

**导出核对**（保留）：对象在段落中的位置变化（前文 7→26 字）；预览图仍在，内容未改（样本预期不可编辑）

*MROffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C13/p06.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 待复核 · 编辑: 部分 · 往返·原样: 待复核 · 往返·编辑后: —

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；当前预览图各方均显示

**编辑操作**（界面判定 部分）：旧式公式对象可选中，剪切粘贴可移到行尾（拖动只改垂直偏移）；对象只带预览图，不能修改公式内容

**导出核对**（保留）：对象在段落中的位置变化（前文 7→26 字）；预览图仍在，内容未改（样本预期不可编辑）

*LibreOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p06.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 待复核 · 往返·编辑后: —

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；当前预览图显示正常，往返后预览图仍在

**编辑操作**（界面判定 可编辑）：旧式公式对象（只带预览图）单击可选中并出现 图片格式 选项卡，拖到段末“的图片。”之后；导出时 VML w:pict 转成 DrawingML 图片，位置在段末

**导出核对**（保留）：对象在段落中的位置变化（前文 7→26 字）；预览图仍在，内容未改（样本预期不可编辑）

*WordCraft 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p06.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；当前预览图正常显示；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 可编辑）：旧式公式预览图（无 OLE 数据）单击可选中并出现图片格式工具，拖到段末后导出图片随之移动且只有一份；双击无编辑入口（样本本身不含可编辑的 OLE）

**导出核对**（保留）：对象在段落中的位置变化（前文 7→26 字）；预览图仍在，内容未改（样本预期不可编辑）

*GenOffice 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C13/p06.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 待复核 · 编辑: — · 往返·原样: 待复核 · 往返·编辑后: —

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；当前预览图正常显示；往返：预览图保留，但探针无真实 OLE 对象

*Euro-Office 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C13/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 待复核 · 编辑: 可编辑 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实 OLE 对象；当前预览图各方均显示；往返：探针尚未在 Word 中手工制作

**编辑操作**（界面判定 可编辑）：旧式公式对象以预览图显示，单击可选中（出现控点），按住拖到段落末尾完成移动；双击不能进入公式编辑，内容不可改

**导出核对**（保留）：对象在段落中的位置变化（前文 7→26 字）；预览图仍在，内容未改（样本预期不可编辑）

*ONLYOFFICE 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p06.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 待复核 · 编辑: 仅保留 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实OLE 对象；按同类判定记为待复核

**编辑操作**（界面判定 仅保留）：旧式公式对象显示为预览图，单击不能作为对象选中（“更多”菜单没有图片项）；拖动不能移动（194,217 → 194,217）；没有编辑对象入口（预览图本身不可编辑属预期）

**导出核对**（无法判定）：对象仍在原位且未改；XML 看不出是否被选中或点过，只能凭操作记录判断

*docx-editor 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p06.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 待复核 · 编辑: 部分 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实OLE 对象；按同类判定记为待复核

**编辑操作**（界面判定 部分）：旧式公式对象只作为普通 run 暴露（query ole 无结果），move 能把它移到“x²+y²=r²”之后；没有编辑对象内容的入口

**导出核对**（保留）：对象在段落中的位置变化（前文 7→22 字）；预览图仍在，内容未改（样本预期不可编辑）

*OfficeCLI 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C13/p06.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 不可用 · 往返·原样: 待复核 · 往返·编辑后: 待复核

**显示与往返**：探针尚未在 Word 中手工制作真实OLE 对象；按同类判定记为待复核

**编辑操作**（界面判定 不可用）：旧式公式对象被当作图片，只能选中拖动，双击只打开图片预览，导出成普通图片，OLE 对象丢失

**导出核对**（保留）：对象在段落中的位置变化（前文 7→11 字）；预览图仍在，内容未改（样本预期不可编辑）

*Univer 显示 (p06)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C13/p06.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 损坏 · 往返·编辑后: 损坏

**显示与往返**：旧式公式对象的预览图 x²+y²=r² 没有显示，只剩前后文字（探针尚非真实 OLE 对象）；导出因“&”未转义无法打开

**编辑操作**（界面判定 不可用）：旧式公式对象的预览图不显示，只剩前后文字，无法选中或移动

**导出核对**（未体现）：导出里找不到旧式公式对象（预览图丢失）

*JitWord 显示 (p01)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-06-after.webp)

[← C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md) · [C14-01 拼音指南 →](https://quirekit.github.io/docx-bench/probes/C14-01/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
