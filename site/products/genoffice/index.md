# GenOffice 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/genoffice/ · zh-CN: https://quirekit.github.io/docx-bench/products/genoffice/index.md · en: https://quirekit.github.io/docx-bench/en/products/genoffice/index.md

同类 · 总分第 7 名

- **测试版本**: 0.14.96（2026-12-05 至 2026-12-06 测试）
- **测试入口**: macOS 本地版
- **DOCX 读写**: 原生 OOXML，只重写改动部分
- **项目地址**: [https://github.com/genspark-ai/genoffice](https://github.com/genspark-ai/genoffice)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) | **76.9** | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 | 0.14.96 |

往返全部保留。显示上公式（斜分式、分段函数）、组合图、预设形状填充、链接文本框有错；分页常把段首“第”字留在上一页。

结果只代表测试时的版本。GenOffice 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（52 项未得满分，66 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#genoffice) | 常用 | 错误 | 加宽 3 磅与紧缩 1 磅正确；缩放 200% 与 50% 未拉伸或压扁字形，只改变字距，50% 一行文字互相重叠；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#genoffice) | 常用 | 错误 | 左/居中/右制表位与点、短横线、下划线、中点四种前导符正确；小数点对齐制表位按右对齐显示，各数字小数点未对齐；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#genoffice) | 常用 | 错误 | 相同边框三段合并为一个框正确；段间线未显示；缩进不同的两段被合并成一个阶梯形框，Word 各自成框；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#genoffice) | 常用 | 错误 | 两栏节未平衡且右栏起点下移，左栏末两行与下方三栏节的“【三栏】第一栏宽…”文字重叠；三栏的分隔线向上伸入两栏区域；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#genoffice) | 常用 | 错误 | 八个嵌入形状每个独占一行竖排；渐变与斜线图案填充显示为纯色，三角形虚线与云形点线显示为实线，箭头阴影缺失；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#genoffice) | 常用 | 错误 | 浮动文本框正确；链接文本框不续排，第二个框挪到第一个框下方且为空；无边框文本框落到说明文字下方；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#genoffice) | 常用 | 错误 | 三个 VML 形状竖排且椭圆渐变显示为纯色；紫色虚线箭头只显示“嵌入对象”占位；浮动圆角矩形移到页面下方并与正文重叠、不环绕；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#genoffice) | 常用 | 错误 | 组合图只剩销售额柱形，增长率折线与右侧百分比次坐标轴都没有显示；折线图注册量虚线变成实线，访问量为深青色小菱形标记（应为蓝色圆点），纵轴最大值 800（Word 为 700）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#genoffice) | 常用 | 错误 | 每页重新编号生效，但脚注编号显示为阿拉伯数字 1、2、3，未用带圈数字；脚注区行距略大；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#genoffice) | 常用 | 错误 | 节末尾注 i、ii 位置正确；文末尾注 iii 画在最后一页正文上方的页边距区域（带分隔线、无衬线字体），排在正文之前而不是正文之后；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#genoffice) | 常用 | 错误 | 质能方程、行内分式、根式、下标正确；线性分式 1/4 被显示成上下叠排的竖式分式，斜分式 3/8 也显示成竖式小分式（Word 为斜杠样式）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#genoffice) | 常用 | 错误 | 方括号矩阵正确；分段函数中的对齐符 & 被当作文字显示为“x,&x≥0”“−x,&x<0”；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#genoffice) | 常用 | 偏差 | 左/中/右/单行分散均正确；两端对齐段首行未撑满到右边界（呈左对齐），且未压缩标点导致每行比 Word 少排一字；分散对齐末行把英文单词拆成字母逐个撑开；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#genoffice) | 常用 | 偏差 | 行首行尾禁则、左括号移行与中西文自动加空正确；连续标点未压缩为半宽；允许标点溢出边界未生效，句号未悬挂而是带两个字换到下一行；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#genoffice) | 常用 | 偏差 | “第 1 章 / 1.1”随标题样式生成，正文段不参与编号；但“第”与数字之间多出空隙，标题中文未加粗；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#genoffice) | 常用 | 偏差 | Symbol 圆点、Wingdings 箭头/方块/对勾与图片项目符号均显示；图片项目符号明显大于 Word 的 9 磅，宋体●比 Word 小；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#genoffice) | 常用 | 偏差 | 首页显示“首页页眉”、页脚为空，第 2 页显示“非首页页眉”；但分页落在段落中间，“第”字留在第 1 页末，第 2 页正文从“2 页：…”开始（页眉页脚淡色显示）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md#genoffice) | 常用 | 偏差 | 奇数页右对齐、偶数页左对齐的页眉页脚与页码正确；同样“第”字被留在上一页末尾，第 2 页正文缺“第”字（第 1 页为短页，页脚紧随正文）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#genoffice) | 常用 | 偏差 | 前言 I、II，正文 - 1 -、- 2 - 正确；但“前言第”“正文第”被留在上一页末尾，下一页正文从“2 页：…”开始（第 7、9 页为短页，页脚紧随正文）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#genoffice) | 常用 | 偏差 | “第 3/4 页 共 14 页；本节共 2 页”正确；但“第”字被留在第 11 页末尾，下一页正文缺“第”字；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#genoffice) | 常用 | 偏差 | 页眉 1 cm 与深蓝双线下边框位置正确（双线显示为两条细淡线）；页脚距页面底边约 2 cm，明显高于 Word 的 1 cm；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#genoffice) | 常用 | 偏差 | A2/A3 冲突取红色边框正确，但显示为单线（Word 为红色双线）；横条纹底纹显示为纯色；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#genoffice) | 常用 | 偏差 | 六种环绕均生效；紧密型与穿越型按矩形外框绕排，未沿圆形轮廓，文字与圆的间距偏大；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#genoffice) | 常用 | 偏差 | 柱形图与条形图类型、颜色、堆积方向正确；坐标轴刻度与 Word 不同（柱形图最大值 200、间隔 50，Word 为 180/20；条形图最大值 400、间隔 100，Word 为 450/50），条形更粗；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#genoffice) | 常用 | 偏差 | 饼图与圆环图扇区、颜色、起始角度和扇区内标签位置正确；数据标签分隔符为逗号“产品甲，42%”（Word 为冒号“产品甲：42%”）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#genoffice) | 常用 | 偏差 | 含长脚注引用的末行被推到下一页，长脚注整条排在 p04，没有跨页续排，也没有“（转下页）”通知和续接分隔线；p05 本节脚注 2 正确。p04 界面截图左侧被裁，结合导出页核对；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#genoffice) | 常用 | 偏差 | 界面：第一条批注与回复在批注栏成串显示；已解决的第二条批注（含回复）整条隐藏，Word 界面以已解决图标标示 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#genoffice) | 常用 | 偏差 | 分式、嵌套分式、根式、上下标结构正确；三个公式之间没有段距、挤在一起，√(x+y) 后多出空隙；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#genoffice) | 常用 | 偏差 | 积分、求和、极限、二重积分结构与上下限正确；四个公式之间没有段距、挤在一起，二重积分下标 D 位置偏下；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#genoffice) | 一般 | 错误 | 表 1 标题行、汇总行、镶边行、首列均生效（中文未加粗）；表 2 镶边列底色未显示，末列未显示为倾斜；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#genoffice) | 一般 | 缺失 | 四周深蓝色双线页面边框完全未显示；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#genoffice) | 一般 | 错误 | 行号与正文行错位：1、2 号画在页面上边距中，不编号的空档落在前一段，“本段取消行号”段反而编了 14–16 号；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#genoffice) | 一般 | 错误 | 两栏节只排成左侧一栏，相对栏居中的框掉到页面底部；相对段落与相对字符的框与正文大面积重叠；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#genoffice) | 一般 | 错误 | 各对象每个独占一行竖排；红色曲线与肘形连接线末端箭头缺失，黑色直线起点圆点变成箭头，绿色虚线曲线显示为无箭头实线；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#genoffice) | 一般 | 错误 | 嵌入型组合未在原位显示，两份组合都叠成浮动对象互相重叠，并压住“编辑要点”段落文字；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#genoffice) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#genoffice) | 一般 | 错误 | 拱形与波形变形未生效，显示为普通直排字；渐变色偏暗褐，与 Word 橙到红不同；轮廓与阴影生效；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#genoffice) | 一般 | 错误 | 双行合一的两行文字被上下拉开，分别排到正文行的上方与下方，中间留空；括号按正文字号单行显示未包住两行，四行的行距被撑大近一倍；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#genoffice) | 一般 | 缺失 | 合并字符内容未显示（“示例单位”“合并字符示例”位置为空）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#genoffice) | 一般 | 缺失 | 下拉型窗体域结果“乙方案”未显示；文字型结果正确，复选框 ☒/☐ 明显小于 Word；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#genoffice) | 一般 | 偏差 | 单线黑框正确；红色双线框画成单线；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#genoffice) | 一般 | 偏差 | 四种效果都有体现，但阴影很淡、空心的中文仍为实心，阴文与阳文都画成浅灰空心字，与 Word 的模糊立体外观不同；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#genoffice) | 一般 | 偏差 | 首字下沉与悬挂均生效；下沉段只避让 3 行（Word 第 4 行也缩进）；悬挂段前 3 行正文被推向右侧，Word 正文仍从左边距开始；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md#genoffice) | 一般 | 偏差 | 字符样式的红色、下划线与链接样式的字号均正确，但强调字符与“标题 2”链接样式的中文未加粗；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md#genoffice) | 一般 | 偏差 | 第 2 行整行移到下页、第 3 行跨页断开正确；但断开处上页无下边框、下页无上边框，且“第 3 行 第 22 行”的“第”字留在上一页；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#genoffice) | 一般 | 偏差 | 裁剪与旋转翻转方向正确；顺时针 30° 图片上移越出单元格上边框；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#genoffice) | 一般 | 偏差 | 散点未连线、拟合线正确；观测值为深色小菱形（应为蓝色圆点），拟合线带方块标记（Word 无标记），纵轴最大值 10（Word 为 12），横轴刻度间隔 2（Word 为 1）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#genoffice) | 一般 | 偏差 | 首页短分隔线正确；含第 4 条脚注引用的末行被推到下一页，第 4 条脚注整条排在 p08，未续排，续接分隔线和“（转下页）”通知未出现。p07、p08 界面截图左侧被裁，结合导出页核对；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#genoffice) | 一般 | 偏差 | 圈号形状（圆、方、三角、菱形）与字符组合正确，但圈号整体偏大：缩小文字型的圈超出正文字高，三角与菱形明显大于 Word，内部字符偏小；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#genoffice) | 一般 | 偏差 | “12”“05”“AB”“2026”已旋转，但每处旋转文字后多出约半个字宽的空白，与后面的“月”“日”“。”“件”拉开；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md#genoffice) | 一般 | 偏差 | 主题强调色、超链接色与 Georgia/Verdana 正确，但强调色行中文未加粗；正文中文未用楷体（字体替换：显示为无衬线字体）；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#genoffice) | 冷门 | 错误 | 画布浅灰底色与边框缺失，三个形状竖排堆叠，两条连接线脱离形状落在下方，画布内图片缺失；往返：未修改的文档保存时不重写，原样导出与原文件逐字节相同；局部编辑只改目标段落，Word 打开正常 |

### 显示扣分项截图

*C01-06 字符间距与缩放 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*C02-05 制表位 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C02/p05.webp)

