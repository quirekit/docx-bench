# C05-09 文字水印与图片水印

> HTML: https://quirekit.github.io/docx-bench/probes/C05-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md

C05 页面与分节 · 常用

- **显示看什么**: 与 Word 打开后的样子一致
- **编辑操作**: 修改水印文字，删除图片水印
- **测试文件**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*总图：左上为 Word，其余按总分排列，标题旁是显示判定。各产品的大图与原因见下方。*

- ![](https://quirekit.github.io/docx-bench/img/overview/zh/C05-09.webp)

## 各产品判定

| 产品 | 显示 | 编辑 | 往返·原样 | 往返·编辑后 |
| --- | --- | --- | --- | --- |
| [WPS 桌面版](#wps) | 正确 | 可编辑（约定） | 保留 | 保留 |
| [QuireKit Classic](#classic) | 正确 | 部分 | 保留 | 保留 |
| [WPS 网页版](#kdocs) | 正确 | 可编辑 | 保留 | 保留 |
| [LibreOffice](#libreoffice) | 正确 | 部分 | 保留 | — |
| [MROffice](#mroffice) | 错误 | 部分 | 保留 | 保留 |
| [WordCraft](#wordcraft) | 错误 | 部分 | 部分 | — |
| [GenOffice](#genoffice) | 正确 | 部分 | 保留 | 保留 |
| [Euro-Office](#euro-office) | 偏差 | — | 部分 | — |
| [ONLYOFFICE](#onlyoffice) | 偏差 | 部分 | 部分 | 部分 |
| [docx-editor](#docx-editor) | 正确 | 受损 | 保留 | 保留 |
| [OfficeCLI](#officecli) | 错误 | 部分 | 保留 | 保留 |
| [Univer](#univer) | 待复核 | 不可用 | 部分 | 部分 |
| [JitWord](#jitword) | 缺失 | 不可用 | 保留 | 保留 |

编辑一栏已按导出核对调整：界面里改成了、但导出的 DOCX 没带上改动，记为“部分”。“往返·原样”是打开后直接保存，“往返·编辑后”是改过后保存，再用 Word 打开核对。

### [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) 12.1.29182

显示: 正确 · 编辑: 可编辑（约定） · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：文字水印与冲蚀图片水印一致；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落

WPS 桌面版的编辑按约定记满分，作为成熟办公软件的对照线，不逐项操作。

*WPS 桌面版 显示 (p16-p17)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WPS 桌面版 p16](https://quirekit.github.io/docx-bench/img/wps/C05/p16.webp)
- ![WPS 桌面版 p17](https://quirekit.github.io/docx-bench/img/wps/C05/p17.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) main 0402ffd43f

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：文字水印与冲蚀图片水印均与 Word 一致

**编辑操作**（界面判定 部分）：页面 → 水印能把文字改为“严禁复制”，但改文字时“应用于当前节”不可用，只能应用到整篇，图片水印页也被换成文字水印；删除水印可按当前节，两项无法各自只作用于本节

**导出核对**（部分）：文字水印 ['内部资料']→['严禁复制']；图片页无图片水印，且被叠加了文字水印

*QuireKit Classic 显示 (p15-p16)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![QuireKit Classic p15](https://quirekit.github.io/docx-bench/img/classic/C05/p15.webp)
- ![QuireKit Classic p16](https://quirekit.github.io/docx-bench/img/classic/C05/p16.webp)

*QuireKit Classic 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-after.webp)

### [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) 2026-12

显示: 正确 · 编辑: 可编辑 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：界面截图判定；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针

**编辑操作**（界面判定 可编辑）：页面→水印→自定义文字水印应用到本节，双击页眉选中图片水印删除，导出两处修改均生效

**导出核对**（保留）：文字水印 ['内部资料']→['内部资料修订版']；图片页无图片水印

*WPS 网页版 显示 (p16-p17)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WPS 网页版 p16](https://quirekit.github.io/docx-bench/img/kdocs/C05/p16.webp)
- ![WPS 网页版 p17](https://quirekit.github.io/docx-bench/img/kdocs/C05/p17.webp)

*WPS 网页版 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-09-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) 26.8.3

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: —

**显示与往返**：文字水印与冲蚀图片水印一致

**编辑操作**（界面判定 部分）：Format → Watermark 不识别 Word 水印（文字为空，只能另加新水印）；要经导航窗格 Drawing objects 选中页眉里的水印形状，双击改字为“严禁外传”，图片水印同样选中后删除

**导出核对**（保留）：文字水印 ['内部资料']→['严禁外传']；图片页无图片水印

*LibreOffice 显示 (p14-p15)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p14.webp)
- ![LibreOffice p15](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p15.webp)

*LibreOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) 0.1.10

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：文字水印与图片水印在本节显示（文字水印偏小），但文字水印扩散到其他各节每一页，包括 C05-10 用空页眉截断的一页

**编辑操作**（界面判定 部分）：设计 → 水印对话框可把文字水印改为“机密文件”，但它是文档级设置，导出时所有页眉都写入了该文字水印，图片水印页也被叠加文字；图片水印在页眉模式下单击、双击、右键都选不中，无法编辑

**导出核对**（部分）：文字水印 ['内部资料']→['机密文件']；图片页仍有图片水印，且被叠加了文字水印

*MROffice 显示 (p14-p15)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)
- ![MROffice p15](https://quirekit.github.io/docx-bench/img/mroffice/C05/p15.webp)

*MROffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) 0.20.1

显示: 错误 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：文字水印与冲蚀图片水印本身正确，但文字水印扩散到全文每一页（含图片水印页和页眉为空的 C05-10 节）；往返后文字水印在 Word 中只剩两条极淡斜线并出现在全文每页，图片水印保留

**编辑操作**（界面判定 可编辑）：设计 → 水印 → 自定义水印改文字为“仅供评测”；双击页眉选中图片水印按删除键删掉

**导出核对**（部分）：文字水印 ['内部资料']→['仅供评测']；图片页无图片水印，且被叠加了文字水印

*WordCraft 显示 (p15-p16)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WordCraft p15](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p15.webp)
- ![WordCraft p16](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p16.webp)

*往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p15.webp)

*WordCraft 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) 0.14.96

显示: 正确 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：倾斜半透明文字水印与冲蚀图片水印与 Word 一致；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常

**编辑操作**（界面判定 部分）：设计 → 水印：“删除水印”与“自定义水印…”都作用于整篇文档而不是本节；先删除再插入文字水印“已改水印”后，图片水印已删、文字已改，但新文字水印同时加到了原图片水印页和其他节；对话框不读取现有水印，页眉编辑状态也选不中水印对象

**导出核对**（部分）：文字水印 ['内部资料']→['已改水印']；图片页无图片水印，且被叠加了文字水印

*GenOffice 显示 (p15-p16)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![GenOffice p15](https://quirekit.github.io/docx-bench/img/genoffice/C05/p15.webp)
- ![GenOffice p16](https://quirekit.github.io/docx-bench/img/genoffice/C05/p16.webp)

*GenOffice 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) 9.3.8

显示: 偏差 · 编辑: — · 往返·原样: 部分 · 往返·编辑后: —

**显示与往返**：文字水印正确；图片水印未做冲蚀，按原图深色显示并多出黑色边框；往返：文字水印保留，图片水印的冲蚀效果丢失，按原图深色显示

*Euro-Office 显示 (p14-p15)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C05/p14.webp)
- ![Euro-Office p15](https://quirekit.github.io/docx-bench/img/euro-office/C05/p15.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p15.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) Docs 社区版 / Desktop 10.0.0

显示: 偏差 · 编辑: 部分 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：文字水印正确；图片水印未做冲蚀，按原图深色显示；往返：文字水印保留，图片水印的冲蚀效果丢失

**编辑操作**（界面判定 部分）：双击页眉进入编辑，选中页面中央的“内部资料”艺术字水印改为“绝密资料”，只影响本节；再进入图片水印页的页眉选中图片水印按 Delete 删除。布局 → 水印 → 自定义水印能识别文字水印，但改字会套用到全文所有节，且不识别图片水印，只能进页眉直接改

**导出核对**（保留）：文字水印 ['内部资料']→['绝密资料']；图片页无图片水印

*ONLYOFFICE 显示 (p14-p15)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p14.webp)
- ![ONLYOFFICE p15](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p15.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p15.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p15.webp)

*ONLYOFFICE 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-09-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) 2.43.0

显示: 正确 · 编辑: 受损 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：文字水印与冲蚀图片水印一致

**编辑操作**（界面判定 受损）：“插入 → Watermark”能把文字水印“内部资料”改为“内部资料（已改）”，但对话框作用于整篇：修改后第 1、2、3、4、5、7、8、9、10、11、12、13、14、15、16、17 页都出现新文字水印（原文只有第 15 页文字水印、第 16 页图片水印），图片水印被换成文字水印（在图片水印页打开对话框显示为文字水印，选项序号 2）；在图片水印页选“No watermark”后全部水印一起消失（仍显示新水印的页：无）

**导出核对**（部分）：文字水印 ['内部资料']→[]；图片页无图片水印（文字水印没有改成新文字）

*docx-editor 显示 (p15-p16)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![docx-editor p15](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p15.webp)
- ![docx-editor p16](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p16.webp)

*docx-editor 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) 1.0.163

显示: 错误 · 编辑: 部分 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：文字水印“内部资料”出现在本节之前的所有页面上，图片水印页（p25）既无图片水印也无文字水印

**编辑操作**（界面判定 部分）：set /watermark text=保密资料 改好文字水印；remove /watermark 会把文字水印与图片水印一起删除，图片水印没有单独路径，只能改源码：raw-set /header[1] 删除含 w:pict 的 run

**导出核对**（保留）：文字水印 ['内部资料']→['保密资料']；图片页无图片水印

*OfficeCLI 显示 (p01-p25)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C05/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C05/p02.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C05/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)

*OfficeCLI 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-09-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) 1.6.3

显示: 待复核 · 编辑: 不可用 · 往返·原样: 部分 · 往返·编辑后: 部分

**显示与往返**：产品页截图被截断，无法核对水印；导出后文字水印变成标题旁不旋转的大字，图片水印移到页面左上角压住正文

**编辑操作**（界面判定 不可用）：双击页眉后文字水印只能当图片选中，浮动工具栏无改文字入口；图片水印选中按 Delete 后仍在，导出也还在；导出丢失了文字水印

**导出核对**（未体现）：文字水印 ['内部资料']→[]；图片页仍有图片水印

*Univer 显示 (p37-p38)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)
- ![Univer p38](https://quirekit.github.io/docx-bench/img/univer/C05/p38.webp)

*往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p15.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p15.webp)

*Univer 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) 4.4

显示: 缺失 · 编辑: 不可用 · 往返·原样: 保留 · 往返·编辑后: 保留

**显示与往返**：倾斜文字水印“内部资料”与冲蚀图片水印都不显示；往返两种水印保留

**编辑操作**（界面判定 不可用）：导入的文字水印与图片水印都不显示；“页面设置 → 水印设置”的启用水印为关闭，不认导入水印，无法修改水印文字或删除图片水印

**导出核对**（未体现）：文字水印 ['内部资料']→['内部资料']；图片页仍有图片水印

*JitWord 显示 (p03-p04)*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C05/p04.webp)

*JitWord 编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-09-after.webp)

[← C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md) · [C05-10 页面背景色 →](https://quirekit.github.io/docx-bench/probes/C05-10/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
