# JitWord 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/jitword/ · zh-CN: https://quirekit.github.io/docx-bench/products/jitword/index.md · en: https://quirekit.github.io/docx-bench/en/products/jitword/index.md

同类 · 总分第 13 名

- **测试版本**: 4.4（2026-12-05 至 2026-12-06 测试）
- **测试入口**: next.jitword.com 在线 demo
- **DOCX 读写**: docx4js / mammoth 转换，导出重新生成
- **项目地址**: [https://jitword.com/](https://jitword.com/)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [JitWord](https://quirekit.github.io/docx-bench/products/jitword/index.md) | **38.9** | 37.1 | 34.2 | 50.5 | 40.3 | 28.4 | 66.7 | 4.4 |

Word 视图是一整张不分页的连续纸，页面、分节、页眉页脚、图表、脚注都不显示；导出重新生成文件，图表与脚注全部丢失，公式文档因 & 未转义 Word 无法打开。

结果只代表测试时的版本。JitWord 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（88 项未得满分，31 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#jitword) | 常用 | 错误 | 加宽与紧缩正确，缩放 200% 画成字间加宽而非字形拉宽，缩放 50% 字符相互重叠挤成一团；往返后 Word 中缩放正常 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#jitword) | 常用 | 缺失 | 点式与逗号式着重号均未显示；导出不含着重号 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#jitword) | 常用 | 错误 | 自定义制表位全部未生效，按默认制表位排列：居中、右对齐、小数点对齐位置错误，右对齐前导符（点、短横线、下划线、中点）均未显示；往返后制表位保留 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#jitword) | 常用 | 错误 | 相同边框的三段各自成框未合并，三组底纹（灰色、浅蓝）均未显示；往返后底纹丢失，边框只剩段落下边线 |
| [C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md#jitword) | 常用 | 缺失 | Word 视图不分页，段前分页、孤行控制、与下段同页、段中不分页均无从体现；导出丢失段前分页、与下段同页、段中不分页，且“段中不分页”段落被写成两端对齐后在 Word 中各行被拉开 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#jitword) | 常用 | 错误 | 标点挤压未生效（连续标点按全宽）、句号不悬挂行尾、关闭禁则的段落仍执行禁则、中西文与中文数字之间未自动加空；仅基本行首行尾禁则正确；往返后各段的溢出、禁则与自动加空设置丢失 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#jitword) | 常用 | 错误 | “切换属性示例”显示为加粗，Word 按切换属性取消加粗；其余覆盖正确；往返后 Word 中该处也变为加粗 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#jitword) | 常用 | 错误 | Symbol 字体圆点显示为方框缺字符，两个图片项目符号也显示为方框；Wingdings 箭头、方块、对勾与宋体●正确；往返后 Symbol 圆点恢复正常，图片项目符号变成普通圆点 |
| [C05-01 纸张与方向混排](https://quirekit.github.io/docx-bench/probes/C05-01/index.md#jitword) | 常用 | 缺失 | Word 视图为一整张不分页的连续纸，A4 纵向、A4 横向、B5 三种纸张与方向都不显示，三页内容连排在同一宽度内；往返三种纸张保留；编辑导出“【已编辑】”只出现在首段标题末尾，其余内容与原样导出一致 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#jitword) | 常用 | 缺失 | 连续纸统一按 2.54 cm 边距排版，本节 3.7/2.6/2.8 cm 边距与 1 cm 装订线不显示；往返边距与装订线保留 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#jitword) | 常用 | 缺失 | 连续纸上看不到分节与分页，奇数页、偶数页分节及其空白页不体现；往返四个节与空白第 6 页保留 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#jitword) | 常用 | 缺失 | 两栏、不等宽三栏、分隔线与栏中分栏符都不显示，全部按单栏排版；往返分栏保留 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#jitword) | 常用 | 缺失 | 倾斜文字水印“内部资料”与冲蚀图片水印都不显示；往返两种水印保留 |
| [C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md#jitword) | 常用 | 缺失 | 只在纸顶显示首节页眉、纸底显示末节页脚，本节奇偶页页眉页脚与页码都不显示；往返保留 |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md#jitword) | 常用 | 缺失 | 第一、二节的页眉页脚都不显示，无法体现链接与断开；往返保留 |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#jitword) | 常用 | 缺失 | 罗马数字前言页码与“- 1 -”样式页码都不显示；往返保留 |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#jitword) | 常用 | 缺失 | 含 PAGE、NUMPAGES、SECTIONPAGES 的页脚不显示；往返保留 |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#jitword) | 常用 | 缺失 | 页眉中的嵌入图片、2×2 表格与浮动图片都不显示；往返对象位置保留，但页眉表格的单元格左右边距丢失，文字贴边 |
| [C07-02 跨页重复标题行](https://quirekit.github.io/docx-bench/probes/C07-02/index.md#jitword) | 常用 | 缺失 | 连续纸不分页，标题行重复无从体现；往返续页标题行重复保留，但两行标题文字被加粗 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#jitword) | 常用 | 缺失 | 左上斜线与末行反斜线都未显示；导出斜线丢失 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#jitword) | 常用 | 错误 | 四周型、紧密型、穿越型图片都靠左压在正文上，文字不环绕，紧密型从右侧移到左侧，上下型图片靠左而非居中；衬于下方与浮于上方正确；导出后紧密型移到左侧、上下型靠左 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#jitword) | 常用 | 错误 | 七个形状竖排成一列：渐变与斜线图案填充未显示，三角形虚线显示为实线，右箭头变成矩形且无阴影，心形缺失，云形变成实线灰矩形；导出后同样丢失 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#jitword) | 常用 | 错误 | 浮动文本框不显示；链接文本框不续排，左框撑高装下全部文字，右框为空并排到下方；无边框文本框正确；导出后浮动文本框移到左侧，左框文字截断、右框为空 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#jitword) | 常用 | 缺失 | 矩形文本框、渐变椭圆、三角形、浮动圆角矩形与虚线箭头全部不显示，只剩文本框文字；导出后这些形状丢失 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#jitword) | 常用 | 缺失 | Word 视图为一整张连续纸不分页（不降级）；柱形图与条形图都不显示，只剩说明文字；导出 DOCX 不含任何图表部件，Word 打开后图表丢失；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#jitword) | 常用 | 缺失 | 折线图与组合图都不显示，只剩说明文字；导出不含图表，Word 中图表丢失 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#jitword) | 常用 | 缺失 | 饼图与圆环图都不显示，只剩说明文字；导出不含图表，Word 中图表丢失 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#jitword) | 常用 | 缺失 | Word 视图为一整张连续纸不分页（不降级）；正文中脚注引用标记与页底脚注全部不显示；导出中脚注引用与脚注内容全部丢失（footnotes.xml 只剩分隔线）；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#jitword) | 常用 | 缺失 | 长脚注及其引用标记不显示，续排与“（转下页）”无从体现；导出中脚注全部丢失 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#jitword) | 常用 | 缺失 | 节末尾注 i、ii 与文末尾注 iii 及其引用标记都不显示；导出不含 endnotes.xml，尾注全部丢失 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#jitword) | 常用 | 错误 | 矩阵显示成一行“[102 − 131420]”，分段函数没有分行并把对齐符显示为字面“&amp;”“&lt;”；导出因“&”未转义无法打开 |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md#jitword) | 常用 | 缺失 | 旧式公式对象的预览图 x²+y²=r² 没有显示，只剩前后文字（探针尚非真实 OLE 对象）；导出因“&”未转义无法打开 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#jitword) | 常用 | 错误 | 拼音没有排在字上方，而是与基础文字排成一行（如“pīn拼yīn音”）；往返后同样展开为行内文字，ruby 结构丢失；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页 |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#jitword) | 常用 | 偏差 | 双线、点线、波浪线、虚线与红色下划线正确，但粗线画成普通单线、点划线画成虚线、仅字下划线画成连续线；往返后所有线型都变成单线，下划线红色丢失 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#jitword) | 常用 | 偏差 | 左/中/右/两端/单行分散均正确；分散对齐末行把英文单词拆成字母逐个撑开（Word 以单词为单位）；Word 视图不分页，导出丢失段前分页；编辑导出“【已编辑】”只出现在本探针标题末尾 |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md#jitword) | 常用 | 偏差 | 单倍、1.5 倍、2.5 倍与固定值 28 磅正确，最小值 20 磅显示约 32 磅（Word 20 磅） |
| [C02-04 段前段后](https://quirekit.github.io/docx-bench/probes/C02-04/index.md#jitword) | 常用 | 偏差 | 磅与行单位的段前段后正确，但“不在相同样式的段落间增加间距”未生效，三段相同样式段落仍各隔 12 磅；往返后该设置丢失 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#jitword) | 常用 | 偏差 | 五级中文编号格式正确，但第二级（一）与第四级（1）编号和文字比 Word 靠左约 12～22 磅 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#jitword) | 常用 | 偏差 | “第1章 / 1.1”随标题样式生成，正文段不参与编号；但标题 1“第1章 概述”整行中文未显示加粗（黑体常规粗细）；编号数字为细体（字体替换） |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#jitword) | 常用 | 偏差 | 第二级显示 1.1/1.2/2.1、第三级显示“一.1.1”正确，但第一级“第一部分”伸进左页边距约 44 磅；往返后第三级变成“1.1.1” |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#jitword) | 常用 | 偏差 | 网格行距约 29 磅与 Word 一致，但字符网格未生效，每行 28 字挤在版心左侧约三分之二宽度内；版心边距也未按本节设置；往返网格保留 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#jitword) | 常用 | 偏差 | 连续纸顶部显示首节的“首页页眉”，但不分页，第 2 页的“非首页页眉”无处显示；往返保留；编辑导出“【已编辑】”只出现在首段标题末尾，其余内容与原样导出一致 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#jitword) | 常用 | 偏差 | 纸底显示末节页脚及其单线上边框，距边界接近 1 cm；但本节页眉及其深蓝双线下边框不显示（纸顶是首节页眉）；往返保留 |
| [C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md#jitword) | 常用 | 偏差 | 横纵合并正确，但五列等宽的表格 A 列显示为其他列的约两倍宽；往返合并与列宽保留（导出丢失全部段前分页，各探针不再另起一页，Word 中由 14 页变为 7 页）；编辑导出“【已编辑】”只出现在首段标题末尾，其余内容与原样导出一致 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#jitword) | 常用 | 偏差 | 单元格边距、行高与垂直对齐正确，但竖排文字、旋转 90°、旋转 270° 三格按横排显示；导出文字方向丢失，Word 中三格变为横排 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#jitword) | 常用 | 偏差 | A2/A3 冲突处显示为蓝色单线而非红色双线，横条纹底纹显示为纯色；导出冲突处红色双线保留，但 25% 图案底纹与横条纹丢失为纯色 |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#jitword) | 常用 | 偏差 | Word 视图为一整张连续纸不分页（不降级）；目录多级缩进、点状前导符与页码均显示，但前导符在页码前提前结束、页码未右对齐到版心边缘，条目行距偏大、文字为字体替换；往返后 TOC 域保留，但二三级条目缩进变小、一级条目字号变大；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致 |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md#jitword) | 常用 | 偏差 | 超链接文字显示为粗体且下划线加粗；往返后外部链接保留，但屏幕提示丢失，“示例书签”“插入点书签”丢失，书签内部链接目标变成不存在的“____” |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#jitword) | 常用 | 偏差 | 界面：新格式正确显示，但没有任何格式修订标示与修订竖线 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#jitword) | 常用 | 偏差 | 界面：修订按类型（插入绿、删除红）而非按作者着色，“实施日期另行通知”加粗显示但无格式修订标示；批注只有范围高亮 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#jitword) | 常用 | 偏差 | Word 视图为一整张连续纸不分页（不降级）；行内分式、根式、下标正确，但线性分式 1/4 与斜分式 3/8 都显示成上下分式；导出 DOCX 的 word/document.xml 中公式文本“&”未转义，XML 不合法，原样与编辑导出 Word 都报错无法打开 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md#jitword) | 常用 | 偏差 | 无编号显示公式居中正确，但带编号的两个公式没有居中、编号紧跟公式而非右对齐，公式 (2) 的分式缩成行内尺寸；导出因“&”未转义无法打开 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#jitword) | 常用 | 偏差 | 结构正确，但分子中的嵌套分式 1/2 缩成脚本字号，三个公式行距压紧；导出因“&”未转义无法打开 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#jitword) | 一般 | 缺失 | 单线黑框与红色双线框均未显示；导出不含字符边框 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#jitword) | 一般 | 缺失 | 阴影、空心、阴文、阳文均按普通文字显示；导出不含这四种效果 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#jitword) | 一般 | 错误 | 首字下沉与悬挂都画成单独一行的大字，正文排在其下方而不是环绕；导出不含首字下沉框架，Word 中同样显示为独立大字段落 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#jitword) | 一般 | 错误 | 只显示标题行蓝底与横线：标题行文字未变白加粗，镶边行、镶边列、首列、末列与汇总行格式均未显示，单元格未居中；往返后仅标题行底色与边框保留，其余条件格式丢失 |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md#jitword) | 一般 | 错误 | 默认制表符与无分隔字符两组正确；单独设置 42 磅制表位的一组首行文字落在 63 磅，“编号后为空格”一组仍按制表符与悬挂缩进显示；往返后 42 磅自定义制表位丢失，首行文字落在约 60 磅 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#jitword) | 一般 | 缺失 | 页面边框不显示；往返双线页面边框保留 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#jitword) | 一般 | 缺失 | 行号不显示；往返行号保留，但“取消行号”段落的设置丢失，该段 3 行也被编号计数 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#jitword) | 一般 | 缺失 | 连续纸无页面，垂直居中与底端对齐都不体现；往返两页的垂直对齐保留 |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md#jitword) | 一般 | 缺失 | 屏幕上未显示浅黄页面背景；导出文件中 w:background 丢失 |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md#jitword) | 一般 | 缺失 | 连续纸不分页，行跨页断开与禁止断开无从体现；导出丢失 cantSplit，Word 中第 2 行被跨页拆开 |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md#jitword) | 一般 | 错误 | 两个浮动表格变成独占一行的普通表格，第一个从右侧移到左侧，正文不环绕；导出浮动定位与环绕保留 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#jitword) | 一般 | 错误 | 五个文本框都不按基准定位：相对页边距的框跑到 C08-02 正文上，页面、栏、段落、字符四个框压在本探针后段和 C08-06、C08-07 的内容上，两栏节显示为单栏；导出后相对页边距右下的框移到页面左上角 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#jitword) | 一般 | 错误 | 裁剪正确，但水平翻转、垂直翻转与旋转 90° 加水平翻转三图均未翻转，旋转 30° 的图越出单元格压到上方；导出后三处翻转丢失 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#jitword) | 一般 | 错误 | 折线多边形、直线箭头、肘形连接线与绿色虚线曲线显示，但红色贝塞尔曲线、橙色左右箭头与灰色弧形箭头缺失；导出后这三个对象丢失 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#jitword) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示，也未保留占位高度 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#jitword) | 一般 | 错误 | 渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通彩色粗体字；导出后艺术字效果丢失 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#jitword) | 一般 | 缺失 | 散点图不显示，只剩说明文字；导出不含图表，Word 中图表丢失 |
| [C10-06 计算域与 IF 域](https://quirekit.github.io/docx-bench/probes/C10-06/index.md#jitword) | 一般 | 错误 | 嵌套 IF 域把内层域代码当成结果显示为“4 > 3 "条件成立" "条件不成立" 条件成立”，算式与表格求和结果正确；往返后同样泄漏域代码，算式、SUM、AVERAGE 域固化为静态文字 |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md#jitword) | 一般 | 错误 | 称呼行 IF 域的代码泄漏为“«收件人»«性别» = "女" "女士" "先生" 先生：”（Word 为“«收件人»先生：”）；往返后同样泄漏，MERGEFIELD 固化为静态文字 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#jitword) | 一般 | 缺失 | 四条脚注、短分隔线与续接分隔线都不显示；导出中脚注全部丢失 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#jitword) | 一般 | 错误 | 界面：丙段在新旧两处都按普通文字显示、没有任何移动标记，读者看到的是重复段落；两处丙段字号也大于正文 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#jitword) | 一般 | 缺失 | 带圈字符整体未显示（“缩小文字型/增大圈号型”后为空）；往返后带圈字符丢失 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#jitword) | 一般 | 缺失 | 纵横混排的“12”“05”“AB”“2026”按普通横排显示；导出不含 eastAsianLayout，往返后纵横混排丢失 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#jitword) | 一般 | 缺失 | 双行合一未生效，文字按单行显示、括号未显示；往返后双行合一丢失，变成普通文字 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#jitword) | 一般 | 缺失 | 合并字符内容未显示（“示例单位”“合并字符示例”消失）；往返后内容丢失 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#jitword) | 一般 | 缺失 | 文本框竖排与整节竖排均按横排显示；往返后整节竖排（tbRl）保留，文本框竖排（eaVert）丢失变成横排 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#jitword) | 一般 | 缺失 | 复选框型窗体域（☒/☐）与下拉型窗体域结果“乙方案”均未显示；导出不含窗体域，往返后同样缺失 |
| [C15-04 嵌入 Excel 对象](https://quirekit.github.io/docx-bench/probes/C15-04/index.md#jitword) | 一般 | 缺失 | 探针尚未含真实嵌入工作簿，但对象预览图也未显示（只留空白）；导出不含预览图，往返后丢失 |
| [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md#jitword) | 一般 | 缺失 | 页面内容一致，但界面未按只读处理：编辑命令把“【已编辑】”写入受保护的首段标题；导出丢失 documentProtection、writeProtection 与例外区域；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页 |
| [C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md#jitword) | 一般 | 偏差 | 双删除线显示为单删除线；往返后双删除线变成单删除线 |
| [C07-04 嵌套表格](https://quirekit.github.io/docx-bench/probes/C07-04/index.md#jitword) | 一般 | 偏差 | 两处嵌套表格正确，但外层两列等宽表格左列明显偏宽；往返保留 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#jitword) | 一般 | 偏差 | 嵌入组合正确，但浮动副本靠左未水平居中，箭头尖压到下方正文；导出后浮动副本仍靠左 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#jitword) | 一般 | 偏差 | 索引条目、排序与二级条目正确，但没有点状前导符，页码紧跟条目而非右对齐；往返后 Word 中前导符与右对齐恢复，但 INDEX/XE 域固化为静态文字 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#jitword) | 一般 | 偏差 | 中英文之间自动加空未生效（“Word测试2026年版本v1.2”）；导出丢失 autoSpaceDE/DN 关闭设置，往返后“关闭自动加空”一行也被加空 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#jitword) | 冷门 | 错误 | RTL 段落按左对齐显示，句号在右端，混排行“Word 2016/120/2026”顺序错误；RTL 表格第一列在最左侧；导出丢失全部 bidi/rtl/bidiVisual，往返后段落与表格均变为从左到右；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页 |

### 显示扣分项截图

*C01-06 字符间距与缩放 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*C01-09 着重号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

*C02-05 制表位 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)

*C02-06 段落边框与底纹 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)

*C02-07 分页控制 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C02/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C02/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C02/p05.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*C02-09 中文版式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*C03-05 直接格式覆盖样式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C03/p02.webp)

*C04-06 项目符号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*C05-01 纸张与方向混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*C05-02 页边距与装订线 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*C05-03 分节符类型 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)

*C05-04 分栏 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C05/p02.webp)

*C05-09 文字水印与图片水印 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C05/p04.webp)

*C06-02 奇偶页不同 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-03 链接到前一节与断开 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-04 页码格式与重新起始 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-05 第 X 页共 Y 页 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C06/p02.webp)

*C07-02 跨页重复标题行 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C07/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C07/p02.webp)

*C07-05 斜线表头 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*C08-02 环绕方式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C08/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)

*C08-05 预设形状与填充线条 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)

*C08-08 文本框与链接文本框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*C08-12 VML 旧式形状 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C08/p06.webp)

*C09-01 柱形图与条形图 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*C09-02 折线图与组合图 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*C09-03 饼图与圆环图 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C11/p01.webp)