*C02-06 段落边框与底纹 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*C05-04 分栏 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*C08-05 预设形状与填充线条 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*C08-08 文本框与链接文本框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C08/p08.webp)

*C08-12 VML 旧式形状 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*C09-02 折线图与组合图 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C11/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C11/p02.webp)

*C11-03 尾注位置 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C11/p09.webp)

*C13-01 行内公式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*C13-04 矩阵与分段函数 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*C02-01 对齐方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)

*C02-09 中文版式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)

*C04-03 标题编号与标题样式关联 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*C04-06 项目符号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*C06-01 首页不同 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C06/p02.webp)

*C06-02 奇偶页不同 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C06/p04.webp)

*C06-04 页码格式与重新起始 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C06/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C06/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C06/p10.webp)

*C06-05 第 X 页共 Y 页 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C06/p12.webp)

*C06-07 页眉边框线与距边界距离 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*C08-02 环绕方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)

*C09-01 柱形图与条形图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)

*C11-02 跨页续排的长脚注 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C11/p04.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C11/p05.webp)

*C12-05 批注、回复与已解决 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C12/p05.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C13/p03.webp)

*C13-05 积分、求和与极限 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)

*C03-04 表格样式与条件格式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

*C05-06 页面边框 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

*C05-07 行号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C05/p12.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C08/p03.webp)

