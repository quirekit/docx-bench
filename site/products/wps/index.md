# WPS 桌面版 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/wps/ · zh-CN: https://quirekit.github.io/docx-bench/products/wps/index.md · en: https://quirekit.github.io/docx-bench/en/products/wps/index.md

标杆 · 总分第 1 名

- **测试版本**: 12.1.29182（2026-12-05 至 2026-12-06 测试）
- **测试入口**: macOS 桌面版
- **DOCX 读写**: 原生
- **项目地址**: [https://www.wps.cn/](https://www.wps.cn/)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) | **95.4** | 91.4 | 100.0 | 98.5 | 91.0 | 92.9 | 83.3 | 12.1.29182 |

常用探针只有 13 项偏差，没有错误或缺失。偏差集中在公式数学字体回退、饼图标签外移、删除修订不在行内显示。

结果只代表测试时的版本。WPS 桌面版 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（20 项未得满分，97 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#wps) | 常用 | 偏差 | pct25 图案底纹画成蓝色网点，Word 显示为浅蓝色实底；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#wps) | 常用 | 偏差 | 对齐均生效；分散对齐末行把英文拆成字母撑开（界面行距正常，PDF 行距放大只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#wps) | 常用 | 偏差 | 对齐正确；短横线前导符画在基线、中点前导符画成句点；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#wps) | 常用 | 偏差 | 标题编号生效，但“第 1 章”中“第”与数字之间多出空隙；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#wps) | 常用 | 偏差 | A2/A3 边框冲突显示为蓝色细线（Word 为红色双线），绿色 3 磅边框显示偏细；底纹显示正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#wps) | 常用 | 偏差 | 饼图乙、丙、丁标签移到扇区外并带引导线；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#wps) | 常用 | 偏差 | 跨页续排生效，续页脚注区仍是短分隔线，缺“（转下页）”通知；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md#wps) | 常用 | 偏差 | 界面（所有标记）判定：插入行内显示，删除不在行内、只在右侧批注框列出；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#wps) | 常用 | 偏差 | 界面结构正确，数学字体回退，数字与上标显示为斜体、间距略散（PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md#wps) | 常用 | 偏差 | 界面结构正确，数学字体回退，数字与上标显示为斜体、间距略散（PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#wps) | 常用 | 偏差 | 界面结构正确，数学字体回退，数字与上标显示为斜体、间距略散（PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#wps) | 常用 | 偏差 | 界面结构正确，数学字体回退，数字与上标显示为斜体、间距略散（PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#wps) | 常用 | 偏差 | 界面结构正确，数学字体回退，数字与上标显示为斜体、间距略散（PDF 乱码只出现在导出）；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#wps) | 一般 | 偏差 | 渐变与波形正确，拱形字明显缩小、弧度较小；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#wps) | 一般 | 偏差 | 纵轴最大值为 10（Word 为 12），点和拟合线正确；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#wps) | 一般 | 偏差 | 续排生效，续接分隔线未按版心宽，续排页正文为空；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#wps) | 一般 | 偏差 | 界面判定：移动显示为普通插入，原位置删除只在批注框列出，无移动标记；往返后移动修订作者色次序不同 |
| [C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md#wps) | 一般 | 偏差 | 界面判定：插入行正确标出，删除行不在表内显示，只在批注框列出；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#wps) | 一般 | 偏差 | 竖排生效、界面列距正常（列距偏大只出现在 PDF），冒号等部分标点未换竖排字形；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |
| [C16-03 复杂文字](https://quirekit.github.io/docx-bench/probes/C16-03/index.md#wps) | 冷门 | 偏差 | 界面中天城文与泰文字形组合正确（逐字分散只出现在 PDF），泰文长句在“ภาษา”一词中间折行；往返：WPS 保存后 Word 打开逐页一致，局部编辑只改目标段落 |

### 显示扣分项截图

*C01-07 突出显示与字符底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C01/p08.webp)

*C02-01 对齐方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C02/p01.webp)

*C02-05 制表位 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C02/p05.webp)

*C04-03 标题编号与标题样式关联 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C04/p03.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C07/p13.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C09/p03.webp)

*C11-02 跨页续排的长脚注 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C11/p03.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C11/p04.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C11/p05.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C11/p06.webp)

*C12-01 插入与删除修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C12/p01.webp)

*C13-01 行内公式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C13/p01.webp)

*C13-02 显示公式与公式编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C13/p02.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C13/p03.webp)

*C13-04 矩阵与分段函数 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C13/p04.webp)

*C13-05 积分、求和与极限 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C13/p05.webp)

*C08-10 艺术字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS 桌面版 p12](https://quirekit.github.io/docx-bench/img/wps/C08/p12.webp)

*C09-04 散点图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C09/p04.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C11/p08.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C11/p09.webp)

*C12-03 移动修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C12/p03.webp)

*C12-04 表格行插入删除修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C12/p04.webp)

*C14-06 竖排文字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C14/p06.webp)

*C16-03 复杂文字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C16/p03.webp)

## 编辑扣分项（0 项未得满分，0 项满分）

没有扣分项。

## 往返扣分项（3 项未得满分，114 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#wps) | 常用 | 部分 | 界面中 Symbol 圆点、Wingdings 箭头/方块/对勾与图片项目符号均正确（缺失只出现在 PDF）；往返后图片项目符号在 Word 中明显放大 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#wps) | 常用 | 部分 | 界面判定：批注、回复与已解决（灰显）都在批注栏显示；往返后批注丢失作者缩写（[甲1] 变为 [1]） |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#wps) | 常用 | 部分 | 界面判定：修订与批注按作者区分颜色，批注回复成串显示；往返后部分批注丢失作者缩写 |

### 往返扣分项截图

*C04-06 项目符号 · 往返 部分 · 往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export/p06.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export-edited/p06.webp)

*C12-05 批注、回复与已解决 · 往返 部分 · 往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p05.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p05.webp)

*C12-06 多作者 · 往返 部分 · 往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p06.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p06.webp)

## 与其他产品逐项对比

[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/wps-vs-classic/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/wps-vs-kdocs/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/wps-vs-libreoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/wps-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/wps-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/wps-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/wps-vs-euro-office/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/wps-vs-onlyoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/wps-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/wps-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/wps-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/wps-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