*C11-02 跨页续排的长脚注 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C11/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)

*C11-03 尾注位置 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)

*C13-04 矩阵与分段函数 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C13-06 旧式公式对象 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C14-01 拼音指南 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C01-03 下划线类型 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*C02-01 对齐方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)

*C02-03 行距 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C02/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)

*C02-04 段前段后 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C02/p02.webp)

*C04-02 中文编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*C04-03 标题编号与标题样式关联 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C04/p01.webp)

*C04-05 正规形式编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)

*C05-05 文档网格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C05/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*C06-01 首页不同 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C06/p01.webp)

*C06-07 页眉边框线与距边界距离 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C06/p02.webp)

*C07-01 横向与纵向合并 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C07/p01.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

*C10-01 目录 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C10/p01.webp)

*C10-04 超链接与书签 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C10/p02.webp)

*C12-02 格式修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*C12-06 多作者 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C12/p02.webp)

*C13-01 行内公式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C13-02 显示公式与公式编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*C01-08 字符边框 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*C01-12 文字效果 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C01/p03.webp)

*C02-08 首字下沉与悬挂 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*C03-04 表格样式与条件格式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C03/p02.webp)

*C04-07 编号后的制表符与空格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C04/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C04/p03.webp)

*C05-06 页面边框 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*C05-07 行号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*C05-08 页面垂直对齐 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C05/p03.webp)

