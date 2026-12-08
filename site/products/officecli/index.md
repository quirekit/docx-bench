# OfficeCLI 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/officecli/ · zh-CN: https://quirekit.github.io/docx-bench/products/officecli/index.md · en: https://quirekit.github.io/docx-bench/en/products/officecli/index.md

同类 · 总分第 11 名

- **测试版本**: 1.0.163（2026-12-05 至 2026-12-06 测试）
- **测试入口**: brew / npm 命令行
- **DOCX 读写**: 命令行读写，无编辑界面
- **项目地址**: [https://github.com/iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [OfficeCLI](https://quirekit.github.io/docx-bench/products/officecli/index.md) | **68.6** | 47.0 | 83.6 | 100.0 | 47.9 | 45.3 | 33.3 | 1.0.163 |

没有编辑界面，显示来自其 HTML 预览：分节、页码、脚注、分栏、图表标签错误多（显示 47.0）。命令行修改与导出稳定，往返全部保留。

结果只代表测试时的版本。OfficeCLI 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（84 项未得满分，33 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#officecli) | 常用 | 错误 | 加宽与紧缩生效，缩放 200% 与 50% 未生效，按 100% 显示 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#officecli) | 常用 | 错误 | 突出显示与灰色底纹正确，图案底纹未显示 |
| [C02-04 段前段后](https://quirekit.github.io/docx-bench/probes/C02-04/index.md#officecli) | 常用 | 错误 | 上段段后 24 磅与下段段前 12 磅未合并而是相加（间距约 52 磅，Word 约 39 磅）；段后 12 磅的段间距也偏大 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#officecli) | 常用 | 错误 | 前导符正确；左对齐与居中制表位位置右移，小数点对齐制表位未生效 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#officecli) | 常用 | 错误 | 同框三段合并正确；带段间线的三段画成三个分开的框，缩进不同的两段框线重叠 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#officecli) | 常用 | 错误 | 标点挤压扩大到所有标点；句号未悬挂到行尾外；关闭禁则段句号未落到行首；中西文、中文与数字之间未自动加空 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#officecli) | 常用 | 错误 | “切换属性示例”显示为加粗，Word 按切换属性取消加粗；“保留样式格式”中文未显示加粗 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#officecli) | 常用 | 错误 | 奇偶页分节本身落在正确奇偶页，但全文每个分节符都按奇数页处理，在各节前多插空白页（p04、p06、p11、p14 等），全文 27 页 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#officecli) | 常用 | 错误 | 分栏范围错乱：标题与说明段被排入第一栏，等宽两栏嵌在页面右侧再分栏；不等宽三栏另起一页 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#officecli) | 常用 | 缺失 | 文档网格未生效：行距收紧、字距按普通排版 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#officecli) | 常用 | 错误 | 文字水印“内部资料”出现在本节之前的所有页面上，图片水印页（p25）既无图片水印也无文字水印 |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#officecli) | 常用 | 错误 | 前言页码显示为 9、10、11 而非 I、II，正文显示“- 12 -”“- 13 -”，罗马数字与重新起始均失效 |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#officecli) | 常用 | 错误 | 嵌入图片与表格正确，但右上角浮动图片跑到页面右缘外，只露出一条 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#officecli) | 常用 | 错误 | gridBefore 被忽略：第 2、4 行左对齐到第一列，单元格整体错位 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#officecli) | 常用 | 错误 | 衬于文字下方与浮于文字上方的两张图片跑到页面顶部压住标题与第一段 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#officecli) | 常用 | 错误 | 八个形状纵向堆成一列，五角星、心形、云形显示为矩形，箭头无阴影 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#officecli) | 常用 | 错误 | 浮动文本框正确，但链接文本框不续排、文字溢出左框，无边框文本框排到说明文字同一行 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#officecli) | 常用 | 缺失 | 所有 VML 形状均未渲染，只剩其中的文字 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#officecli) | 常用 | 错误 | 组合图次坐标轴显示 0.1、0.2 等小数而非百分比且标签被裁掉，折线数据点落在类别边界而非柱子中央，图例折线显示为色块，无图表外框 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#officecli) | 常用 | 错误 | 饼图与圆环图都没有“类别：百分比”数据标签，图例文字逐字竖排换行，无图表外框 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#officecli) | 常用 | 错误 | 预览中同一组脚注重复出现十余次，编号为阿拉伯数字且不按页重新编号（第二页为 4、5）；预览共 47 页，多为空白页；往返原样保存，【已编辑】只在首段 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#officecli) | 常用 | 错误 | 长脚注没有跨页续排，在正文后整段重复显示多次，无续接分隔线和“（转下页）”，探针标题与正文被分到不同页并夹着大量空白页 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#officecli) | 常用 | 错误 | 节末尾注 i、ii 没有排在本节末尾，与尾注 iii 一起堆到文档最后 |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#officecli) | 常用 | 偏差 | 线型与红色正确，仅字下划线画成连续线；下划线在中西文交界处高低错开 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#officecli) | 常用 | 偏差 | 点式着重号画在字上方（Word 在下方），逗号式正确 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#officecli) | 常用 | 偏差 | 对齐均生效；分散对齐末行把英文拆成字母逐个撑开；单倍行距偏紧（见 C02-03）；编辑导出“【已编辑】”只出现在本探针标题末尾 |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md#officecli) | 常用 | 偏差 | 1.5 倍、2.5 倍、最小值与固定值正确；单倍行距约 13 磅，未按文档网格取 15.6 磅 |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#officecli) | 常用 | 偏差 | 缩进正确，中文加粗正确，但各级段落间多出不等的段间距；导航窗格层级无法从页面核对 |
| [C04-01 多级列表](https://quirekit.github.io/docx-bench/probes/C04-01/index.md#officecli) | 常用 | 偏差 | 1 / 1.1 / 1.1.1 编号正确，但各级缩进比 Word 小，编号后制表符显示为窄空格，文字未对齐；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#officecli) | 常用 | 偏差 | 编号格式正确，但第一级伸入左边距、各级缩进与 Word 不同，编号后为窄空格 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#officecli) | 常用 | 偏差 | 标题编号正确生成，但编号未加粗、字体不同，编号后间隔变宽 |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#officecli) | 常用 | 偏差 | 正规形式编号正确，但第一级伸入左边距、第二级编号缩进，与 Word 位置不同 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#officecli) | 常用 | 偏差 | 符号字体正确；图片项目符号约为 Word 的三倍大，所在行距变大 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#officecli) | 常用 | 偏差 | 上下右边距生效，但 1 cm 装订线未计入，正文从左 2.8 cm 起 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#officecli) | 常用 | 偏差 | 首页与非首页页眉正确，但第 2 页页脚错误显示下一节的“偶数页页脚 第 2 页”（Word 为空）；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md#officecli) | 常用 | 偏差 | 奇偶页页眉页脚交替正确，但节前多一页空白页，页码未从 1 开始（显示第 3/4/5 页） |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#officecli) | 常用 | 偏差 | 三个域都生效，但受页码不重新起始与多余空白页影响显示“第 14/15/16 页 共 20 页”，Word 为“第 3/4 页 共 14 页” |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#officecli) | 常用 | 偏差 | 边距与垂直对齐正确，但竖排文字按横排显示，旋转 270° 与 90° 方向相同，列宽也与 Word 不同 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#officecli) | 常用 | 偏差 | A2/A3 冲突处红色双线显示为细单线，25% 图案底纹未显示，横条纹显示为纯色 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#officecli) | 常用 | 偏差 | 左缩进、居中、右对齐正确；负缩进未生效，表格未伸入左页边距 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#officecli) | 常用 | 偏差 | 两张图都没有图表外框，坐标轴文字明显偏小，条形图纵轴类别名被截断（“1季度”）且图例顺序反为华北、华南、华东；往返原样保存，【已编辑】只在首段 |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#officecli) | 常用 | 偏差 | 目录前导符显示为实线而非点线，编号与标题文字之间缺空格（“1概述”），条目行距偏大；往返原样保存，【已编辑】只在首段 |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md#officecli) | 常用 | 偏差 | HTML 预览显示插入下划线、删除删除线，但插入为绿色、删除为红色（按类型而非作者着色），没有修订竖线；往返原样保存，【已编辑】只在首段 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#officecli) | 常用 | 偏差 | 字符格式修订以虚下划线标出，但段落格式修订没有任何标记，也没有修订竖线 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#officecli) | 常用 | 偏差 | 批注只以高亮和图标显示，内容需悬停才能看到，回复不成线程，已解决状态没有显示 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#officecli) | 常用 | 偏差 | 修订按类型而非作者着色（作者只在悬停提示里），批注只显示图标 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#officecli) | 常用 | 偏差 | 线性分式 1/4 与斜分式 3/8 都显示成上下分式（HTML 预览，公式为字体替换）；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#officecli) | 常用 | 偏差 | 结构正确，但三个公式之间间距明显偏大，嵌套分式 1/2 缩成脚本字号（字体替换） |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#officecli) | 常用 | 偏差 | 矩阵正确；分段函数左花括号未拉伸到两行高度，只有单行大小 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#officecli) | 常用 | 偏差 | 结构都在，但积分号与求和号未放大，积分上下限位置与 Word 不同，公式间距偏大 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#officecli) | 常用 | 偏差 | 五种控件内容都在，但格式文本中的“可含加粗”未显示加粗；复选框字符略小；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md#officecli) | 一般 | 错误 | 主题颜色正确，主题标题字体未解析，预览直接按 Times New Roman 显示 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#officecli) | 一般 | 错误 | 首字下沉正确；首字悬挂显示成正文内下沉，未伸入左页边距 |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md#officecli) | 一般 | 错误 | 编号位置与悬挂缩进均不对：制表符组编号右移、折行未与文字对齐，“无分隔字符”一组编号远离左边距 |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md#officecli) | 一般 | 缺失 | 页面未显示浅黄背景；导出保留 w:background FFF2CC |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#officecli) | 一般 | 错误 | 相对页边距的框移到页面上部，相对栏与段落的框被排进左栏，相对页面的框跑到页面左缘外被裁 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#officecli) | 一般 | 错误 | 自由曲线与连接线显示为矩形框，箭头缺失，形状纵向堆叠 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#officecli) | 一般 | 错误 | 两处组合中的嵌套组合（箭头与五角星）缺失，浮动副本下方正文排版错乱 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#officecli) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示，也未保留占位高度 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#officecli) | 一般 | 错误 | 第一行显示渐变，但拱形与波形变形未生效，后两行为普通粗体字 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#officecli) | 一般 | 错误 | 首个索引条目“表格 2, 6”被推到行右端、前面是一整行前导线；全部前导符显示为实线而非点线 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#officecli) | 一般 | 错误 | 脚注在预览中重复堆叠，第 4 条长脚注不续排，没有续接分隔线和“（转下页）” |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#officecli) | 一般 | 缺失 | 带圈字符整体未显示 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#officecli) | 一般 | 缺失 | 纵横混排未生效，按普通横排文字显示 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#officecli) | 一般 | 缺失 | 双行合一未生效，文字按单行显示、括号也未显示 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#officecli) | 一般 | 缺失 | 合并字符内容未显示 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#officecli) | 一般 | 错误 | 文本框竖排正确，但整节竖排（p07）按横排显示 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md#officecli) | 一般 | 缺失 | 只显示表头行，重复节中的三行成员（成员一至三）全部缺失；表头“姓名/职责”加粗也未显示 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#officecli) | 一般 | 偏差 | 边框在中西文交界处断成两个框，红色双线框画成单线 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#officecli) | 一般 | 偏差 | 阴影与空心生效；阴文、阳文都画成与阴影相似的浅色投影，与 Word 错位效果不同 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md#officecli) | 一般 | 偏差 | 字符样式红色、下划线与字号正确，但“强调字符样式”“基于强调字符再加下划线”与“大号加粗”中文未显示加粗；链接样式“标题 2”加粗正确 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#officecli) | 一般 | 偏差 | 条件格式均生效，标题行与首列加粗正确，但各行行高约为 Word 的两倍以上 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#officecli) | 一般 | 偏差 | 边框显示为贴着纸边的细线，粗细双线与距页边 24 磅不符；且该节前多出一页带边框的空白页 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#officecli) | 一般 | 偏差 | 行号生效，但取消行号的段也被编号，且行号与正文行未对齐 |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md#officecli) | 一般 | 偏差 | 第 2 行整行移到下页正确，但允许跨页的第 3 行也整行移到下一页，未跨页断开 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#officecli) | 一般 | 偏差 | 裁剪与旋转翻转方向正确，但旋转 30° 的图片越过表格上边框 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#officecli) | 一般 | 偏差 | 横轴刻度为 0、1.9、3.8、5.6、7.5（Word 为 0~8 整数），图例观测值显示为带线标记，无图表外框 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#officecli) | 一般 | 偏差 | 移动的丙段首尾都有标记，但按普通插入/删除样式（单下划线、单删除线、红绿色）显示，不是 Word 的移动样式 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#officecli) | 一般 | 偏差 | 选中复选框显示为较小的 ☑ 而非 ☒，未选框也偏小；文字型与下拉型结果正确 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#officecli) | 一般 | 偏差 | 中英文之间自动加空未生效（“Word测试2026年版本v1.2”） |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md#officecli) | 一般 | 偏差 | 主题色正确，但主题字体未生效：正文拉丁文为衬线体而非 Verdana，强调色行未加粗，行距偏紧 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#officecli) | 冷门 | 错误 | 画布显示为一整块蓝色“开始”矩形，其余形状、连接线与图片缺失 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#officecli) | 冷门 | 偏差 | 段落与表格方向正确，但表格单元格“1 第一列”显示为“第一列 1”，行高偏大；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C16-03 复杂文字](https://quirekit.github.io/docx-bench/probes/C16-03/index.md#officecli) | 冷门 | 偏差 | 字形组合正确，泰文按词断行；行距偏紧，天城文顶线压到上一行中文 |

### 显示扣分项截图

*C01-06 字符间距与缩放 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C01/p06.webp)

*C01-07 突出显示与字符底纹 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C01/p07.webp)

*C02-04 段前段后 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C02/p04.webp)

