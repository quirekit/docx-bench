# WPS 网页版 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/kdocs/ · zh-CN: https://quirekit.github.io/docx-bench/products/kdocs/index.md · en: https://quirekit.github.io/docx-bench/en/products/kdocs/index.md

标杆 · 总分第 3 名

- **测试版本**: 2026-12（2026-12-05 至 2026-12-06 测试）
- **测试入口**: 金山文档网页版
- **DOCX 读写**: 原生
- **项目地址**: [https://www.kdocs.cn/](https://www.kdocs.cn/)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 网页版](https://quirekit.github.io/docx-bench/products/kdocs/index.md) | **82.2** | 85.0 | 67.1 | 97.7 | 87.5 | 78.6 | 83.3 | 2026-12 |

显示接近桌面版，但“连续”分节符当作下一页，导出把兼容模式降到 Word 2010，回开后两端对齐末行与中西文间距有变化；编辑缺分散对齐、拼音等入口。

结果只代表测试时的版本。WPS 网页版 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（31 项未得满分，86 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#kdocs) | 常用 | 错误 | 单线、双线、粗线、点线、波浪线、虚线、点划线与红色正确；界面中“仅字下划线”整行没有下划线（金山导出的 PDF 中有）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#kdocs) | 常用 | 错误 | 界面截图判定；“连续”分节符被当作下一页，第 2 节另起一页；奇偶页分节位置正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#kdocs) | 常用 | 偏差 | pct25 图案底纹画成蓝色网点，Word 显示为浅蓝色实底；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#kdocs) | 常用 | 偏差 | 各种对齐生效；分散对齐末行把英文单词拆成字母撑开（Word 保持单词完整）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#kdocs) | 常用 | 偏差 | 缩进与层级正确；大纲段落 Word 中整行加粗，界面中只有数字加粗、中文未加粗；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#kdocs) | 常用 | 偏差 | 界面截图判定（200% 复核）；“标题 1＋直接格式”与“保留样式格式”中文未加粗，楷体段落加粗正常；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#kdocs) | 常用 | 偏差 | 界面截图判定；符号字体项目符号正确；图片项目符号（蓝色方块）显示为黑色圆点；往返：图片项目符号回开后明显放大 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#kdocs) | 常用 | 偏差 | 界面截图判定；两栏、不等宽三栏与分隔线正确，但单栏标题与分栏内容被拆到两页（连续分节符另起页）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#kdocs) | 常用 | 偏差 | 界面截图判定；边框冲突处显示蓝色单线，Word 为红色双线胜出；底纹正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#kdocs) | 常用 | 偏差 | 界面截图判定；浮动、链接与无边框文本框都正确，框内第一段“浮动文本框”未加粗；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#kdocs) | 常用 | 偏差 | 界面截图判定；饼图“产品丁”“产品乙”标签移到扇区外并加引导线（Word 在扇区内）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#kdocs) | 常用 | 偏差 | 长脚注跨页续排生效，但缺“（转下页）”续接通知；往返：“（转下页）”续页提示丢失，footnotes 中没有 continuationNotice |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md#kdocs) | 常用 | 偏差 | 界面判定（含批注栏宽屏截图）：插入下划线与修订竖线正确，但删除内容不在行内显示，只在右侧批注栏列出；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#kdocs) | 常用 | 偏差 | 两条批注与回复在批注栏显示，但已解决的线程与未解决的外观相同（Word 淡显）；往返：批注作者缩写丢失，[甲1] 变成 [1] |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#kdocs) | 常用 | 偏差 | 四位作者的修订与批注都显示，但修订颜色全部为红色，未按作者区分；往返：部分批注作者缩写丢失，[丙3] 变成 [3] |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#kdocs) | 常用 | 偏差 | 六种控件的内容正确，但控件标题标签在页面上常显并压住正文文字；“可含加粗”未加粗；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#kdocs) | 一般 | 错误 | 界面中阴影、空心、阴文、阳文都显示为普通文字（导出 PDF 中空心画成加粗，阴文阳文同样缺失）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#kdocs) | 一般 | 错误 | 界面截图判定；垂直居中页与底端对齐页的内容都停在顶部；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#kdocs) | 一般 | 错误 | 界面截图判定；相对栏居中的框错位到左栏，与段落定位框重叠；两栏连续节被另起一页；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#kdocs) | 一般 | 缺失 | 文字型与复选框窗体域正确，下拉型窗体域结果“乙方案”未显示；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md#kdocs) | 一般 | 偏差 | 界面截图判定；“强调字符样式（加粗红色）”中文未加粗，下划线与颜色正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#kdocs) | 一般 | 偏差 | 界面截图判定（200% 复核）；标题行、首列与汇总行的中文未加粗（数字加粗正常），镶边行列着色正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#kdocs) | 一般 | 偏差 | 界面截图判定；渐变、阴影与波形正确，拱形字明显缩小、弧度较小；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#kdocs) | 一般 | 偏差 | 界面截图判定；纵轴上限为 10（Word 为 12），点与拟合线正确；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#kdocs) | 一般 | 偏差 | 短分隔线与第 4 条脚注跨页续排正确，但缺“（转下页）”续接通知；往返：“（转下页）”续页提示丢失 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#kdocs) | 一般 | 偏差 | 移动按普通插入显示；原位置的删除不在行内，只在批注栏列出，且该批注框排到下一页；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md#kdocs) | 一般 | 偏差 | 插入行显示正确；删除行不在表内显示，只在批注栏列出；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#kdocs) | 一般 | 偏差 | 纵横混排的旋转生效，但“适应行宽”未把 2026 压缩到一个字宽，旋转文字偏下并撑高行距；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md#kdocs) | 一般 | 偏差 | 行尾空格下划线与手动换行不拉伸正确，但表格行高比 Word 略高；往返：文档受保护，没有编辑后导出 |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md#kdocs) | 一般 | 偏差 | 主题强调色、超链接色与 Georgia/Verdana、黑体/楷体主题字体正确，但强调色行的中文未加粗；往返：文档受保护，没有编辑后导出 |
| [C16-03 复杂文字](https://quirekit.github.io/docx-bench/probes/C16-03/index.md#kdocs) | 冷门 | 偏差 | 泰文声调叠放与断行正确；天城文辅音连字未组合（स्ते、न्दी、प्र 显示为带半音符号的分开字形）；导出把兼容模式降到 14（Word 2010），回开后两端对齐末行、中西文间距和折行、表格左边距有轻微变化，C08-03 文本框随分栏回流后错位；这些变化不计入单个探针 |

### 显示扣分项截图

*C01-03 下划线类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C01/p03.webp)

*C05-03 分节符类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C05/p05.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C05/p06.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C05/p07.webp)
- ![WPS 网页版 p08](https://quirekit.github.io/docx-bench/img/kdocs/C05/p08.webp)

*C01-07 突出显示与字符底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C01/p07.webp)