*C05-10 页面背景色 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C05/p04.webp)

*C07-03 行跨页断开与禁止断开 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C07/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C07/p03.webp)

*C07-08 浮动表格与文字环绕 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*C08-04 裁剪、旋转与翻转 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C08/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)

*C08-06 自由曲线与箭头 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C08/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C08/p05.webp)

*C09-04 散点图 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C09/p01.webp)

*C10-06 计算域与 IF 域 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*C10-07 邮件合并域 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C11/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C11/p03.webp)

*C12-03 移动修订 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C12/p01.webp)

*C14-02 带圈字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C14-04 双行合一 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)

*C14-06 竖排文字 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C14/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C14/p02.webp)

*C15-03 旧式窗体域 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*C15-04 嵌入 Excel 对象 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C15/p01.webp)

*C17-01 限制编辑与只读推荐 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C17/p01.webp)

*C01-04 删除线与双删除线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C01/p02.webp)

*C07-04 嵌套表格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C07/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*C08-07 组合对象 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C08/p04.webp)

*C10-08 索引 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C10/p03.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

*C16-01 从右到左段落与表格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C16/p01.webp)

## 编辑扣分项（63 项未得满分，11 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#jitword) | 常用 | 不可用 | 导入的点式与逗号式着重号都不显示；“开始”的下划线、大小写等下拉与各功能区均无着重号入口；导出核对：没有新增或改类型的着重号 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#jitword) | 常用 | 不可用 | 自定义制表位未生效、前导符不显示；没有标尺，段落缩进面板与右键菜单也没有制表位入口，无法新增或删除制表位；导出核对：新增制表位 无；删除制表位 无 |
| [C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md#jitword) | 常用 | 不可用 | 连续视图不分页，段前分页、孤行控制、与下段同页、段中不分页都无从体现；段落缩进、行距等面板也没有这些开关；导出核对：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 0 处 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#jitword) | 常用 | 不可用 | 功能区、段落面板与右键均无标点挤压或中西文自动加空的开关；导入后标点未压缩、中西文间也未加空，特性本身未显示；导出核对：标点挤压未变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 0）；中西文自动加空有切换 0 处（关→开仅在显式写出属性时计）（另有 2 处关→开但属性被省略，可能是导出丢了属性，不计） |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md#jitword) | 常用 | 仅保留 | 样式继承显示基本正确，可在周围输入；但“开始”只有段落/一级至六级标题的节点类型下拉，没有修改样式定义的入口，无法改中间层级样式字体；导出核对：标题1/继承层级各组的生效字体都未变 |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md#jitword) | 常用 | 仅保留 | 正文与默认格式显示正确；没有样式管理或修改正文样式的入口，无法改正文样式字号与段后；导出核对：正文样式字号 21→21，段后 无→无；示例段实际字号 21，段后 None |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#jitword) | 常用 | 仅保留 | “编号下拉 → Word 编号设置”只有起始值、格式、模板、对齐、后缀与位置，没有“正规形式编号”开关，无法关闭（第一级仍伸进左页边距）；导出核对：第二级仍为正规形式（isLgl） |
| [C05-01 纸张与方向混排](https://quirekit.github.io/docx-bench/probes/C05-01/index.md#jitword) | 常用 | 不可用 | 连续单页视图，横向节与 B5 节都不显示；右侧“页面设置”只有整篇一套方向与纸张，没有分节，无法单独把横向节改纵向、B5 节改 A4；导出核对：横向节现为 16838×11906，B5 节现为 10318×14570，与原文件相同 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#jitword) | 常用 | 不可用 | 连续视图不显示分节与分页；“插入”只有分割线/分隔线/分栏，没有分节符入口，无法把下一页改连续或插入奇数页分节符 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#jitword) | 常用 | 不可用 | 两栏、三栏与分隔线都按单栏显示；“插入 → 分栏”只会插入新的分栏布局块（已撤销），不能改本节栏数、开关分隔线或插入分栏符；导出核对：栏数 2→2，分隔线 True→True，分栏符 1→1 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#jitword) | 常用 | 仅保留 | 网格行距显示正确但字符网格未生效；右侧“页面设置”只有方向、纸张与页边距，没有文档网格，无法改每行字数与每页行数；导出核对：换算为每行 28 字、每页 22 行，与原文件相同 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#jitword) | 常用 | 不可用 | 导入的文字水印与图片水印都不显示；“页面设置 → 水印设置”的启用水印为关闭，不认导入水印，无法修改水印文字或删除图片水印；导出核对：文字水印 ['内部资料']→['内部资料']；图片页仍有图片水印 |
| [C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md#jitword) | 常用 | 不可用 | 连续视图整篇只显示一个页眉层和一个页脚层（来自最后一节），奇数页与偶数页页脚都不显示，无法分别修改；导出核对：奇数页页脚未改；偶数页页脚未改 |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md#jitword) | 常用 | 不可用 | 连续视图只有一个页眉层和页脚层，第一、二节的页眉页脚都不显示，也没有“链接到前一节”开关 |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#jitword) | 常用 | 不可用 | 连续视图不分页、不显示页码；“插入”没有页码入口，页脚编辑提示“页码域不可编辑”，无法改页码格式或起始页码；导出核对：前言节格式 upperRoman→upperRoman，起始页码 [1, 1]→[1, 1] |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#jitword) | 常用 | 不可用 | 页脚只能编辑纯文字（提示“仅支持文字编辑，页码域不可编辑”），“插入”也没有页码/页数域，无法插入“第 X 页 共 Y 页”；导出核对：“第 X 页 共 Y 页”2→2 处，PAGE 域 2→2，NUMPAGES 域 2→2 |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#jitword) | 常用 | 不可用 | 页眉中的嵌入图片、2×2 表格与浮动图片都不显示；双击页眉只能编辑文字（“仅支持文字编辑”）；导出核对：浮动图片位置未变；表格单元格文字未改 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#jitword) | 常用 | 不可用 | 本节页眉及其双线下边框不显示；双击页脚只进入“仅支持文字编辑”状态，没有页眉页脚边框线或距边界距离的设置；导出核对：页眉边框 未变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→567 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#jitword) | 常用 | 不可用 | 斜线表头的两条斜线都不显示，表格浮动工具条与右键也没有斜线入口；导出核对：首格文字未改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#jitword) | 常用 | 仅保留 | 表格对齐与缩进显示正确；表格浮动工具条、块手柄与右键都没有表格对齐或缩进入口，“开始 → 文字对齐”只改单元格文字；导出核对：居中表格 jc center→center（行级 无）；左缩进 840→840 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#jitword) | 常用 | 不可用 | VML 矩形、渐变椭圆、三角形、浮动圆角矩形与虚线箭头都不显示，只剩文本框文字，无法移动或改填充色；导出核对：导出里没有这些形状（原 5 个），形状丢失 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#jitword) | 常用 | 不可用 | 柱形图与条形图都不显示，只剩说明文字，无法修改图表数据或标题；导出核对：导出里没有图表部件（原 2 个），图表可能被转成图片或丢失 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#jitword) | 常用 | 不可用 | 折线图与组合图都不显示，只剩说明文字，无法修改系列颜色或数据标记；导出核对：导出里没有图表部件（原 2 个） |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#jitword) | 常用 | 不可用 | 饼图与圆环图都不显示，只剩说明文字，无法修改扇区值或数据标签；导出核对：导出里没有图表部件（原 2 个） |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#jitword) | 常用 | 仅保留 | 题注显示正确但为静态文字；“插入”只有目录、引用（引用块）等，没有插入题注入口，无法插入新题注并顺延编号；导出核对：题注数 4→4，没有新题注 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#jitword) | 常用 | 仅保留 | 交叉引用显示正确但为静态文字；界面没有插入交叉引用或更新域的入口；导出核对：引用域 7→0 个；标题被改的书签 0 个，其文字型引用已更新 0 个、仍是旧结果 0 个 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#jitword) | 常用 | 不可用 | 导入后脚注引用与脚注内容全部丢失，界面（插入、审阅等选项卡）也没有插入脚注或设置编号格式的入口；导出无 footnoteReference；导出核对：脚注引用 5→0；编号格式 decimalEnclosedCircleChinese→decimalEnclosedCircleChinese |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#jitword) | 常用 | 不可用 | 长脚注及其引用标记都不显示，也没有脚注入口，无法修改脚注文字；导出核对：导出里本探针没有脚注引用 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#jitword) | 常用 | 不可用 | 节末尾注与文末尾注都不显示，也没有插入尾注或设置尾注位置的入口；导出核对：尾注引用 2→0；位置 sectEnd→docEnd；位置不是节末 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#jitword) | 常用 | 不可用 | 格式修订直接按修改后的格式显示，没有修订标记，点击也不弹出接受/拒绝小窗，无法接受某一处格式修订；导出核对：字符格式修订剩余 0 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '已接受'}；其余字符格式修订也已消失（被一并接受或导出丢失） |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#jitword) | 常用 | 不可用 | 导入后批注只剩正文高亮，评论列表显示 0 条、点击高亮也看不到批注内容，无法回复或标为已解决；导出不含任何批注；导出核对：新增回复 0 条；新标为已解决的批注 0 条 |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md#jitword) | 常用 | 不可用 | 旧式公式对象的预览图不显示，只剩前后文字，无法选中或移动；导出核对：导出里找不到旧式公式对象（预览图丢失） |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#jitword) | 常用 | 不可用 | 拼音指南导入后展开成行内文字（拼音不在字上方）；没有拼音指南入口，把“zhǎng”改为“cháng”并设六号只是改普通文字，导出无 ruby；导出核对：导出里没有任何拼音（原 11 处），拼音丢失 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#jitword) | 常用 | 仅保留 | 内容控件显示正确但已展平为普通文字：点击复选框、下拉项与日期都没有反应，只能在纯文本处打字，导出不含任何 w:sdt；导出核对：导出里没有任何内容控件（w:sdt），控件被改写成普通文字 |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#jitword) | 常用 | 部分 | “开始 → 下划线”下拉可选波浪线并在颜色板设红色，编辑器显示正确；但导出 DOCX 退回单线且丢失下划线颜色；导出核对：仍为 single，无颜色 |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#jitword) | 常用 | 部分 | “开始 → 上标/下标”可把 m² 改为下标（需先取消上标），导出 vertAlign=subscript；没有字符位置提升/降低的入口；导出核对：上标 1→0、下标 1→2；新增提升 3 磅的文字：无 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#jitword) | 常用 | 部分 | 选中加宽段经“开始 → 字间距”选 -1pt、缩放 200% 段经“字符缩放”下拉选 150%，导出 spacing=-20、w=150 正确；但编辑器中 150% 用整体拉伸绘制，字符相互重叠 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#jitword) | 常用 | 部分 | 只有“开始 → 背景颜色”一个入口：黄色突出显示改绿色后变成底纹（导出 w:shd 而非 w:highlight），给文字加底纹正常；导出核对：黄色行示例已变绿色；新增字符底纹的文字：无 |
| [C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md#jitword) | 常用 | 部分 | “开始 → 段落缩进”面板把首行改 0、悬挂 2 em、左缩进 2 em，编辑器显示为悬挂 2 字符；但导出 DOCX 中该段缩进全部丢失（无 w:ind）；导出核对：首行缩进段未改悬挂；左缩进有变化的示例段：无 |
| [C02-04 段前段后](https://quirekit.github.io/docx-bench/probes/C02-04/index.md#jitword) | 常用 | 部分 | “开始 → 段前距/段后距 → 自定义”把段前改 12 pt、段后改 6 pt，编辑器显示正确；但导出写成段前段后均为 0；导出核对：段前 before=0 beforeLines=None（要 240、无行单位）；段后 after=0 afterLines=None（原 156/50） |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#jitword) | 常用 | 部分 | “开始 → 段落边框”可把红色边框段改为虚线、蓝色、所有边框，编辑器显示正确，但导出只剩虚线下边框；段落底纹不显示且没有入口；导出核对：边框线型已改，颜色已改，底纹色未改 |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#jitword) | 常用 | 部分 | 导入的大纲级别段落成为标题节点，“开始 → 段落类型”把“大纲 2 级”段改为一级标题后外观不变、左侧“大纲”导航随之升级；但导出写成“标题 1”样式而非大纲级别 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#jitword) | 常用 | 部分 | “开始 → 清除”可清除直接格式，但连样式带来的格式一起清掉：标题 1 失去加粗与样式字体、继承层级 1 段落失去楷体深蓝色并保留居中，未恢复为样式格式；导出核对：“标题1+直接格式”只清除了部分直接格式 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#jitword) | 常用 | 部分 | “开始 → 段落类型下拉”可把正文段改为二级标题（导出 Heading2），但编辑器中该段既未获得“1.3”标题编号也未改成标题外观；导出核对：该段标题级别 2，编号 无（套了标题样式但没有编号） |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#jitword) | 常用 | 部分 | 无序列表没有符号库或图片项目符号入口；只能在“编号下拉 → Word 编号设置”的模板框手输 ◆ 绕路替换，导出为 decimal 格式加文字 ◆ |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#jitword) | 常用 | 部分 | 右侧“页面设置”对话框可改上/左边距（改为 3.0 cm 后版心随之变化），但没有装订线设置；且导出 DOCX 仍是原边距，改动未保留；导出核对：边距与装订线都与原文件相同 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#jitword) | 常用 | 部分 | 双击页眉进入“页眉 仅支持文字编辑”状态，首页页眉追加文字后点完成，导出 header 中保留；但没有“首页不同”开关，无法关闭首页不同；导出核对：首页页眉文字已改；首页不同仍开启 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#jitword) | 常用 | 部分 | 表格浮动工具条“垂直对齐”可把“顶端对齐”格改为底端，导出 vAlign=bottom；单元格边距与文字方向没有入口（三种文字方向也按横排显示）；导出核对：变化的单元格数：边距 0，垂直对齐 1，文字方向 3；已体现 垂直对齐、文字方向，缺 边距 |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md#jitword) | 常用 | 部分 | 拖动列边框可改列宽（第一列 2.12→3.7 cm，导出 gridCol 随之改变）；界面没有“根据内容调整/自动调整”入口；导出核对：列宽 [1200, 3000, 4826]→[2100, 3000, 4830]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#jitword) | 常用 | 部分 | 单元格边框可选线宽与线型、边框位置，单元格背景色可改（导出 shd 8CE99A）；无边框颜色选项，选“所有边框”后线宽回到默认 1px，导出边框为 0.75 磅 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#jitword) | 常用 | 部分 | 选中 1-3、2-2 两格后用表格浮动工具条“在右侧添加列”，跨列与 gridBefore/After 正确调整；没有删除单个单元格的入口，且导出后该表列宽全部丢失（gridCol 均为 100）；导出核对：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#jitword) | 常用 | 部分 | 图片浮动条可把四周型改为“块级图片”（等同上下型，正文移到图片下方）；拖动浮动图片能移动位置，但正文不随之环绕、图片压在文字上，导出为 wrapNone（紧密/穿越型环绕本就丢失）；导出核对：第一张图环绕 嵌入型；位置/尺寸变化的图片 [2, 3]（仅比较 XML 偏移，重排效果无法判断） |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#jitword) | 常用 | 部分 | 可在矩形形状内的文字后输入并保留到导出；选中形状只出现控制点，没有填充色或线型入口；导出核对：形状 8→7 个；改变：文字；缺：填充、线型 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#jitword) | 常用 | 部分 | 可在链接文本框中输入文字并保留到导出；选中文本框只有控制点，右键也没有边框入口，无法修改文本框边框；导出核对：文本框 4→4 个；文字变化 1 处，边框变化 0 处 |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#jitword) | 常用 | 部分 | 新增段落设为二级标题后，目录块的“更新目录”能加入新条目；但更新后所有条目页码都变成 1（第 2 章原为第 2 页），新标题也没有 1.3 编号，导出同样 |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md#jitword) | 常用 | 部分 | 点击超链接→编辑可改地址，导出 rels 为新地址；界面没有插入书签的入口，无法新增书签再链接到它；导出核对：新外部地址 ['https://example.com/docs-v2']；新书签 ['H_2209be21_1ea7_4859_8961_b1129e2b85']，其中被链接的 无 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#jitword) | 常用 | 部分 | 修订不按作者区分颜色、弹窗不显示作者，“审阅”只有全部接受/拒绝；只能逐条点修订弹窗，接受审阅者甲的插入后导出乙、丙修订仍在；导出核对：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {'审阅者乙': 1, '审阅者丙': 1}；已清空 ['审阅者甲', '审阅者丁']，部分减少 无，未动 ['审阅者乙', '审阅者丙']；清空了不止一位作者的修订（像是全部接受） |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#jitword) | 常用 | 部分 | 双击公式打开“LaTeX公式编辑器”，把源码 E=mc^2 改为 E=Mc^2 后插入，显示与导出 OMML 正确；只能改 LaTeX 源码 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md#jitword) | 常用 | 部分 | 经 LaTeX 公式编辑器把显示公式 c² 改为 d²，公式编号 (1) 直接改字为 (3)，导出正确；只能改源码，编号是普通文字 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#jitword) | 常用 | 部分 | 经 LaTeX 公式编辑器把分子 x+1 改为 x+2、给根式加次数 4，显示与导出（m:deg=4）正确；只能改源码 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#jitword) | 常用 | 部分 | 矩阵导入后已丢失行列，只能在 LaTeX 公式编辑器中重写为 bmatrix 并改一个元素、把分段函数重写为三行 cases，编辑器显示正确；导出变成“$$…$$”文字，公式丢失；导出核对：导出里没有 OMML 公式（原 2 个） |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#jitword) | 常用 | 部分 | 经 LaTeX 公式编辑器把积分上限 1 改为 2，显示与导出 OMML 正确；只能改源码 |
| [C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md#jitword) | 一般 | 部分 | “开始 → 删除线”只有单删除线，无双删除线入口（导入的双删除线也显示成单线）；取消删除线正常 |

### 编辑扣分项截图

*C01-09 着重号 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-09-after.webp)

*C02-05 制表位 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-05-after.webp)

*C02-07 分页控制 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-07-after.webp)

*C02-09 中文版式 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-09-after.webp)

*C03-01 样式继承链 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-01-after.webp)

*C03-02 文档默认格式与正文样式 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-02-after.webp)