*C02-05 制表位 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C02/p05.webp)

*C02-06 段落边框与底纹 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C02/p06.webp)

*C02-09 中文版式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C02/p13.webp)

*C03-05 直接格式覆盖样式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C03/p05.webp)

*C05-03 分节符类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C05/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C05/p07.webp)

*C05-04 分栏 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C05/p12.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C05/p13.webp)

*C05-05 文档网格 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C05/p15.webp)

*C05-09 文字水印与图片水印 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C05/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C05/p02.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C05/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)

*C06-04 页码格式与重新起始 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C06/p09.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C06/p10.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C06/p11.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C06/p12.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![OfficeCLI p17](https://quirekit.github.io/docx-bench/img/officecli/C06/p17.webp)
- ![OfficeCLI p18](https://quirekit.github.io/docx-bench/img/officecli/C06/p18.webp)

*C07-11 不规则表格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C07/p16.webp)

*C08-02 环绕方式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C08/p02.webp)

*C08-05 预设形状与填充线条 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C08/p05.webp)

*C08-08 文本框与链接文本框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C08/p08.webp)

*C08-12 VML 旧式形状 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C08/p12.webp)

*C09-02 折线图与组合图 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C09/p02.webp)

*C09-03 饼图与圆环图 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C09/p03.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C11/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C11/p02.webp)