*C08-06 自由曲线与箭头 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

*C08-07 组合对象 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C08/p09.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C08/p10.webp)

*C14-04 双行合一 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C14/p05.webp)

*C15-03 旧式窗体域 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C15/p03.webp)

*C01-08 字符边框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C01/p08.webp)

*C01-12 文字效果 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C01/p12.webp)

*C02-08 首字下沉与悬挂 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C02/p12.webp)

*C03-03 字符样式与链接样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C03/p03.webp)

*C07-03 行跨页断开与禁止断开 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C07/p05.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C07/p06.webp)

*C08-04 裁剪、旋转与翻转 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C08/p04.webp)

*C09-04 散点图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C09/p04.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C11/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C11/p08.webp)

*C14-02 带圈字符 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

*C14-03 纵横混排 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)

*C17-04 主题 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C17/p04.webp)

*C08-11 绘图画布 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

## 编辑扣分项（32 项未得满分，42 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#genoffice) | 常用 | 仅保留 | 图表是只读对象：单击、双击都不出现图表工具或数据编辑，右键菜单只有通用文字项，无法改数据、类型或格式；导出 chart1–7 原样保留；导出核对：数据变化的图表 无，标题变化的图表 无（只看缓存值，嵌入工作簿未核对） |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#genoffice) | 常用 | 仅保留 | 折线图与组合图同样无图表工具、无数据表编辑入口，右键无图表项；只能整体保留，导出图表部件与原文件一致；导出核对：改色的折线 无，改标记的折线 无 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#genoffice) | 常用 | 仅保留 | 饼图与圆环图无法编辑标签、扇区或内孔大小，双击只选中标题文字但不可改；导出图表部件原样保留；导出核对：值变化的系列 无，数据标签变化的系列 无 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#genoffice) | 常用 | 受损 | 矩阵和分段函数打开编辑框后 LaTeX 只剩“A”“f”，内容无法编辑；按完整 LaTeX 重写后，原矩阵/方程组未被替换，LaTeX 源码作为普通字符拼在公式前面，界面和导出都变成乱码；导出核对：矩阵元素无改动（9→9 个单元）；分段函数行数 2→None（eqArr 或矩阵写法均计） |
| [C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md#genoffice) | 常用 | 部分 | 开始 → 字体下拉：选中第一行中文改为黑体，再选中英文改为 Arial，两者分别生效；导出核对：汉字字体 宋体，英文字体 Arial（英文已改 Arial） |
| [C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md#genoffice) | 常用 | 部分 | 格式 → 段落对话框：首行缩进改为悬挂缩进、左缩进改为 1 厘米均生效；但缩进值单位锁定为厘米，无法按“2 字符”设置，只能填 0.74 厘米近似 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#genoffice) | 常用 | 部分 | 开始 → 编号 → 定义新的编号格式：可选中文数字、设起始值 2、格式“第%1、”，但只作用于当前段（另起新列表、缩进变化），同级“二、职责”未随之变为“第三、” |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#genoffice) | 常用 | 部分 | 样式窗格应用“标题 2”后段落取得标题字体，但未获得样式关联的自动编号（应为 1.3） |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#genoffice) | 常用 | 部分 | 已有列表无法修改：右键只有重新开始/继续编号、设置编号值、调整缩进；开始 → 多级列表 → 定义新的多级列表… 虽有“正规形式编号”复选框，但只能新建列表并只作用于当前段（第一级改中文数字、第二级不勾正规形式后该段显示“一.1.”，缩进改变），同列表其余项 1.2、2.1 不变；导出核对：只有 1/3 个第二级示例项关闭了正规形式 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#genoffice) | 常用 | 部分 | 开始 → 项目符号 → 定义新项目符号（有符号与图片两页）改为 ★，但只作用于当前段并改变缩进，同级“回到第一级”未随之变化 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#genoffice) | 常用 | 部分 | 布局 → 页边距 → 自定义页边距把上、左边距改为 3 厘米并只作用于本节；对话框只有上下左右与“普通/对称页边距”，没有装订线宽度与位置；导出核对：边距变化 top,left；装订线宽 567→567，位置在上=False（装订线位置未改） |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#genoffice) | 常用 | 部分 | 布局 → 分隔符 → 奇数页可在第 1 节末插入新分节符，第 2 节随之移到下一奇数页；已有“下一页”分节符没有改类型的入口（分隔符菜单只能插入，文件 → 页面设置无可见对话框） |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#genoffice) | 常用 | 部分 | 设计 → 水印：“删除水印”与“自定义水印…”都作用于整篇文档而不是本节；先删除再插入文字水印“已改水印”后，图片水印已删、文字已改，但新文字水印同时加到了原图片水印页和其他节；对话框不读取现有水印，页眉编辑状态也选不中水印对象；导出核对：文字水印 ['内部资料']→['已改水印']；图片页无图片水印，且被叠加了文字水印 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#genoffice) | 常用 | 部分 | 双击页眉可改首页页眉（导出保留“（已改）”）；页眉和页脚选项卡取消“首页不同”后界面暂时生效，但保存后首页不同恢复（导出仍有 titlePg），关闭首页不同没有保存下来；导出核对：首页页眉文字已改；首页不同仍开启 |
| [C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md#genoffice) | 常用 | 部分 | 双击页脚分别给奇数页、偶数页页脚加字，导出两者各自保留；但改完退出后该页脚在界面上不再显示，且在页眉页脚模式下切到另一页脚时输入会落到别处，需先关闭页眉页脚再双击 |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md#genoffice) | 常用 | 部分 | 双击第二节页眉 → 页眉和页脚 → 取消“链接到前一节”后可单独修改（加“【第二节已断开】”，第一节不变，导出保留）；但断开后再点“链接到前一节”不再生效，按钮保持未选中，无法恢复链接；导出核对：第二节页眉与第一节不同（断开并修改了，但没有恢复链接） |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#genoffice) | 常用 | 部分 | 双击页眉进入编辑：拖动右上角浮动图片 B 左移、双击表格单元格把“公开”改为“内部”，导出保留新位置与文字；但保存后页眉里“浮动图片锚定在本段…”一段重复出现两次，且退出页眉编辑后界面上页眉暂时不显示 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#genoffice) | 常用 | 部分 | 页眉和页脚 → 页眉顶端距离由 1 厘米改为 2 厘米，生效并导出 header=1134；页眉边框只能用开始 → 段落边框下拉按位置设置（改为上框线后原双线下边框被替换），在页眉中格式 → 边框和底纹… 对话框整体禁用，线型与颜色无法修改 |
| [C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md#genoffice) | 常用 | 部分 | 表格布局 → 拆分单元格可把 2×2 合并格拆成 4 格；合并只在整行/整列选中时可用，拖选或 Shift 点选 B5、C5 都只选中文字，合并单元格保持灰色；导出核对：横向合并 4→2 处，纵向合并格 5→3；拆开 4 处，新合并 []；已体现 拆分合并格，缺 合并两个横向单元格 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#genoffice) | 常用 | 部分 | 斜线表头单元格内可直接改字（“部门”改为“部门名称”）并保留；删除斜线没有可用入口：表格设计 → 边框 → 下对角线边框只能添加（未选单元格时加到整表每一格），选中单元格后“无框线”会清掉整张表的内框线，故未保留删除斜线的结果；导出核对：首格文字已改；左上斜线仍在，右上斜线仍在；已体现 改表头文字，缺 删除斜线 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#genoffice) | 常用 | 部分 | 表格设计 → 底纹、线宽、颜色、边框可给单元格加浅绿底纹和 3 磅红色外框（要先 表格布局 → 选择 → 选择单元格，否则外框加到整张表）；撤销一次整表外框后，原 1.5 磅表格外框变细 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#genoffice) | 常用 | 部分 | 表格 → 表格属性… → 表格对齐 把居中表格改为右对齐，生效并保留；属性对话框与功能区都没有表格左缩进的输入项，左缩进无法修改；导出核对：居中表格 jc center→right（行级 ['center']）；左缩进 840→840；已体现 改为右对齐，缺 修改左缩进 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#genoffice) | 常用 | 部分 | 图片格式 → 环绕文字 → 上下型环绕可把四周型改成上下型（图片同时被移到居中）；紧密型圆形能拖到段落中间并重排，但设为两侧环绕的图片左边留空，文字只排在右侧 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#genoffice) | 常用 | 部分 | 选中形状 → 形状格式：形状填充改绿色、形状轮廓改红色、粗细改 3 磅，双击形状可在形状内追加文字，导出均保留；轮廓只有颜色与粗细，没有虚线线型选项 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#genoffice) | 常用 | 部分 | 选中浮动文本框后形状轮廓可改红色并导出保留；单击、双击文本框内文字都无法把光标放进文本框，键入的字落到正文，文本框内文字不能编辑；导出核对：文本框 4→4 个；文字变化 0 处，边框变化 1 处 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#genoffice) | 常用 | 部分 | 选中 VML 矩形文本框 → 形状填充选黄色，界面立即变黄；保存后导出的 v:rect 仍是 fillcolor=#deebf7，修改未写回；导出核对：形状 5→5 个；新出现的填充色：无；VML 位置样式改变：无（只比较 XML） |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#genoffice) | 常用 | 部分 | 新增一段并用样式窗格设为标题 2，引用 → 更新目录后出现新条目；但原有条目的自动编号（1、1.1、1.2.1 等）全部丢失 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#genoffice) | 常用 | 部分 | 光标放在“2.1 示例表格”标题末尾 → 插入 → 题注…：标签选“表”、输入说明后插入，新题注为“表 2-1 新增题注”，后面三个题注自动改为 2-2、2-3、2-4，引用表题注的 REF 结果同步变为“表 2-4”；导出为 STYLEREF+SEQ 域，结果值正确；导出核对：“表”题注 3→4 个，序号 [21, 2, 3, 4]；序号不连续或重复，后续编号未顺延 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#genoffice) | 常用 | 部分 | 插入 → 交叉引用…可按标题文字插入 REF 域（自动给标题加 _Ref 书签），导出正确；但把被引标题“适用对象”改为“适用对象与范围”后，全选按 F9 只更新了目录，新引用仍显示旧文字，重开文件也不更新，界面无更新域入口 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#genoffice) | 常用 | 部分 | 引用 → 插入脚注 在原脚注前新增一条，后续编号顺延为 2、3、4；右键脚注 → 脚注和尾注选项 把编号格式改为 a, b, c 并应用；新脚注文字已保存但页底不显示 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#genoffice) | 常用 | 部分 | 双击跨页长脚注弹出“编辑脚注”纯文本框，在开头加“【已改】”后确定；导出 footnotes.xml 已写入且三段结构保留，但界面上的脚注不刷新，要重新打开文件才显示新文字；脚注只能按纯文本改，不能改格式 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#genoffice) | 常用 | 部分 | 复选框单击可勾选，导出 w14:checked=1；纯文本控件里可以输入文字，但导出后该 w:sdt 消失，只剩普通文字；下拉列表和日期控件显示为普通文字，单击、右键都没有选项列表或日期选择器；导出核对：已体现 1/4：复选框；导出缺陷：纯文本 |

### 编辑扣分项截图

*C09-01 柱形图与条形图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)

*C09-02 折线图与组合图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)

*C13-04 矩阵与分段函数 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

*C01-01 中西文分设字体 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

*C02-02 缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)

*C04-02 中文编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

*C04-03 标题编号与标题样式关联 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

*C04-05 正规形式编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

*C04-06 项目符号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

*C05-02 页边距与装订线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-after.webp)

*C05-03 分节符类型 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-after.webp)

*C05-09 文字水印与图片水印 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-after.webp)

*C06-01 首页不同 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

*C06-02 奇偶页不同 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

*C06-03 链接到前一节与断开 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-after.webp)

*C06-07 页眉边框线与距边界距离 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-after.webp)

*C07-01 横向与纵向合并 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

*C07-05 斜线表头 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-after.webp)

*C07-09 边框冲突与单元格底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

*C07-10 表格对齐与缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-after.webp)

*C08-02 环绕方式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-after.webp)

*C08-05 预设形状与填充线条 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

*C08-08 文本框与链接文本框 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-after.webp)

*C08-12 VML 旧式形状 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

*C10-01 目录 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

*C10-02 题注 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-after.webp)

*C10-03 交叉引用 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-after.webp)

*C11-01 脚注编号格式与每页重新编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-after.webp)

*C11-02 跨页续排的长脚注 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

*C15-01 内容控件 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-after.webp)

## 往返扣分项（0 项未得满分，121 项满分）

没有扣分项。

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-genoffice/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-genoffice/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-genoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/mroffice-vs-genoffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-genoffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/euro-office-vs-genoffice/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-genoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/genoffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/genoffice-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/genoffice-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/genoffice-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