*C04-05 正规形式编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-05-after.webp)

*C05-01 纸张与方向混排 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-01-after.webp)

*C05-03 分节符类型 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-03-after.webp)

*C05-04 分栏 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-04-after.webp)

*C05-05 文档网格 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-05-after.webp)

*C05-09 文字水印与图片水印 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-09-after.webp)

*C06-02 奇偶页不同 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-02-after.webp)

*C06-03 链接到前一节与断开 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-03-after.webp)

*C06-04 页码格式与重新起始 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-04-after.webp)

*C06-05 第 X 页共 Y 页 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-05-after.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-06-after.webp)

*C06-07 页眉边框线与距边界距离 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-07-after.webp)

*C07-05 斜线表头 · 编辑 不可用（界面里没有入口，无编辑截图，附显示截图）*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*C07-10 表格对齐与缩进 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-10-after.webp)

*C08-12 VML 旧式形状 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-12-after.webp)

*C09-01 柱形图与条形图 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-01-after.webp)

*C09-02 折线图与组合图 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C09/edit/C09-03-after.webp)

*C10-02 题注 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-02-after.webp)

*C10-03 交叉引用 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-03-after.webp)

*C11-01 脚注编号格式与每页重新编号 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-01-after.webp)

*C11-02 跨页续排的长脚注 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-02-after.webp)