*C02-01 对齐方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C02/p01.webp)

*C02-10 大纲级别 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WPS 网页版 p14](https://quirekit.github.io/docx-bench/img/kdocs/C02/p14.webp)

*C03-05 直接格式覆盖样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C03/p06.webp)

*C04-06 项目符号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C04/p07.webp)

*C05-04 分栏 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS 网页版 p09](https://quirekit.github.io/docx-bench/img/kdocs/C05/p09.webp)
- ![WPS 网页版 p10](https://quirekit.github.io/docx-bench/img/kdocs/C05/p10.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS 网页版 p12](https://quirekit.github.io/docx-bench/img/kdocs/C07/p12.webp)

*C08-08 文本框与链接文本框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WPS 网页版 p09](https://quirekit.github.io/docx-bench/img/kdocs/C08/p09.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C09/p03.webp)

*C11-02 跨页续排的长脚注 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C11/p03.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C11/p04.webp)

*C12-01 插入与删除修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C12/p01.webp)

*C12-05 批注、回复与已解决 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C12/p05.webp)

*C12-06 多作者 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C12/p06.webp)

*C15-01 内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS 网页版 p01](https://quirekit.github.io/docx-bench/img/kdocs/C15/p01.webp)

*C01-12 文字效果 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WPS 网页版 p12](https://quirekit.github.io/docx-bench/img/kdocs/C01/p12.webp)

*C05-08 页面垂直对齐 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![WPS 网页版 p14](https://quirekit.github.io/docx-bench/img/kdocs/C05/p14.webp)
- ![WPS 网页版 p15](https://quirekit.github.io/docx-bench/img/kdocs/C05/p15.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C08/p03.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C08/p04.webp)

*C15-03 旧式窗体域 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C15/p03.webp)

*C03-03 字符样式与链接样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C03/p04.webp)

*C03-04 表格样式与条件格式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WPS 网页版 p05](https://quirekit.github.io/docx-bench/img/kdocs/C03/p05.webp)

*C08-10 艺术字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS 网页版 p11](https://quirekit.github.io/docx-bench/img/kdocs/C08/p11.webp)

*C09-04 散点图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C09/p04.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS 网页版 p06](https://quirekit.github.io/docx-bench/img/kdocs/C11/p06.webp)
- ![WPS 网页版 p07](https://quirekit.github.io/docx-bench/img/kdocs/C11/p07.webp)

*C12-03 移动修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C12/p03.webp)

*C12-04 表格行插入删除修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C12/p04.webp)