*C11-02 跨页续排的长脚注 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C11/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C11/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C11/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C11/p06.webp)

*C11-03 尾注位置 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![OfficeCLI p25](https://quirekit.github.io/docx-bench/img/officecli/C11/p25.webp)
- ![OfficeCLI p47](https://quirekit.github.io/docx-bench/img/officecli/C11/p47.webp)

*C01-03 下划线类型 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C01/p03.webp)

*C01-09 着重号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C01/p09.webp)

*C02-01 对齐方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C02/p01.webp)

*C02-03 行距 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C02/p03.webp)

*C02-10 大纲级别 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C02/p14.webp)

*C04-01 多级列表 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C04/p01.webp)

*C04-02 中文编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C04/p02.webp)

*C04-03 标题编号与标题样式关联 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C04/p03.webp)

*C04-05 正规形式编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C04/p05.webp)

*C04-06 项目符号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C04/p06.webp)

*C05-02 页边距与装订线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)

*C06-01 首页不同 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C06/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C06/p02.webp)

*C06-02 奇偶页不同 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C06/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C06/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C06/p05.webp)

*C06-05 第 X 页共 Y 页 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C06/p14.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C06/p15.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C06/p16.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C07/p11.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C07/p14.webp)

*C07-10 表格对齐与缩进 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C07/p15.webp)