*C11-03 尾注位置 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C11/edit/C11-03-after.webp)

*C12-02 格式修订 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-02-after.webp)

*C12-05 批注、回复与已解决 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-05-after.webp)

*C13-06 旧式公式对象 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-06-after.webp)

*C14-01 拼音指南 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C14/edit/C14-01-after.webp)

*C15-01 内容控件 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C15/edit/C15-01-after.webp)

*C01-03 下划线类型 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-03-after.webp)

*C01-05 上标与下标、位置提升降低 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-05-after.webp)

*C01-06 字符间距与缩放 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-06-after.webp)

*C01-07 突出显示与字符底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-07-after.webp)

*C02-02 缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-02-after.webp)

*C02-04 段前段后 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-04-after.webp)

*C02-06 段落边框与底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-06-after.webp)

*C02-10 大纲级别 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C02/edit/C02-10-after.webp)

*C03-05 直接格式覆盖样式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C03/edit/C03-05-after.webp)

*C04-03 标题编号与标题样式关联 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-03-after.webp)

*C04-06 项目符号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C04/edit/C04-06-after.webp)

*C05-02 页边距与装订线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-02-after.webp)

*C06-01 首页不同 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C06/edit/C06-01-after.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-06-after.webp)

*C07-07 固定列宽与根据内容调整 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-07-after.webp)