*C14-03 纵横混排 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C14/p03.webp)

*C17-02 兼容模式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![WPS 网页版 p02](https://quirekit.github.io/docx-bench/img/kdocs/C17/p02.webp)

*C17-04 主题 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![WPS 网页版 p04](https://quirekit.github.io/docx-bench/img/kdocs/C17/p04.webp)

*C16-03 复杂文字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS 网页版 p03](https://quirekit.github.io/docx-bench/img/kdocs/C16/p03.webp)

## 编辑扣分项（33 项未得满分，41 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#kdocs) | 常用 | 仅保留 | 开始/页面/插入选项卡、右侧段落面板和右键菜单都没有段落边框与底纹入口，无法修改，导出保留原设置；导出核对：边框线型未改，颜色未改，底纹色未改 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#kdocs) | 常用 | 仅保留 | 中文编号显示正确；开始 → 编号下拉只有预设编号，右键只有重新编号/继续编号/撤销自动编号，没有自定义编号格式与起始值入口；导出核对：一级编号 chineseCounting “%1、”，起始值 1 |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#kdocs) | 常用 | 仅保留 | 编号下拉只有预设样式，右键只有重新编号/继续编号，没有正规形式编号设置入口，导出保留原设置；导出核对：第二级仍为正规形式（isLgl） |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#kdocs) | 常用 | 仅保留 | 页边距、纸张与页面设置“更多设置”均无文档网格入口，无法修改，导出 docGrid 保留；导出核对：换算为每行 28 字、每页 22 行，与原文件相同 |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md#kdocs) | 常用 | 仅保留 | 页眉编辑态只显示“与上一节相同”静态标签，没有断开或恢复链接的入口，导出链接关系保留 |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#kdocs) | 常用 | 受损 | 页码对话框可把本节改成 1,2,3 并从 3 起，但“本节”应用后下一节的“从 1 重新开始”被清掉（正文变成 5、6），页脚还被转成文本框；需对下一节再设一次并删掉误插到页眉的页码 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#kdocs) | 常用 | 仅保留 | 图表被当作图片处理，工具栏只有“更多图片功能”，双击无反应，右键无编辑数据入口，导出图表保留；导出核对：数据变化的图表 无，标题变化的图表 无（只看缓存值，嵌入工作簿未核对） |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#kdocs) | 常用 | 仅保留 | 图表被当作图片处理，工具栏、双击和右键都没有修改图表标题或坐标轴的入口，导出图表保留；导出核对：改色的折线 无，改标记的折线 无 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#kdocs) | 常用 | 仅保留 | 图表被当作图片处理，工具栏、双击和右键都没有修改系列颜色或扇区的入口，导出图表保留；导出核对：值变化的系列 无，数据标签变化的系列 ['占比'] |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#kdocs) | 常用 | 仅保留 | 插入选项卡（含溢出项）、右键与效率选项卡都没有题注入口，内置浏览器剪贴板不可用也无法复制题注，导出 SEQ 域保留；导出核对：题注数 4→4，没有新题注 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#kdocs) | 常用 | 仅保留 | 插入选项卡与右键都没有交叉引用入口，右键也无更新域，导出 REF 域保留；导出核对：引用域 7→7 个；标题被改的书签 0 个，其文字型引用已更新 0 个、仍是旧结果 0 个 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#kdocs) | 常用 | 不可用 | 在分式分子内输入的字符不显示且原字符被删（已撤销恢复），公式内右键与工具栏都没有根式次数入口；导出核对：出现新的分子 无；有次数的根式 1→1 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#kdocs) | 常用 | 受损 | 选中矩阵中的一个元素输入 5，整个矩阵被替换成 [5]（已撤销恢复），且没有分段函数加行入口；导出核对：矩阵元素有改动（9→9 个单元）；分段函数行数 2→2（eqArr 或矩阵写法均计） |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#kdocs) | 常用 | 受损 | 选中积分上限输入 2，整个积分被替换为“2”（已撤销恢复），无法只改上下限；导出核对：n 元运算符 3→3 个；新的上下限 无 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#kdocs) | 常用 | 仅保留 | 开始选项卡（含溢出项）、文字效果下拉与右键都没有拼音指南入口，导出 EQ 拼音域保留 |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#kdocs) | 常用 | 部分 | 右侧文本面板下标按钮把 m² 的上标改为下标；文本面板与开始选项卡都没有字符位置（提升/降低）设置，无法提升 3 磅；已有提升降低保留；导出核对：上标 1→0、下标 1→2；新增提升 3 磅的文字：无 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#kdocs) | 常用 | 部分 | 右侧文本面板缩放下拉 200%→150% 正确，但字符间距紧缩只能按厘米两位小数输入，最小 0.04 厘米导出为紧缩 1.15 磅而非 1 磅；导出核对：加宽行间距 ['-23']（要 -20），缩放行 ['150']（要 150） |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#kdocs) | 常用 | 部分 | 开始 → 突出显示下拉把黄色改为绿色成功；开始、页面选项卡与右侧文本/段落面板都没有字符底纹入口，无法加字符底纹；导出核对：黄色行示例已变绿色；新增字符底纹的文字：无 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#kdocs) | 常用 | 部分 | 开始选项卡、右键→字体面板与下划线样式里都没有着重号入口，只能用格式刷从已有着重号文字复制，导出 em=dot |
| [C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md#kdocs) | 常用 | 部分 | 右侧段落面板取消“与下段同页”并勾选“段中不分页”“段前分页”，导出 keepLines 与 pageBreakBefore 生效；导出核对：与下段同页切换 0 处，段中不分页切换 1 处，新增段前分页 1 处 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#kdocs) | 常用 | 部分 | 页面 → 页边距 → 更多设置把本节上边距改 3 cm、左边距改 3.5 cm 生效；页边距对话框没有装订线选项，无法修改装订线位置（原 1 cm 装订线保留）；导出核对：边距变化 top,left；装订线宽 567→567，位置在上=False（装订线位置未改） |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#kdocs) | 常用 | 部分 | 插入 → 分页下拉 → 奇数页分节符新插入成功（导出 oddPage）；没有修改已有分节符类型的入口，退格删除下一页分节符会合并段落并让上一节丢失页面设置，无法改为连续 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#kdocs) | 常用 | 部分 | 首页页眉可直接改字；“首页不同”只在“页码→更多设置”对话框里，取消后同时给本节插入了页码，需再手动删除，属绕路 |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#kdocs) | 常用 | 部分 | 页脚编辑状态下页码菜单不可用，无法在光标处插入 PAGE/NUMPAGES；只能用页码对话框的“第 1 页 共 x 页”预设，它把现有页脚整体当页码挪位置，不能自由插入 |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#kdocs) | 常用 | 部分 | 页眉表格单元格可直接输入（导出含“已修改”），但页眉浮动图片只能选中，拖动只弹出右键菜单，无法移动位置；导出核对：浮动图片位置未变；表格单元格文字已改 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#kdocs) | 常用 | 部分 | 斜线单元格内可输入文字并导出保留，但单元格浮动工具栏边框下拉和表格手柄菜单都没有斜线选项，无法删除斜线；导出核对：首格文字已改；左上斜线仍在，右上斜线仍在；已体现 改表头文字，缺 删除斜线 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#kdocs) | 常用 | 部分 | 单元格浮动工具栏垂直对齐改为底端对齐（导出 vAlign=bottom），但手柄菜单、右键与文字排版均无单元格边距和文字方向入口；导出核对：变化的单元格数：边距 0，垂直对齐 1，文字方向 0；已体现 垂直对齐，缺 边距、文字方向 |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md#kdocs) | 常用 | 部分 | 列边框有拖动光标但自动化拖动未生效，改用右键“列宽”输入把第 2 列加宽；“自动调整”只有适应页面宽度、平均分布行/列，没有“根据内容调整”；导出核对：列宽 [1200, 3000, 4826]→[1200, 3600, 4826]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#kdocs) | 常用 | 部分 | 表格手柄菜单→对齐方式把整表改为右对齐（导出 jc=right），但没有表格左缩进入口；导出核对：居中表格 jc center→right（行级 ['right']）；左缩进 840→840；已体现 改为右对齐，缺 修改左缩进 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#kdocs) | 常用 | 部分 | 右键→插入行列→右侧插入 1 列成功（导出 7 列网格，gridBefore/gridAfter 保留），但右键与浮动工具栏删除只有删除行/列/表格，无删除单元格；导出核对：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格 |
| [C08-01 嵌入型图片](https://quirekit.github.io/docx-bench/probes/C08-01/index.md#kdocs) | 常用 | 部分 | 拖动右下角控点可缩放嵌入图片；右键有“更改图片”入口，但点击后只弹系统选文件窗口，测试环境无法选文件，替换未完成验证；导出核对：图片已缩放，但图片内容未更换 |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#kdocs) | 常用 | 部分 | 新增段落套“标题 2”后目录工具“更新整个目录”出现新条目；但新标题在金山里被单独排到下一页，目录页码仍写 1，显示与目录不一致 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#kdocs) | 常用 | 部分 | 插入→脚注尾注下拉→插入尾注新增第 iii 条并导出保留，但尾注设置对话框只有编号格式、编号方式和应用范围，没有位置（节末/文档末）选项 |

### 编辑扣分项截图

*C02-06 段落边框与底纹 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-06-after.webp)

*C04-02 中文编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-after.webp)

*C04-05 正规形式编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-after.webp)

*C05-05 文档网格 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-after.webp)