*C09-01 柱形图与条形图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C09/p01.webp)

*C10-01 目录 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C10/p01.webp)

*C12-01 插入与删除修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C12/p01.webp)

*C12-02 格式修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C12/p02.webp)

*C12-05 批注、回复与已解决 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C12/p05.webp)

*C12-06 多作者 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C12/p06.webp)

*C13-01 行内公式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C13/p01.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C13/p03.webp)

*C13-04 矩阵与分段函数 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C13/p04.webp)

*C13-05 积分、求和与极限 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C13/p05.webp)

*C15-01 内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C15/p01.webp)

*C01-13 主题字体与主题颜色 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C01/p13.webp)

*C02-08 首字下沉与悬挂 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C02/p12.webp)

*C04-07 编号后的制表符与空格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C04/p07.webp)

*C05-10 页面背景色 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![OfficeCLI p27](https://quirekit.github.io/docx-bench/img/officecli/C05/p27.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C08/p03.webp)

*C08-06 自由曲线与箭头 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C08/p06.webp)

*C08-07 组合对象 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C08/p07.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C08/p09.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C08/p10.webp)

*C10-08 索引 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C10/p08.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![OfficeCLI p26](https://quirekit.github.io/docx-bench/img/officecli/C11/p26.webp)
- ![OfficeCLI p27](https://quirekit.github.io/docx-bench/img/officecli/C11/p27.webp)
- ![OfficeCLI p28](https://quirekit.github.io/docx-bench/img/officecli/C11/p28.webp)
- ![OfficeCLI p29](https://quirekit.github.io/docx-bench/img/officecli/C11/p29.webp)

*C14-02 带圈字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C14/p02.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C14/p03.webp)

*C14-04 双行合一 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C14/p05.webp)

*C14-06 竖排文字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C14/p06.webp)

*C15-02 重复节内容控件 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C15/p02.webp)