*C07-09 边框冲突与单元格底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-09-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-11-after.webp)

*C08-02 环绕方式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-02-after.webp)

*C08-05 预设形状与填充线条 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-05-after.webp)

*C08-08 文本框与链接文本框 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C08/edit/C08-08-after.webp)

*C10-01 目录 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-01-after.webp)

*C10-04 超链接与书签 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C10/edit/C10-04-after.webp)

*C12-06 多作者 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C12/edit/C12-06-after.webp)

*C13-01 行内公式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-01-after.webp)

*C13-02 显示公式与公式编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-02-after.webp)

*C13-03 分式、根式、上下标 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-03-after.webp)

*C13-04 矩阵与分段函数 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-04-after.webp)

*C13-05 积分、求和与极限 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-05-after.webp)

*C01-04 删除线与双删除线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/jitword/C01/edit/C01-04-after.webp)

## 往返扣分项（77 项未得满分，42 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#jitword) | 常用 | 丢失 | 点式与逗号式着重号均未显示；导出不含着重号 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#jitword) | 常用 | 丢失 | 相同边框的三段各自成框未合并，三组底纹（灰色、浅蓝）均未显示；往返后底纹丢失，边框只剩段落下边线 |
| [C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md#jitword) | 常用 | 丢失 | Word 视图不分页，段前分页、孤行控制、与下段同页、段中不分页均无从体现；导出丢失段前分页、与下段同页、段中不分页，且“段中不分页”段落被写成两端对齐后在 Word 中各行被拉开 |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#jitword) | 常用 | 丢失 | 缩进与加粗显示正确，导航层级无法从页面核对；导出丢失大纲级别，Word 中外观不变但不再进入导航窗格 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#jitword) | 常用 | 丢失 | 左上斜线与末行反斜线都未显示；导出斜线丢失 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#jitword) | 常用 | 丢失 | 七个形状竖排成一列：渐变与斜线图案填充未显示，三角形虚线显示为实线，右箭头变成矩形且无阴影，心形缺失，云形变成实线灰矩形；导出后同样丢失 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#jitword) | 常用 | 丢失 | 矩形文本框、渐变椭圆、三角形、浮动圆角矩形与虚线箭头全部不显示，只剩文本框文字；导出后这些形状丢失 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#jitword) | 常用 | 丢失 | Word 视图为一整张连续纸不分页（不降级）；柱形图与条形图都不显示，只剩说明文字；导出 DOCX 不含任何图表部件，Word 打开后图表丢失；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#jitword) | 常用 | 丢失 | 折线图与组合图都不显示，只剩说明文字；导出不含图表，Word 中图表丢失 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#jitword) | 常用 | 丢失 | 饼图与圆环图都不显示，只剩说明文字；导出不含图表，Word 中图表丢失 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#jitword) | 常用 | 丢失 | Word 视图为一整张连续纸不分页（不降级）；正文中脚注引用标记与页底脚注全部不显示；导出中脚注引用与脚注内容全部丢失（footnotes.xml 只剩分隔线）；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#jitword) | 常用 | 丢失 | 长脚注及其引用标记不显示，续排与“（转下页）”无从体现；导出中脚注全部丢失 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#jitword) | 常用 | 丢失 | 节末尾注 i、ii 与文末尾注 iii 及其引用标记都不显示；导出不含 endnotes.xml，尾注全部丢失 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#jitword) | 常用 | 丢失 | 界面：新格式正确显示，但没有任何格式修订标示与修订竖线 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#jitword) | 常用 | 丢失 | 显示待在界面中查看；导出 comments.xml 为空，4 处批注范围与引用、回复关系、已解决状态（commentsExtended.xml）全部丢失 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#jitword) | 常用 | 损坏 | Word 视图为一整张连续纸不分页（不降级）；行内分式、根式、下标正确，但线性分式 1/4 与斜分式 3/8 都显示成上下分式；导出 DOCX 的 word/document.xml 中公式文本“&”未转义，XML 不合法，原样与编辑导出 Word 都报错无法打开 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md#jitword) | 常用 | 损坏 | 无编号显示公式居中正确，但带编号的两个公式没有居中、编号紧跟公式而非右对齐，公式 (2) 的分式缩成行内尺寸；导出因“&”未转义无法打开 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#jitword) | 常用 | 损坏 | 结构正确，但分子中的嵌套分式 1/2 缩成脚本字号，三个公式行距压紧；导出因“&”未转义无法打开 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#jitword) | 常用 | 损坏 | 矩阵显示成一行“[102 − 131420]”，分段函数没有分行并把对齐符显示为字面“&amp;”“&lt;”；导出因“&”未转义无法打开 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#jitword) | 常用 | 损坏 | 积分、求和、极限、二重积分结构与上下限正确（字体替换）；导出因“&”未转义无法打开 |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md#jitword) | 常用 | 损坏 | 旧式公式对象的预览图 x²+y²=r² 没有显示，只剩前后文字（探针尚非真实 OLE 对象）；导出因“&”未转义无法打开 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#jitword) | 常用 | 丢失 | 拼音没有排在字上方，而是与基础文字排成一行（如“pīn拼yīn音”）；往返后同样展开为行内文字，ruby 结构丢失；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#jitword) | 常用 | 丢失 | 显示与 Word 一致（复选框字符略小）；导出把全部内容控件展平为普通文字，Word 中外观不变但控件丢失；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页 |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#jitword) | 常用 | 部分 | 双线、点线、波浪线、虚线与红色下划线正确，但粗线画成普通单线、点划线画成虚线、仅字下划线画成连续线；往返后所有线型都变成单线，下划线红色丢失 |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#jitword) | 常用 | 部分 | 显示正确；往返后上下标保留，位置提升与降低 3 磅丢失，回到基线 |
| [C02-04 段前段后](https://quirekit.github.io/docx-bench/probes/C02-04/index.md#jitword) | 常用 | 部分 | 磅与行单位的段前段后正确，但“不在相同样式的段落间增加间距”未生效，三段相同样式段落仍各隔 12 磅；往返后该设置丢失 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#jitword) | 常用 | 部分 | 标点挤压未生效（连续标点按全宽）、句号不悬挂行尾、关闭禁则的段落仍执行禁则、中西文与中文数字之间未自动加空；仅基本行首行尾禁则正确；往返后各段的溢出、禁则与自动加空设置丢失 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#jitword) | 常用 | 部分 | “切换属性示例”显示为加粗，Word 按切换属性取消加粗；其余覆盖正确；往返后 Word 中该处也变为加粗 |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#jitword) | 常用 | 部分 | 第二级显示 1.1/1.2/2.1、第三级显示“一.1.1”正确，但第一级“第一部分”伸进左页边距约 44 磅；往返后第三级变成“1.1.1” |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#jitword) | 常用 | 部分 | Symbol 字体圆点显示为方框缺字符，两个图片项目符号也显示为方框；Wingdings 箭头、方块、对勾与宋体●正确；往返后 Symbol 圆点恢复正常，图片项目符号变成普通圆点 |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#jitword) | 常用 | 部分 | 页眉中的嵌入图片、2×2 表格与浮动图片都不显示；往返对象位置保留，但页眉表格的单元格左右边距丢失，文字贴边 |
| [C07-02 跨页重复标题行](https://quirekit.github.io/docx-bench/probes/C07-02/index.md#jitword) | 常用 | 部分 | 连续纸不分页，标题行重复无从体现；往返续页标题行重复保留，但两行标题文字被加粗 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#jitword) | 常用 | 部分 | 单元格边距、行高与垂直对齐正确，但竖排文字、旋转 90°、旋转 270° 三格按横排显示；导出文字方向丢失，Word 中三格变为横排 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#jitword) | 常用 | 部分 | A2/A3 冲突处显示为蓝色单线而非红色双线，横条纹底纹显示为纯色；导出冲突处红色双线保留，但 25% 图案底纹与横条纹丢失为纯色 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#jitword) | 常用 | 部分 | 四周型、紧密型、穿越型图片都靠左压在正文上，文字不环绕，紧密型从右侧移到左侧，上下型图片靠左而非居中；衬于下方与浮于上方正确；导出后紧密型移到左侧、上下型靠左 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#jitword) | 常用 | 部分 | 浮动文本框不显示；链接文本框不续排，左框撑高装下全部文字，右框为空并排到下方；无边框文本框正确；导出后浮动文本框移到左侧，左框文字截断、右框为空 |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#jitword) | 常用 | 部分 | Word 视图为一整张连续纸不分页（不降级）；目录多级缩进、点状前导符与页码均显示，但前导符在页码前提前结束、页码未右对齐到版心边缘，条目行距偏大、文字为字体替换；往返后 TOC 域保留，但二三级条目缩进变小、一级条目字号变大；编辑导出“【已编辑】”只出现在首段标题末尾，其余与原样导出一致 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#jitword) | 常用 | 部分 | 图 1-1、表 2-1~2-3 编号正确；往返后 Word 中显示一致，但 STYLEREF/SEQ 题注域被固化为静态文字 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#jitword) | 常用 | 部分 | 引用的标题编号、文字、页码与题注均正确（页码为原缓存值）；往返后显示一致，但 REF/PAGEREF 域固化为静态文字、_Ref 书签丢失 |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md#jitword) | 常用 | 部分 | 超链接文字显示为粗体且下划线加粗；往返后外部链接保留，但屏幕提示丢失，“示例书签”“插入点书签”丢失，书签内部链接目标变成不存在的“____” |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#jitword) | 常用 | 部分 | 界面：修订按类型（插入绿、删除红）而非按作者着色，“实施日期另行通知”加粗显示但无格式修订标示；批注只有范围高亮 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#jitword) | 一般 | 丢失 | 单线黑框与红色双线框均未显示；导出不含字符边框 |
| [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md#jitword) | 一般 | 丢失 | 显示正确；导出时直接删除了隐藏文字内容，Word 中外观不变但隐藏文字已不存在 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#jitword) | 一般 | 丢失 | 阴影、空心、阴文、阳文均按普通文字显示；导出不含这四种效果 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#jitword) | 一般 | 丢失 | 首字下沉与悬挂都画成单独一行的大字，正文排在其下方而不是环绕；导出不含首字下沉框架，Word 中同样显示为独立大字段落 |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md#jitword) | 一般 | 丢失 | 屏幕上未显示浅黄页面背景；导出文件中 w:background 丢失 |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md#jitword) | 一般 | 丢失 | 连续纸不分页，行跨页断开与禁止断开无从体现；导出丢失 cantSplit，Word 中第 2 行被跨页拆开 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#jitword) | 一般 | 丢失 | 折线多边形、直线箭头、肘形连接线与绿色虚线曲线显示，但红色贝塞尔曲线、橙色左右箭头与灰色弧形箭头缺失；导出后这三个对象丢失 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#jitword) | 一般 | 丢失 | 渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通彩色粗体字；导出后艺术字效果丢失 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#jitword) | 一般 | 丢失 | 散点图不显示，只剩说明文字；导出不含图表，Word 中图表丢失 |
| [C10-06 计算域与 IF 域](https://quirekit.github.io/docx-bench/probes/C10-06/index.md#jitword) | 一般 | 丢失 | 嵌套 IF 域把内层域代码当成结果显示为“4 > 3 "条件成立" "条件不成立" 条件成立”，算式与表格求和结果正确；往返后同样泄漏域代码，算式、SUM、AVERAGE 域固化为静态文字 |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md#jitword) | 一般 | 丢失 | 称呼行 IF 域的代码泄漏为“«收件人»«性别» = "女" "女士" "先生" 先生：”（Word 为“«收件人»先生：”）；往返后同样泄漏，MERGEFIELD 固化为静态文字 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#jitword) | 一般 | 丢失 | 四条脚注、短分隔线与续接分隔线都不显示；导出中脚注全部丢失 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#jitword) | 一般 | 丢失 | 界面：丙段在新旧两处都按普通文字显示、没有任何移动标记，读者看到的是重复段落；两处丙段字号也大于正文 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#jitword) | 一般 | 丢失 | 带圈字符整体未显示（“缩小文字型/增大圈号型”后为空）；往返后带圈字符丢失 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#jitword) | 一般 | 丢失 | 纵横混排的“12”“05”“AB”“2026”按普通横排显示；导出不含 eastAsianLayout，往返后纵横混排丢失 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#jitword) | 一般 | 丢失 | 双行合一未生效，文字按单行显示、括号未显示；往返后双行合一丢失，变成普通文字 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#jitword) | 一般 | 丢失 | 合并字符内容未显示（“示例单位”“合并字符示例”消失）；往返后内容丢失 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md#jitword) | 一般 | 丢失 | 表格内容与表头加粗正确；导出丢失重复节内容控件，表格变为普通表格 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#jitword) | 一般 | 丢失 | 复选框型窗体域（☒/☐）与下拉型窗体域结果“乙方案”均未显示；导出不含窗体域，往返后同样缺失 |
| [C15-04 嵌入 Excel 对象](https://quirekit.github.io/docx-bench/probes/C15-04/index.md#jitword) | 一般 | 丢失 | 探针尚未含真实嵌入工作簿，但对象预览图也未显示（只留空白）；导出不含预览图，往返后丢失 |
| [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md#jitword) | 一般 | 丢失 | 页面内容一致，但界面未按只读处理：编辑命令把“【已编辑】”写入受保护的首段标题；导出丢失 documentProtection、writeProtection 与例外区域；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页 |
| [C17-03 文档属性与自定义属性](https://quirekit.github.io/docx-bench/probes/C17-03/index.md#jitword) | 一般 | 丢失 | 域结果显示正确；导出的核心属性只剩作者“Un-named”，标题、主题、关键词、类别、单位、经理与全部自定义属性丢失，域被展平为普通文字，页面上的值只是缓存结果 |
| [C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md#jitword) | 一般 | 部分 | 双删除线显示为单删除线；往返后双删除线变成单删除线 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#jitword) | 一般 | 部分 | 只显示标题行蓝底与横线：标题行文字未变白加粗，镶边行、镶边列、首列、末列与汇总行格式均未显示，单元格未居中；往返后仅标题行底色与边框保留，其余条件格式丢失 |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md#jitword) | 一般 | 部分 | 默认制表符与无分隔字符两组正确；单独设置 42 磅制表位的一组首行文字落在 63 磅，“编号后为空格”一组仍按制表符与悬挂缩进显示；往返后 42 磅自定义制表位丢失，首行文字落在约 60 磅 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#jitword) | 一般 | 部分 | 行号不显示；往返行号保留，但“取消行号”段落的设置丢失，该段 3 行也被编号计数 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#jitword) | 一般 | 部分 | 五个文本框都不按基准定位：相对页边距的框跑到 C08-02 正文上，页面、栏、段落、字符四个框压在本探针后段和 C08-06、C08-07 的内容上，两栏节显示为单栏；导出后相对页边距右下的框移到页面左上角 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#jitword) | 一般 | 部分 | 裁剪正确，但水平翻转、垂直翻转与旋转 90° 加水平翻转三图均未翻转，旋转 30° 的图越出单元格压到上方；导出后三处翻转丢失 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#jitword) | 一般 | 部分 | 嵌入组合正确，但浮动副本靠左未水平居中，箭头尖压到下方正文；导出后浮动副本仍靠左 |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md#jitword) | 一般 | 部分 | 日期、时间格式与属性域结果正确；往返后显示一致，但全部域固化为静态文字，时间域不再刷新（停留在 21:45） |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#jitword) | 一般 | 部分 | 索引条目、排序与二级条目正确，但没有点状前导符，页码紧跟条目而非右对齐；往返后 Word 中前导符与右对齐恢复，但 INDEX/XE 域固化为静态文字 |
| [C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md#jitword) | 一般 | 部分 | 界面：插入行绿色下划线、删除行红色删除线；无整行底色与修订竖线 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#jitword) | 一般 | 部分 | 文本框竖排与整节竖排均按横排显示；往返后整节竖排（tbRl）保留，文本框竖排（eaVert）丢失变成横排 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#jitword) | 一般 | 部分 | 中英文之间自动加空未生效（“Word测试2026年版本v1.2”）；导出丢失 autoSpaceDE/DN 关闭设置，往返后“关闭自动加空”一行也被加空 |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md#jitword) | 一般 | 部分 | 主题色与 Georgia/Verdana、强调色加粗正确，中文黑体/楷体为字体替换；导出主题部件相同，但正文中的主题字体与主题色引用被改为直接字体和颜色值 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#jitword) | 冷门 | 丢失 | RTL 段落按左对齐显示，句号在右端，混排行“Word 2016/120/2026”顺序错误；RTL 表格第一列在最左侧；导出丢失全部 bidi/rtl/bidiVisual，往返后段落与表格均变为从左到右；编辑导出“【已编辑】”只出现在首段标题末尾；Word 视图为不分页连续纸，切片不对应真实页 |

### 往返扣分项截图

*C01-09 着重号 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*C02-06 段落边框与底纹 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p03.webp)

*C02-07 分页控制 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p03.webp)

*C02-10 大纲级别 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p08.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p08.webp)

*C07-05 斜线表头 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p05.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p05.webp)

*C08-05 预设形状与填充线条 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p03.webp)

*C08-12 VML 旧式形状 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p07.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p07.webp)

*C09-01 柱形图与条形图 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*C09-02 折线图与组合图 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*C09-03 饼图与圆环图 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*C11-01 脚注编号格式与每页重新编号 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p01.webp)

*C11-02 跨页续排的长脚注 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p02.webp)

*C11-03 尾注位置 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p03.webp)

*C12-02 格式修订 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C12-05 批注、回复与已解决 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C13-01 行内公式 · 往返 损坏：Word 无法打开导出的文件，没有可截的页面。*

*C13-02 显示公式与公式编号 · 往返 损坏：Word 无法打开导出的文件，没有可截的页面。*

*C13-03 分式、根式、上下标 · 往返 损坏：Word 无法打开导出的文件，没有可截的页面。*

*C13-04 矩阵与分段函数 · 往返 损坏：Word 无法打开导出的文件，没有可截的页面。*

*C13-05 积分、求和与极限 · 往返 损坏：Word 无法打开导出的文件，没有可截的页面。*

*C13-06 旧式公式对象 · 往返 损坏：Word 无法打开导出的文件，没有可截的页面。*

*C14-01 拼音指南 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)