*C06-03 链接到前一节与断开 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-after.webp)

*C06-04 页码格式与重新起始 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-after.webp)

*C09-01 柱形图与条形图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-after.webp)

*C09-02 折线图与组合图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-after.webp)

*C10-02 题注 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-after.webp)

*C10-03 交叉引用 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-after.webp)

*C13-03 分式、根式、上下标 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-after.webp)

*C13-04 矩阵与分段函数 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-after.webp)

*C13-05 积分、求和与极限 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-after.webp)

*C14-01 拼音指南 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-after.webp)

*C01-05 上标与下标、位置提升降低 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-after.webp)

*C01-06 字符间距与缩放 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-after.webp)

*C01-07 突出显示与字符底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-07-after.webp)

*C01-09 着重号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-after.webp)

*C02-07 分页控制 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-after.webp)

*C05-02 页边距与装订线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-after.webp)

*C05-03 分节符类型 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-after.webp)

*C06-01 首页不同 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-after.webp)

*C06-05 第 X 页共 Y 页 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-after.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-06-after.webp)

*C07-05 斜线表头 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-after.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-after.webp)

*C07-07 固定列宽与根据内容调整 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-after.webp)

*C07-10 表格对齐与缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-after.webp)

*C08-01 嵌入型图片 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-01-after.webp)