*C01-08 字符边框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C01/p08.webp)

*C01-12 文字效果 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C01/p12.webp)

*C03-03 字符样式与链接样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C03/p03.webp)

*C03-04 表格样式与条件格式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C03/p04.webp)

*C05-06 页面边框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C05/p16.webp)
- ![OfficeCLI p17](https://quirekit.github.io/docx-bench/img/officecli/C05/p17.webp)

*C05-07 行号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![OfficeCLI p19](https://quirekit.github.io/docx-bench/img/officecli/C05/p19.webp)

*C07-03 行跨页断开与禁止断开 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C07/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C07/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C07/p07.webp)

*C08-04 裁剪、旋转与翻转 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C08/p04.webp)

*C09-04 散点图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C09/p04.webp)

*C12-03 移动修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C12/p03.webp)

*C15-03 旧式窗体域 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C15/p03.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C16/p02.webp)

*C17-04 主题 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C17/p04.webp)

*C08-11 绘图画布 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C08/p11.webp)

*C16-01 从右到左段落与表格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C16/p01.webp)

*C16-03 复杂文字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C16/p03.webp)

## 编辑扣分项（20 项未得满分，54 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#officecli) | 常用 | 不可用 | 自家 HTML 预览不显示文档网格（显示维度为缺失），打开确认后未做修改；节上也没有每行字数、每页行数属性，只有文档级 docGrid.linePitch/charSpace；导出核对：换算为每行 28 字、每页 22 行，与原文件相同 |
| [C08-01 嵌入型图片](https://quirekit.github.io/docx-bench/probes/C08-01/index.md#officecli) | 常用 | 受损 | set picture width/height 缩放成功；set src 替换图片时删除了被另外 5 张图片共用的关系 rId4，行内小图与四周型、上下型等浮动图片全部丢图，validate 报 rId4 不存在；导出核对：第 1 张图片丢失（无图片内容） |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#officecli) | 常用 | 受损 | set picture wrap=topandbottom 改为上下型可用；set hPosition=6cm 移动图片时未去掉原有 hAlign，positionH 里同时写出 align 与 posOffset，违反架构（validate 报错），hAlign 又不能 set |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#officecli) | 常用 | 不可用 | 自家 HTML 预览不渲染 VML 形状（显示维度为缺失），打开确认后未做修改；VML 形状只能经通用路径读取，没有填充色等属性；导出核对：形状 5→5 个；新出现的填充色：无；VML 位置样式改变：无（只比较 XML） |
| [C02-04 段前段后](https://quirekit.github.io/docx-bench/probes/C02-04/index.md#officecli) | 常用 | 部分 | set 段落 spaceBefore=12pt、spaceAfter=10pt 被原有以行为单位的值覆盖不生效；没有清除 beforeLines/afterLines 的命令，只能 set spaceBeforeLines/spaceAfterLines=0，自家预览随之按段前段后 0 排 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#officecli) | 常用 | 部分 | 没有“清除格式”命令，color/size 也不能置空（color=auto 只是另写一个覆盖值）；只能改源码：raw-set 删除该段各 run 的 w:rPr 后恢复为标题 1 样式 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#officecli) | 常用 | 部分 | set /watermark text=保密资料 改好文字水印；remove /watermark 会把文字水印与图片水印一起删除，图片水印没有单独路径，只能改源码：raw-set /header[1] 删除含 w:pict 的 run |
| [C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md#officecli) | 常用 | 部分 | set 单元格 colspan=1 拆分“横向合并 2 列”（补出空单元格），set colspan=2 合并 B5 与 C5；合并时直接丢弃被并单元格的文字“C5”，Word 会保留 |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md#officecli) | 常用 | 部分 | set 各单元格 width 改列宽（tblGrid 随之同步），set 表格 layout=autofit 切换为根据内容调整；表格宽度不接受 auto，只能写 width=0，列宽仍按原值 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#officecli) | 常用 | 部分 | set 表格 align=right 只改 tblPr，各行自带的 w:jc=center 仍然生效，需逐行 set tr rowAlign=right（help 中未列为可设）才真正右对齐；set 表格 indent=1200 修改左缩进 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#officecli) | 常用 | 部分 | remove tc 删除第 2 行一个单元格可用；add --type column 只能在末尾追加列（中间插入因跨列单元格被拒），带 gridAfter 的第 2、5 行新单元格放在后空格之前，列位置错乱且宽度不一 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#officecli) | 常用 | 部分 | 有文本的矩形经 /body/textbox[6] set fill/line.style/line.color 改填充与虚线、add run 输入文字；五角星（/body/shape[1]）可改填充与线型，但无文本的形状 add 文字会写出违反架构的 w:p（validate 报错），无法在其中输入文字 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#officecli) | 常用 | 部分 | set series values= 修改扇区值（工作簿同步）；set /chart[5] labelPos=inEnd、labelfont=12:C00000 能改标签位置与字体，但 set dataLabels=category,value 只写到图表组级，被系列自带的“类别：百分比”覆盖，标签内容改不了，系列级 dataLabels 不支持 |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#officecli) | 常用 | 部分 | add paragraph style=2 新增二级标题，refresh（macOS 无 Word，走 HTML 后备）重建目录后出现新条目；但重建的目录丢失标题编号、点状前导符与页码 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#officecli) | 常用 | 部分 | add paragraph style=a3 后用 add --type field styleref/seq 拼出新题注“图 X-Y”；refresh（无 Word 走 HTML 后备）不计算 SEQ/STYLEREF，新题注显示“«1»-1”，原“图 1-1”未顺延为 1-2；导出核对：“图”题注 1→2 个，序号 [1, 1]；序号不连续或重复，后续编号未顺延 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#officecli) | 常用 | 部分 | add --type field fieldType=ref name=_Ref190000101 hyperlink=true 插入交叉引用，但结果只是占位“«_Ref190000101»”；改被引标题为“适用范围”后 refresh 不更新任何 REF 结果，原引用仍为“范围” |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#officecli) | 常用 | 部分 | set /footnote[@footnoteId=7]/p[1]/r[3] text= 修改长脚注首段文字，续排的后两段保留；直接 set 脚注 text 会清空后两段，需改 run；导出核对：长脚注 763→388 字，相似度 0.67；脚注内容被大幅改写或缩短（原有文字丢失） |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#officecli) | 常用 | 部分 | add --type endnote 在段末新增尾注；尾注位置只能 set /section[3] endnotePr.pos=sectEnd 写到节属性，Word 读取的文档级尾注位置（settings）没有对应属性，只能 raw-set |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md#officecli) | 常用 | 部分 | 旧式公式对象只作为普通 run 暴露（query ole 无结果），move 能把它移到“x²+y²=r²”之后；没有编辑对象内容的入口 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#officecli) | 常用 | 部分 | 经通用路径 set .../ruby[1]/rt[1]/r[2] text=ǐ 改拼音文字、各 rt run size=7pt 改拼音字号；拼音指南属性 rubyPr/hps 设置报成功但未写入，ruby 在 help 中不是元素；导出核对：拼音 11→11 处；新的拼音文字 ['pǐn']；新的拼音字号（半磅）无 |

### 编辑扣分项截图

*C05-05 文档网格 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-after.webp)

*C08-01 嵌入型图片 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-01-after.webp)

*C08-02 环绕方式 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-after.webp)

*C08-12 VML 旧式形状 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-after.webp)

*C02-04 段前段后 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-after.webp)

*C03-05 直接格式覆盖样式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-05-after.webp)

*C05-09 文字水印与图片水印 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-09-after.webp)

*C07-01 横向与纵向合并 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-after.webp)

*C07-07 固定列宽与根据内容调整 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-after.webp)

*C07-10 表格对齐与缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-11-after.webp)

*C08-05 预设形状与填充线条 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-05-after.webp)

*C09-03 饼图与圆环图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-after.webp)

*C10-01 目录 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-after.webp)

*C10-02 题注 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-02-after.webp)

*C10-03 交叉引用 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-03-after.webp)

*C11-02 跨页续排的长脚注 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-after.webp)

*C11-03 尾注位置 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-03-after.webp)

*C13-06 旧式公式对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-after.webp)

*C14-01 拼音指南 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-after.webp)

## 往返扣分项（0 项未得满分，117 项满分）

没有扣分项。

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-officecli/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-officecli/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-officecli/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/mroffice-vs-officecli/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-officecli/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-officecli/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/genoffice-vs-officecli/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/euro-office-vs-officecli/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-officecli/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/docx-editor-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/officecli-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/officecli-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