*C15-01 内容控件 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*C01-03 下划线类型 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*C01-05 上标与下标、位置提升降低 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*C02-04 段前段后 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p02.webp)

*C02-09 中文版式 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p07.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p07.webp)

*C03-05 直接格式覆盖样式 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export-edited/p02.webp)

*C04-05 正规形式编号 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*C04-06 项目符号 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C06/reopen/export/p13.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C06/reopen/export-edited/p13.webp)

*C07-02 跨页重复标题行 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p01.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p05.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p05.webp)

*C07-09 边框冲突与单元格底纹 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p06.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p06.webp)

*C08-02 环绕方式 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p01.webp)

*C08-08 文本框与链接文本框 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p05.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p05.webp)

*C10-01 目录 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*C10-02 题注 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*C10-03 交叉引用 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p01.webp)

*C10-04 超链接与书签 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p02.webp)

*C12-06 多作者 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C01-08 字符边框 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*C01-10 隐藏文字 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*C01-12 文字效果 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p03.webp)

*C02-08 首字下沉与悬挂 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p07.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p07.webp)

*C05-10 页面背景色 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export/p17.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export-edited/p17.webp)

*C07-03 行跨页断开与禁止断开 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p02.webp)

*C08-06 自由曲线与箭头 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p04.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p04.webp)