*C10-01 目录 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-after.webp)

*C11-03 尾注位置 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-after.webp)

## 往返扣分项（5 项未得满分，116 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#kdocs) | 常用 | 部分 | 界面截图判定；符号字体项目符号正确；图片项目符号（蓝色方块）显示为黑色圆点；往返：图片项目符号回开后明显放大 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#kdocs) | 常用 | 部分 | 长脚注跨页续排生效，但缺“（转下页）”续接通知；往返：“（转下页）”续页提示丢失，footnotes 中没有 continuationNotice |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#kdocs) | 常用 | 部分 | 两条批注与回复在批注栏显示，但已解决的线程与未解决的外观相同（Word 淡显）；往返：批注作者缩写丢失，[甲1] 变成 [1] |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#kdocs) | 常用 | 部分 | 四位作者的修订与批注都显示，但修订颜色全部为红色，未按作者区分；往返：部分批注作者缩写丢失，[丙3] 变成 [3] |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#kdocs) | 一般 | 部分 | 短分隔线与第 4 条脚注跨页续排正确，但缺“（转下页）”续接通知；往返：“（转下页）”续页提示丢失 |

### 往返扣分项截图

*C04-06 项目符号 · 往返 部分 · 往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export/p06.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export-edited/p06.webp)

*C11-02 跨页续排的长脚注 · 往返 部分 · 往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p03.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p03.webp)

*C12-05 批注、回复与已解决 · 往返 部分 · 往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p05.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p05.webp)

*C12-06 多作者 · 往返 部分 · 往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p06.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p06.webp)

*C11-04 脚注分隔线与续接分隔线 · 往返 部分 · 往返：WPS 网页版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word 打开WPS 网页版原样导出](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p07.webp)
- ![Word 打开WPS 网页版编辑后导出](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p07.webp)

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-kdocs/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/kdocs-vs-classic/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/kdocs-vs-libreoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/kdocs-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/kdocs-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/kdocs-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/kdocs-vs-euro-office/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/kdocs-vs-onlyoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/kdocs-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/kdocs-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/kdocs-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/kdocs-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