*C08-10 艺术字 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p06.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p06.webp)

*C09-04 散点图 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C09/reopen/export-edited/p01.webp)

*C10-06 计算域与 IF 域 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

*C10-07 邮件合并域 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

*C11-04 脚注分隔线与续接分隔线 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C11/reopen/export-edited/p03.webp)

*C12-03 移动修订 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C14-02 带圈字符 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C14-03 纵横混排 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C14-04 双行合一 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C14-05 合并字符 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C15-02 重复节内容控件 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*C15-03 旧式窗体域 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*C15-04 嵌入 Excel 对象 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C15/reopen/export-edited/p01.webp)

*C17-01 限制编辑与只读推荐 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

*C17-03 文档属性与自定义属性 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

*C01-04 删除线与双删除线 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C01/reopen/export-edited/p02.webp)

*C03-04 表格样式与条件格式 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export-edited/p02.webp)

*C04-07 编号后的制表符与空格 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C04/reopen/export-edited/p02.webp)

*C05-07 行号 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export/p12.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export-edited/p12.webp)

*C08-03 定位基准 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p02.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p02.webp)

*C08-04 裁剪、旋转与翻转 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p03.webp)

*C08-07 组合对象 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export/p05.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C08/reopen/export-edited/p05.webp)

*C10-05 日期与文档属性域 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p03.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p03.webp)

*C10-08 索引 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export/p04.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C10/reopen/export-edited/p04.webp)

*C12-04 表格行插入删除修订 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C12/reopen/export-edited/p01.webp)

*C14-06 竖排文字 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C14/reopen/export-edited/p01.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export-edited/p01.webp)

*C17-04 主题 · 往返 部分 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C17/reopen/export-edited/p01.webp)

*C16-01 从右到左段落与表格 · 往返 丢失 · 往返：JitWord 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开JitWord原样导出](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export/p01.webp)
- ![Word 打开JitWord编辑后导出](https://quirekit.github.io/docx-bench/img/jitword/C16/reopen/export-edited/p01.webp)

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-jitword/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-jitword/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-jitword/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/mroffice-vs-jitword/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-jitword/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-jitword/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/genoffice-vs-jitword/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/euro-office-vs-jitword/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-jitword/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/docx-editor-vs-jitword/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/officecli-vs-jitword/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/univer-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
