# Univer 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/univer/ · zh-CN: https://quirekit.github.io/docx-bench/products/univer/index.md · en: https://quirekit.github.io/docx-bench/en/products/univer/index.md

同类 · 总分第 12 名

- **测试版本**: 1.6.3（2026-12-05 至 2026-12-06 测试）
- **测试入口**: office.univer.ai
- **DOCX 读写**: Pro 包 + 转换后端
- **项目地址**: [https://docs.univer.ai/guides/docs/features/import-export](https://docs.univer.ai/guides/docs/features/import-export)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Univer](https://quirekit.github.io/docx-bench/products/univer/index.md) | **53.0** | 53.7 | 38.4 | 73.1 | 57.1 | 46.5 | 16.7 | 1.6.3 |

图表、公式、项目符号、文档网格（一行一字、1 页扩成约 24 页）问题多；往返丢失 39 项。

结果只代表测试时的版本。Univer 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（67 项未得满分，49 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#univer) | 常用 | 错误 | 仅字下划线画成连续线，红色下划线显示为黑色；往返后下划线颜色丢失变为黑色 |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#univer) | 常用 | 错误 | 上下标正确，提升 3 磅与降低 3 磅未生效，按基线显示；往返后位置提升降低丢失 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#univer) | 常用 | 错误 | 突出显示与灰色底纹正确，图案底纹未显示（往返中仍保留） |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#univer) | 常用 | 缺失 | 两种着重号均未显示；往返后着重号丢失 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#univer) | 常用 | 错误 | 分散对齐未生效：末行与单行短段落按左对齐显示；往返后分散对齐丢失变为左对齐；编辑导出“【已编辑】”只出现在本探针标题末尾 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#univer) | 常用 | 错误 | 左/居中/右对齐与前导符正确，小数点对齐制表位未生效，数字按左对齐排；往返后小数点对齐变为左对齐 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#univer) | 常用 | 错误 | 灰色与浅蓝底纹未显示；段间线一组正确；缩进不同的两段被合并成一个不规则框（往返中正确） |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#univer) | 常用 | 错误 | 标点挤压与句号悬挂正确；关闭标点溢出、关闭禁则两段仍按默认排，左括号留在行尾，关闭自动调整的段仍加空；往返后标点挤压、关闭禁则与关闭自动加空三处设置丢失 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#univer) | 常用 | 错误 | “切换属性示例”显示为加粗，Word 按切换属性取消加粗；“保留样式格式”与“标题 1 + 直接格式”中文未显示加粗；往返后 Word 中该处也变为加粗 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#univer) | 常用 | 错误 | 第五级 ①② 显示为普通数字 1、2；第一级“一、”后多出制表间隔 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#univer) | 常用 | 错误 | Symbol 字体圆点与两个图片项目符号显示为方框；第五级宋体●变成小圆点；Wingdings 箭头、方块、对勾正确 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#univer) | 常用 | 错误 | 文档网格按每行一字排版，标题与正文竖成一列，网格页从 1 页扩成约 24 页 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#univer) | 常用 | 错误 | 文字水印“内部资料”变成标题旁不旋转的大字压住标题，图片水印移到页面左上角、未冲蚀并压住正文 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#univer) | 常用 | 缺失 | 左上斜线与末行反斜线都未显示；导出后斜线丢失 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#univer) | 常用 | 错误 | 斜线图案填充显示为深青纯色，三角形虚线显示为实线，星形双线显示为粗单线，箭头阴影缺失；导出后图案、虚线与阴影丢失 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#univer) | 常用 | 错误 | 浮动文本框越出版心到页面右缘，链接文本框不续排、文字溢出左框，无边框文本框压在正文上；导出后浮动文本框越出版心 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#univer) | 常用 | 错误 | 只显示椭圆，矩形文本框与三角形缺失，矩形框文字压在标题上，圆角矩形无填充边框，虚线箭头缺失；导出后这些形状丢失 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#univer) | 常用 | 错误 | 脚注编号显示为阿拉伯数字 1、2、3（应为带圈数字①②③），每页重新编号正确；共 7 页（Word 9 页）；往返与原文件一致，【已编辑】只在首段 |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md#univer) | 常用 | 缺失 | 界面不显示任何修订标记：删除内容消失、插入内容成为普通文字，整段删除段落不见，相当于修订被直接接受 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#univer) | 常用 | 缺失 | 界面：多作者修订全部不标示（删除内容消失、插入成普通文字），只剩批注范围下划线 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#univer) | 常用 | 错误 | 矩阵正确；分段函数退化为纯文本“fx=x, &x≥0−x, &x<0”，对齐符 & 作为字面字符显示；往返后分段函数同样变成纯文本 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#univer) | 常用 | 错误 | 定积分与二重积分退化为纯文本“01x2dx=13”“Dfx, ydxdy”，lim 的下限放在右下角；往返后积分同样变成纯文本 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#univer) | 常用 | 错误 | 拼音没有排在字上方，而是与基础文字一起缩成小字号排成一行（如“pīn 拼 yīn 音”）；往返后同样展开成行内小字，拼音指南丢失；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C02-04 段前段后](https://quirekit.github.io/docx-bench/probes/C02-04/index.md#univer) | 常用 | 偏差 | 以磅为单位的段间距与合并正确；以行为单位的段前 1 行、段后 0.5 行比 Word 小约 3～4 磅 |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#univer) | 常用 | 偏差 | 大纲级别段落缩进正确，但段落中文未显示加粗（仅数字加粗）；导航窗格层级无法从页面核对 |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md#univer) | 常用 | 偏差 | 继承与覆盖基本正确（层级 2 楷体加粗显示正确）；但“一级标题（标题 1）”与派生标题中文未显示加粗（与同页、同字号常规字粗细相当，仅数字加粗）；字体替换：楷体回退为黑体类；派生标题行距比 Word 大；编辑导出“【已编辑】”只出现在本探针标题末尾 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#univer) | 常用 | 偏差 | 两栏、不等宽三栏栏宽与栏中分栏符正确，但两组分栏的栏间分隔线均未显示 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#univer) | 常用 | 偏差 | 边距与垂直对齐正确、竖排文字正确，但旋转 90°、270° 两格按横排显示 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#univer) | 常用 | 偏差 | A2/A3 冲突处红色双线显示为细单线，25% 图案底纹未显示，横条纹显示为纯色；导出后冲突处变为蓝线、图案底纹与条纹丢失 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#univer) | 常用 | 偏差 | 柱形图与条形图数据、颜色、坐标轴均正确，但两张图都没有图表外框，图例字号偏大；往返与原文件一致，【已编辑】只在首段 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#univer) | 常用 | 偏差 | 注册量虚线显示为实线，组合图左轴刻度间隔变为 10、标签挤成一团，无图表外框；往返后注册量虚线变实线、组合图坐标轴标题与刻度重叠 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#univer) | 常用 | 偏差 | 数据标签变为“产品甲：(42%)”带括号的彩色文字并全部放到扇区外，无图表外框；往返后标签变为两行“类别/百分比”并移到扇区外、字号变大 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#univer) | 常用 | 偏差 | 界面：红色斜体、居中缩进显示，但“这几个字改为加粗”未加粗，且没有任何格式修订标示与修订竖线 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#univer) | 常用 | 偏差 | 行内分式未缩小、撑大行距，线性分式 1/4 与斜分式 3/8 都显示成上下分式；往返后两者同样变成上下分式；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md#univer) | 常用 | 偏差 | 公式 (2) 的分式按显示尺寸放大，比 Word 高出一截 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#univer) | 常用 | 偏差 | 分子中的嵌套分式 1/2 缩成脚本字号，三个公式行距压紧 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#univer) | 常用 | 偏差 | 五种控件内容都在；格式文本中的“可含加粗”未显示加粗，复选框字符偏小；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#univer) | 一般 | 错误 | 字符边框画成逐字小框且错位，红色双线框大部分画成黑色单线；往返后两处字符边框都丢失 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#univer) | 一般 | 缺失 | 阴影、空心、阴文、阳文均未显示；往返后四种效果都丢失 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#univer) | 一般 | 错误 | 首字下沉与悬挂都显示成单独一行的大字，正文排在其下；往返后下沉字略小、位置偏上 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#univer) | 一般 | 缺失 | 行号未显示；导出后 Word 中行号丢失 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#univer) | 一般 | 缺失 | 垂直居中页与底端对齐页的内容都停在页面顶部；导出后 Word 中两页都变成顶端对齐 |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md#univer) | 一般 | 缺失 | 可见的页面区域均为白色，未显示浅黄背景；导出保留 w:background FFF2CC |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#univer) | 一般 | 错误 | 相对页边距的框跑到页面右上角，栏与字符定位的框不按锚点位置放置、字符框掉到段后，两栏排版也未按栏放置；导出后各框位置偏移 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#univer) | 一般 | 错误 | 所有箭头头部缺失，绿色虚线曲线显示为实线且方向不同；导出后箭头与虚线丢失 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#univer) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#univer) | 一般 | 错误 | 渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通彩色粗体字；导出后艺术字效果丢失 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#univer) | 一般 | 缺失 | 界面：丙段只在新位置以普通文字出现，原位置与移动标记都不显示，修订被直接接受 |
| [C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md#univer) | 一般 | 错误 | 界面：插入行按普通文字显示，删除行内容消失只剩一条空行，修订标记全无 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#univer) | 一般 | 缺失 | 带圈字符整体未显示；往返后圈号仍在，但“优”“急”“秘”与圈号的相对位置略有下移 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#univer) | 一般 | 缺失 | 纵横混排的“12”“05”“AB”“2026”按普通横排显示；往返后纵横混排丢失 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#univer) | 一般 | 缺失 | 双行合一未生效，文字按单行显示、括号也未显示；往返后双行合一丢失，变成普通文字 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#univer) | 一般 | 缺失 | 合并字符内容未显示（“示例单位”“合并字符示例”消失）；导出后 Word 中仍正确 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#univer) | 一般 | 缺失 | 文本框竖排与整节竖排（p07）均按横排显示；往返后两处竖排都变成横排 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#univer) | 一般 | 缺失 | 复选框型窗体域（☒/☐）与下拉型窗体域结果“乙方案”均未显示 |
| [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md#univer) | 一般 | 缺失 | 页面内容一致，例外区域以蓝色下划线标出（视为界面标记），但界面未按只读处理；导出保留保护、只读推荐与例外区域；编辑时未受只读保护限制，“【已编辑】”写入并只出现在首段标题末尾 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md#univer) | 一般 | 偏差 | 字符样式红色、下划线与字号正确，但“强调字符样式”“基于强调字符再加下划线”与“大号加粗”中文未显示加粗 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#univer) | 一般 | 偏差 | 条件格式基本生效，但标题行与首列中文未加粗，首列在镶边行上没有底色；往返后首列镶边底色丢失 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#univer) | 一般 | 偏差 | 裁剪、旋转与翻转方向正确，但旋转 30° 的图片按外接框撑高单元格；编辑导出中“90°”的“°”字体被改变 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#univer) | 一般 | 偏差 | 纵轴最大值 10（Word 为 12）、横轴间隔 2，图例拟合线带圆点标记；往返后观测值圆点加了深色描边 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md#univer) | 一般 | 偏差 | 重复节表格内容正确，但表头“姓名/职责”加粗未显示 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#univer) | 一般 | 偏差 | “关闭自动加空”一行仍加了中英文空隙；往返后该行也被加空 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md#univer) | 一般 | 偏差 | 手动换行前的一行被两端拉伸（doNotExpandShiftReturn 未生效）；行尾空格下划线与表格行高正确；导出兼容设置完整保留 |
| [C17-03 文档属性与自定义属性](https://quirekit.github.io/docx-bench/probes/C17-03/index.md#univer) | 一般 | 偏差 | “已审核”行的值“是”下沉并被单元格下边框截断；导出丢失作者（dc:creator 置空）与经理（Manager）属性，自定义属性与单位保留，页面上的值只是缓存结果 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#univer) | 冷门 | 错误 | RTL 段落按左对齐显示，希伯来文与混排行的词序错乱；RTL 表格第一列在最左侧；往返后段落正确，但表格从右到左失效、第一列移到最左侧；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C16-03 复杂文字](https://quirekit.github.io/docx-bench/probes/C16-03/index.md#univer) | 冷门 | 错误 | 天城文与泰文字形正确，但泰文长句不换行，超出页面右边界被截断 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#univer) | 冷门 | 偏差 | 画布、底色、形状与图片正确，但两条连接线缺少箭头；导出后箭头丢失 |

### 显示扣分项截图

*C01-03 下划线类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C01/p03.webp)

*C01-05 上标与下标、位置提升降低 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C01/p05.webp)

*C01-07 突出显示与字符底纹 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C01/p07.webp)

*C01-09 着重号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C01/p09.webp)

*C02-01 对齐方式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C02/p01.webp)

*C02-05 制表位 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C02/p05.webp)

*C02-06 段落边框与底纹 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C02/p06.webp)

*C02-09 中文版式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C02/p13.webp)

*C03-05 直接格式覆盖样式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C03/p05.webp)

*C04-02 中文编号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C04/p02.webp)

*C04-06 项目符号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C04/p06.webp)

*C05-05 文档网格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C05/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C05/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C05/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C05/p13.webp)

*C05-09 文字水印与图片水印 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)
- ![Univer p38](https://quirekit.github.io/docx-bench/img/univer/C05/p38.webp)

*C07-05 斜线表头 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C07/p08.webp)

*C08-05 预设形状与填充线条 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C08/p06.webp)

*C08-08 文本框与链接文本框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C08/p09.webp)

*C08-12 VML 旧式形状 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C08/p13.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C11/p01.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C11/p02.webp)

*C12-01 插入与删除修订 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C12/p01.webp)

*C12-06 多作者 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C12/p06.webp)

*C13-04 矩阵与分段函数 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C13/p04.webp)

*C13-05 积分、求和与极限 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C13/p05.webp)

*C14-01 拼音指南 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C14/p01.webp)

*C02-04 段前段后 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C02/p04.webp)

*C02-10 大纲级别 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C02/p14.webp)

*C03-01 样式继承链 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C03/p01.webp)

*C05-04 分栏 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C05/p09.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C07/p09.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C07/p12.webp)

*C09-01 柱形图与条形图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C09/p01.webp)

*C09-02 折线图与组合图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C09/p02.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C09/p03.webp)

*C12-02 格式修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C12/p02.webp)

*C13-01 行内公式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C13/p01.webp)

*C13-02 显示公式与公式编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C13/p02.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C13/p03.webp)

*C15-01 内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C15/p01.webp)

*C01-08 字符边框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C01/p08.webp)

*C01-12 文字效果 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C01/p12.webp)

*C02-08 首字下沉与悬挂 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C02/p12.webp)

*C05-07 行号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)

*C05-08 页面垂直对齐 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)

*C05-10 页面背景色 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![Univer p35](https://quirekit.github.io/docx-bench/img/univer/C05/p35.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)
- ![Univer p38](https://quirekit.github.io/docx-bench/img/univer/C05/p38.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C08/p03.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C08/p04.webp)

*C08-06 自由曲线与箭头 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C08/p07.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C08/p10.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C08/p11.webp)

*C12-03 移动修订 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C12/p03.webp)

*C12-04 表格行插入删除修订 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C12/p04.webp)

*C14-02 带圈字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C14/p02.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C14/p03.webp)

*C14-04 双行合一 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C14/p05.webp)

*C14-06 竖排文字 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C14/p06.webp)

*C15-03 旧式窗体域 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C15/p03.webp)

*C17-01 限制编辑与只读推荐 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C17/p01.webp)

*C03-03 字符样式与链接样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C03/p03.webp)

*C03-04 表格样式与条件格式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C03/p04.webp)

*C08-04 裁剪、旋转与翻转 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C08/p05.webp)

*C09-04 散点图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C09/p04.webp)

*C15-02 重复节内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C15/p02.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C16/p02.webp)

*C17-02 兼容模式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C17/p02.webp)

*C17-03 文档属性与自定义属性 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C17/p03.webp)

*C16-01 从右到左段落与表格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C16/p01.webp)

*C16-03 复杂文字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C16/p03.webp)

*C08-11 绘图画布 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C08/p12.webp)

## 编辑扣分项（60 项未得满分，14 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#univer) | 常用 | 仅保留 | 波浪线等下划线类型能显示并在旁边输入后保留，但开始选项卡只有下划线开关，菜单、右键与面板均无下划线线型入口，无法改线型；导出核对：仍为 single，无颜色 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#univer) | 常用 | 仅保留 | 字符间距与缩放能显示并原样导出，但开始选项卡、右键与段落设置均无字符间距、缩放或位置入口，无法修改；导出核对：加宽行间距 ['60']（要 -20），缩放行 ['200']（要 150） |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#univer) | 常用 | 不可用 | 着重号不显示，开始选项卡、右键与段落把手菜单也无着重号入口；导出核对：没有新增或改类型的着重号 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#univer) | 常用 | 不可用 | 分散对齐被显示成两端对齐，开始选项卡只有左/中/右/两端四种对齐、无分散对齐入口，导出也丢掉了对齐值；导出核对：居中段的对齐为 center，不是分散对齐 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#univer) | 常用 | 仅保留 | 制表位排版能保留，但段落设置只有对齐、缩进、间距、行距，无制表位入口，标尺也不显示；导出核对：新增制表位 无；删除制表位 无 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#univer) | 常用 | 仅保留 | 段落边框与底纹能保留，但段落设置无边框底纹，段落把手菜单 Colors 只有文字颜色与文字背景色；导出核对：边框线型未改，颜色未改，底纹色未改 |
| [C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md#univer) | 常用 | 仅保留 | 分页控制属性能保留，但段落设置无与下段同页、段中不分页、段前分页开关；Insert → Breaks 也没有分页符；导出核对：与下段同页切换 0 处，段中不分页切换 0 处，新增段前分页 0 处 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#univer) | 常用 | 不可用 | 关闭孤行控制、与下段同页等分页开关的段落与默认段落显示相同，Paragraph Settings、右键与菜单均无分页控制入口；导出核对：标点挤压未变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 0）；中西文自动加空有切换 0 处（关→开仅在显式写出属性时计）（另有 2 处关→开但属性被省略，可能是导出丢了属性，不计） |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#univer) | 常用 | 仅保留 | 大纲级别能保留，但段落设置无大纲级别，Heading 下拉只能套用标题样式，界面无导航窗格；导出核对：原 2 级段落的大纲级别仍为 [1, 1] |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md#univer) | 常用 | 仅保留 | 开始选项卡 Heading 下拉只能套用 Normal/Title/Heading 1–5，菜单、右键与面板均无新建或修改样式定义的入口；导出核对：标题1/继承层级各组的生效字体都未变 |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md#univer) | 常用 | 仅保留 | 样式可显示并能套用，但没有修改样式（字体、段落、基于）的对话框，样式定义无法编辑；导出核对：正文样式字号 21→21，段后 无→0；示例段实际字号 21，段后 0 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#univer) | 常用 | 仅保留 | 中文编号能显示，但开始选项卡编号下拉只有 6 个西文预设，无“第一、”格式和起始值设置，右键也无编号选项；导出核对：一级编号 chineseCounting “%1、”，起始值 1 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#univer) | 常用 | 受损 | 正文段落套用 Heading 2 只得到标题间距，没有编号和标题字体，且前面的“1.2 目标”被重新编成“1.1”；导出核对：该段标题级别 2，编号 无（套了标题样式但没有编号） |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#univer) | 常用 | 仅保留 | 编号能显示并保留，但编号下拉只有预设，右键也无“正规形式编号”或多级列表定义入口；导出核对：第二级仍为正规形式（isLgl） |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#univer) | 常用 | 不可用 | 文档网格节被排成每行一字，节设置只有栏、页面尺寸、方向、边距与起始页码，无每行字数、每页行数；导出核对：换算为每行 28 字、每页 22 行，与原文件相同 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#univer) | 常用 | 不可用 | 双击页眉后文字水印只能当图片选中，浮动工具栏无改文字入口；图片水印选中按 Delete 后仍在，导出也还在；导出丢失了文字水印；导出核对：文字水印 ['内部资料']→[]；图片页仍有图片水印 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#univer) | 常用 | 不可用 | 斜线表头的斜线不显示，表格选项卡与右键均无斜线或对角线边框入口；导出核对：首格文字未改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#univer) | 常用 | 仅保留 | 单元格边距、垂直对齐与文字方向能保留，但表格选项卡只有底纹、边框、插删、合并、分布、表格对齐、排序等，无对应入口；导出核对：变化的单元格数：边距 0，垂直对齐 0，文字方向 0 |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md#univer) | 常用 | 仅保留 | 固定列宽能显示，但拖动列边框未改变列宽，表格选项卡只有平均分布与列类型，无“根据内容调整”或列宽数值入口；导出核对：列宽 [1200, 3000, 4826]→[1200, 3000, 4826]；布局 fixed→fixed |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#univer) | 常用 | 仅保留 | 能新增 Heading 2 段落，但目录不随之更新，菜单与右键均无更新目录入口；导出核对：全文标题 6→7 个，新标题 ['1.3 新增标题']；目录中出现 无；目录没有新增条目 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#univer) | 常用 | 仅保留 | 题注能显示并保留，但 Insert 选项卡与右键均无插入题注入口，编号是静态文字；导出核对：题注数 4→4，没有新题注 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#univer) | 常用 | 仅保留 | 交叉引用文字能保留，但 Insert 选项卡与右键均无交叉引用或更新域入口；导出核对：引用域 7→7 个；标题被改的书签 0 个，其文字型引用已更新 0 个、仍是旧结果 0 个 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#univer) | 常用 | 不可用 | 脚注编号显示为 1、2、3 而非 ①②③，插入菜单与右键均无插入或编辑脚注的入口；导出核对：脚注引用 5→5；编号格式 decimalEnclosedCircleChinese→decimalEnclosedCircleChinese |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#univer) | 常用 | 仅保留 | 尾注能显示并保留，但 Insert 选项卡与右键均无插入尾注或尾注位置设置入口；导出核对：尾注引用 2→2；位置 sectEnd→sectEnd |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md#univer) | 常用 | 不可用 | 修订内容不显示修订标记，界面无审阅选项卡、无接受或拒绝修订入口；导出核对：已接受的插入 ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落']，已拒绝（恢复）的删除 无；剩余修订 0 处 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#univer) | 常用 | 不可用 | 格式修订被直接接受，不显示修订标记，界面也无审阅选项卡；导出核对：字符格式修订剩余 0 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '已接受'}；其余字符格式修订也已消失（被一并接受或导出丢失） |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#univer) | 常用 | 不可用 | 批注只显示锚点下划线，不显示批注卡片，界面无回复、解决或新建批注入口；导出核对：新增回复 0 条；新标为已解决的批注 0 条 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#univer) | 常用 | 不可用 | 多作者修订不显示，无作者区分，也无按作者接受或拒绝的入口；导出核对：修订作者 {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {}；已清空 ['审阅者甲', '审阅者乙', '审阅者丙', '审阅者丁']，部分减少 无，未动 无；清空了不止一位作者的修订（像是全部接受） |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#univer) | 常用 | 不可用 | 积分等大型运算符公式显示为纯文本，点击不弹出公式编辑框；导出核对：n 元运算符 3→1 个；新的上下限 无 |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md#univer) | 常用 | 不可用 | 旧式公式对象被当作图片，只能选中拖动，双击只打开图片预览，导出成普通图片，OLE 对象丢失 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#univer) | 常用 | 不可用 | 拼音与基础文字被展开成同一行小字，界面无拼音指南入口；导出核对：导出里没有任何拼音（原 11 处），拼音丢失 |
| [C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md#univer) | 常用 | 部分 | 开始选项卡字体框分别改中文与英文字体，英文改 Arial 成功，但字体列表只有系统字体、无“黑体”，输入黑体只匹配到“冬青黑体简体中文”，中文字体无法改成目标字体 |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#univer) | 常用 | 部分 | 开始选项卡上标/下标按钮把上标改为下标成功，但字符提升/降低位置既不显示也无入口；导出核对：上标 1→0、下标 1→2；新增提升 3 磅的文字：无 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#univer) | 常用 | 部分 | 开始选项卡“文本背景色”把黄色改为绿色并给文字加灰底，显示正确但导出写成 shd 底纹而非 highlight 突出显示；导出核对：黄色行示例已变绿色；新增字符底纹的文字：无 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#univer) | 常用 | 部分 | 开始选项卡“清除格式”能去掉直接格式，但同时把 Heading 1 样式一并清除并改成 Normal 直接格式，无法只清直接格式保留样式 |
| [C04-04 继续编号与重新开始](https://quirekit.github.io/docx-bench/probes/C04-04/index.md#univer) | 常用 | 部分 | 无“重新开始于 1”入口，只能对两项重新套用编号预设使其从 1 开始，同时缩进发生变化 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#univer) | 常用 | 部分 | 编号下拉的项目符号预设可把符号改成 ❖，但原 Symbol 字体与图片项目符号显示为方块，无自定义符号或图片符号入口；导出核对：各层项目符号的字符、字体和图片设置都与原文一致 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#univer) | 常用 | 部分 | 右键 Section Settings 把上边距改 120px、左边距改 113.4px 后版心随之变化，但面板无装订线设置；导出核对：边距变化 top,left；装订线宽 567→0，位置在上=False（装订线位置未改） |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#univer) | 常用 | 部分 | 右键 Section Settings 的 Section start 可把分节类型改为 Continuous，但插入菜单与右键均无插入分节符的入口 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#univer) | 常用 | 部分 | 右键 Section Settings 把两栏改 3 栏、Insert → Breaks → Column Break 插入分栏符，但导出仍是 2 栏且无新增分栏符；分隔线下拉无可选项，导出还丢了原有分隔线；导出核对：栏数 2→2，分隔线 True→False，分栏符 1→2；已体现 分栏符 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#univer) | 常用 | 部分 | 双击页眉进入编辑，首页页眉追加“（已改）”成功，但在页眉页脚选项卡取消 Different first page 后首页页眉变为空白而非显示默认页眉 |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md#univer) | 常用 | 部分 | Header & Footer 选项卡取消 Link to previous 后在第二节页眉输入文字再重新勾选，显示与导出均保留改动；导出核对：链接已恢复，但改动残留在 第1节header.even、第2节header.even |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#univer) | 常用 | 部分 | 右键 Section Settings 把起始页码改为 3 生效，但页眉页脚选项卡的 Page number 下拉只有当前页/总页数/更新域，无页码格式；导出核对：前言节格式 upperRoman→upperRoman，起始页码 [1, 1]→[3, 1] |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#univer) | 常用 | 部分 | 页眉页脚选项卡 Page number 可插入 Current page 并显示 3，但插入域后继续输入和插入 Total pages 落到错误位置，结果为“第 3 页 页 共 14”；导出核对：“第 X 页 共 Y 页”2→2 处，PAGE 域 2→3，NUMPAGES 域 2→3；新增了域但没有组成完整的“第 X 页 共 Y 页” |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#univer) | 常用 | 部分 | 页眉表格“公开”格输入“（改）”显示与导出均生效，但页眉中的右上浮动图片拖不动，导出位置不变；导出核对：浮动图片位置未变；表格单元格文字已改 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#univer) | 常用 | 部分 | Header & Footer 选项卡 Header top margin 37.8 改 50，导出 header=750；页眉页脚选项卡与段落设置都没有边框入口，页眉下边框线改不了；导出核对：页眉边框 未变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→750 |
| [C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md#univer) | 常用 | 部分 | 表格选项卡 Merge cells 合并 B5、C5 成功，但对 2×2 合并格点 Unmerge cells 无效，合并格仍保留；导出核对：横向合并 4→5 处，纵向合并格 5→5；拆开 0 处，新合并 [(4, 1, 2)]；已体现 合并两个横向单元格，缺 拆分合并格 |
| [C07-02 跨页重复标题行](https://quirekit.github.io/docx-bench/probes/C07-02/index.md#univer) | 常用 | 部分 | 右键 Insert → Insert row below 在标题行下插入新行，表格选项卡 Pin header up to this row 设置重复标题行，导出带 tblHeader；导出核对：行数 74→75；标题行重复的行数 2→75；几乎所有行都被标成标题行，重复标题行设置异常 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#univer) | 常用 | 部分 | 表格选项卡底纹把“纯色底纹”格改成蓝色生效，但边框颜色、Dashed 1.5pt 与外框设置未作用到表格，导出边框未变 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#univer) | 常用 | 部分 | 表格选项卡 Table alignment 把居中表格改 Align Right，导出 jc=right；无表格左缩进或环绕定位入口；导出核对：居中表格 jc center→right（行级 无）；左缩进 840→840；已体现 改为右对齐，缺 修改左缩进 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#univer) | 常用 | 部分 | 表格选项卡 Insert column right 插入一列，导出 7 列；Delete 菜单只有删行、删列、删表，无删除单元格；导出核对：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格 |
| [C08-01 嵌入型图片](https://quirekit.github.io/docx-bench/probes/C08-01/index.md#univer) | 常用 | 部分 | 选中嵌入图片拖动控制点缩小成功，但浮动工具栏与 Edit Image 面板只有环绕、裁剪、排列，无替换图片入口；导出核对：图片已缩放，但图片内容未更换 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#univer) | 常用 | 部分 | 图片浮动工具栏环绕按钮把四周型改为 Top and Bottom，并拖动图片换位，文字按上下型重排；导出核对：第一张图环绕 wrapSquare；位置/尺寸变化的图片 无（仅比较 XML 偏移，重排效果无法判断） |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#univer) | 常用 | 部分 | 选中矩形后在 Format Shape 选项卡把填充改红、线型改点线，双击形状输入文字；填充与文字导出保留，线型导出丢失；导出核对：形状 8→8 个；改变：填充、文字；缺：线型 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#univer) | 常用 | 部分 | Format Shape 选项卡把浮动文本框边框改红，导出保留；双击文本框输入的“【已改】”在界面显示，但导出丢失；导出核对：文本框 4→4 个；文字变化 0 处，边框变化 1 处 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#univer) | 常用 | 部分 | VML 椭圆可选中，在 Format Shape 选项卡把填充改绿并拖动；填充改动导出保留，但原形状显示有误，导出也改写成 DrawingML 嵌入形状；导出核对：形状 5→1 个；新出现的填充色：['0da471']；VML 位置样式改变：无（只比较 XML）；改动在，但其余形状在导出中丢失 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#univer) | 常用 | 部分 | 图表编辑器 Customize → Series 可改颜色和标记，界面上折线变红、标记变三角，但无法选择要改的系列；导出后颜色和标记都恢复原值；导出核对：改色的折线 无，改标记的折线 无 |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md#univer) | 常用 | 部分 | 点击超链接弹出的编辑按钮把地址改为 https://example.com/edited 成功，但插入选项卡与右键均无书签入口；导出核对：新外部地址 无；新书签 无，其中被链接的 无 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#univer) | 常用 | 部分 | 矩阵可在 LaTeX 编辑框把 −1 改 −5 并导出保留，但分段函数显示为纯文本，点击无公式编辑框；导出核对：矩阵元素有改动（9→9 个单元）；分段函数行数 2→None（eqArr 或矩阵写法均计） |
| [C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md#univer) | 一般 | 部分 | 开始选项卡删除线按钮可增删单删除线，但无双删除线入口，对双删除线文字点按钮会直接清除（导出 strike 与 dstrike 均为 0） |

### 编辑扣分项截图

*C01-03 下划线类型 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-after.webp)

*C01-06 字符间距与缩放 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-after.webp)

*C01-09 着重号 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-after.webp)

*C02-01 对齐方式 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-after.webp)

*C02-05 制表位 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-after.webp)

*C02-06 段落边框与底纹 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-06-after.webp)

*C02-07 分页控制 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-after.webp)

*C02-09 中文版式 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-after.webp)

*C02-10 大纲级别 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-after.webp)

*C03-01 样式继承链 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-after.webp)

*C03-02 文档默认格式与正文样式 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-after.webp)

*C04-02 中文编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-after.webp)

*C04-03 标题编号与标题样式关联 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-after.webp)

*C04-05 正规形式编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-05-after.webp)

*C05-05 文档网格 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-after.webp)

*C05-09 文字水印与图片水印 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-after.webp)

*C07-05 斜线表头 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-after.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-after.webp)

*C07-07 固定列宽与根据内容调整 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-after.webp)

*C10-01 目录 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-after.webp)

*C10-02 题注 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-after.webp)

*C10-03 交叉引用 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-after.webp)

*C11-01 脚注编号格式与每页重新编号 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-after.webp)

*C11-03 尾注位置 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-after.webp)

*C12-01 插入与删除修订 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-after.webp)

*C12-02 格式修订 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-after.webp)

*C12-05 批注、回复与已解决 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-after.webp)

*C12-06 多作者 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-after.webp)

*C13-05 积分、求和与极限 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-after.webp)

*C13-06 旧式公式对象 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-after.webp)

*C14-01 拼音指南 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-after.webp)

*C01-01 中西文分设字体 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-after.webp)

*C01-05 上标与下标、位置提升降低 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-after.webp)

*C01-07 突出显示与字符底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-07-after.webp)

*C03-05 直接格式覆盖样式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-after.webp)

*C04-04 继续编号与重新开始 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-04-after.webp)

*C04-06 项目符号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-after.webp)

*C05-02 页边距与装订线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-after.webp)

*C05-03 分节符类型 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-after.webp)

*C05-04 分栏 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-after.webp)

*C06-01 首页不同 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-after.webp)

*C06-03 链接到前一节与断开 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-after.webp)

*C06-04 页码格式与重新起始 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-after.webp)

*C06-05 第 X 页共 Y 页 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-after.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-06-after.webp)

*C06-07 页眉边框线与距边界距离 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-after.webp)

*C07-01 横向与纵向合并 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-after.webp)

*C07-02 跨页重复标题行 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-after.webp)

*C07-09 边框冲突与单元格底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-after.webp)

*C07-10 表格对齐与缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-11-after.webp)

*C08-01 嵌入型图片 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-01-after.webp)

*C08-02 环绕方式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-02-after.webp)

*C08-05 预设形状与填充线条 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-after.webp)

*C08-08 文本框与链接文本框 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-after.webp)

*C08-12 VML 旧式形状 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-after.webp)

*C09-02 折线图与组合图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-after.webp)

*C10-04 超链接与书签 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-after.webp)

*C13-04 矩阵与分段函数 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-after.webp)

*C01-04 删除线与双删除线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-04-after.webp)

## 往返扣分项（48 项未得满分，69 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#univer) | 常用 | 丢失 | 两种着重号均未显示；往返后着重号丢失 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#univer) | 常用 | 丢失 | 左上斜线与末行反斜线都未显示；导出后斜线丢失 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#univer) | 常用 | 丢失 | 只显示椭圆，矩形文本框与三角形缺失，矩形框文字压在标题上，圆角矩形无填充边框，虚线箭头缺失；导出后这些形状丢失 |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md#univer) | 常用 | 丢失 | 界面不显示任何修订标记：删除内容消失、插入内容成为普通文字，整段删除段落不见，相当于修订被直接接受 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#univer) | 常用 | 丢失 | 界面：红色斜体、居中缩进显示，但“这几个字改为加粗”未加粗，且没有任何格式修订标示与修订竖线 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#univer) | 常用 | 丢失 | 导出中 comments.xml、commentsExtended.xml 等批注部件与批注范围全部丢失 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#univer) | 常用 | 丢失 | 界面：多作者修订全部不标示（删除内容消失、插入成普通文字），只剩批注范围下划线 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#univer) | 常用 | 丢失 | 矩阵正确；分段函数退化为纯文本“fx=x, &x≥0−x, &x<0”，对齐符 & 作为字面字符显示；往返后分段函数同样变成纯文本 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#univer) | 常用 | 丢失 | 定积分与二重积分退化为纯文本“01x2dx=13”“Dfx, ydxdy”，lim 的下限放在右下角；往返后积分同样变成纯文本 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#univer) | 常用 | 丢失 | 拼音没有排在字上方，而是与基础文字一起缩成小字号排成一行（如“pīn 拼 yīn 音”）；往返后同样展开成行内小字，拼音指南丢失；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#univer) | 常用 | 部分 | 仅字下划线画成连续线，红色下划线显示为黑色；往返后下划线颜色丢失变为黑色 |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#univer) | 常用 | 部分 | 上下标正确，提升 3 磅与降低 3 磅未生效，按基线显示；往返后位置提升降低丢失 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#univer) | 常用 | 部分 | 分散对齐未生效：末行与单行短段落按左对齐显示；往返后分散对齐丢失变为左对齐；编辑导出“【已编辑】”只出现在本探针标题末尾 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#univer) | 常用 | 部分 | 左/居中/右对齐与前导符正确，小数点对齐制表位未生效，数字按左对齐排；往返后小数点对齐变为左对齐 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#univer) | 常用 | 部分 | 标点挤压与句号悬挂正确；关闭标点溢出、关闭禁则两段仍按默认排，左括号留在行尾，关闭自动调整的段仍加空；往返后标点挤压、关闭禁则与关闭自动加空三处设置丢失 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#univer) | 常用 | 部分 | “切换属性示例”显示为加粗，Word 按切换属性取消加粗；“保留样式格式”与“标题 1 + 直接格式”中文未显示加粗；往返后 Word 中该处也变为加粗 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#univer) | 常用 | 部分 | 两栏、不等宽三栏栏宽与栏中分栏符正确，但两组分栏的栏间分隔线均未显示 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#univer) | 常用 | 部分 | 文字水印“内部资料”变成标题旁不旋转的大字压住标题，图片水印移到页面左上角、未冲蚀并压住正文 |
| [C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md#univer) | 常用 | 部分 | 横纵合并与 Word 一致；编辑导出“【已编辑】”只出现在首段标题末尾，但表格中“2 × 2”的“×”字体被改变 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#univer) | 常用 | 部分 | A2/A3 冲突处红色双线显示为细单线，25% 图案底纹未显示，横条纹显示为纯色；导出后冲突处变为蓝线、图案底纹与条纹丢失 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#univer) | 常用 | 部分 | 产品页截图只截到放大的局部，无法判定；导出后四周型、紧密型、穿越型对象移到页边，衬于文字下方与浮于文字上方的图片位置偏移 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#univer) | 常用 | 部分 | 斜线图案填充显示为深青纯色，三角形虚线显示为实线，星形双线显示为粗单线，箭头阴影缺失；导出后图案、虚线与阴影丢失 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#univer) | 常用 | 部分 | 浮动文本框越出版心到页面右缘，链接文本框不续排、文字溢出左框，无边框文本框压在正文上；导出后浮动文本框越出版心 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#univer) | 常用 | 部分 | 注册量虚线显示为实线，组合图左轴刻度间隔变为 10、标签挤成一团，无图表外框；往返后注册量虚线变实线、组合图坐标轴标题与刻度重叠 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#univer) | 常用 | 部分 | 数据标签变为“产品甲：(42%)”带括号的彩色文字并全部放到扇区外，无图表外框；往返后标签变为两行“类别/百分比”并移到扇区外、字号变大 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#univer) | 常用 | 部分 | 行内分式未缩小、撑大行距，线性分式 1/4 与斜分式 3/8 都显示成上下分式；往返后两者同样变成上下分式；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#univer) | 一般 | 丢失 | 字符边框画成逐字小框且错位，红色双线框大部分画成黑色单线；往返后两处字符边框都丢失 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#univer) | 一般 | 丢失 | 阴影、空心、阴文、阳文均未显示；往返后四种效果都丢失 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#univer) | 一般 | 丢失 | 行号未显示；导出后 Word 中行号丢失 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#univer) | 一般 | 丢失 | 垂直居中页与底端对齐页的内容都停在页面顶部；导出后 Word 中两页都变成顶端对齐 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#univer) | 一般 | 丢失 | 渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通彩色粗体字；导出后艺术字效果丢失 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#univer) | 一般 | 丢失 | 界面：丙段只在新位置以普通文字出现，原位置与移动标记都不显示，修订被直接接受 |
| [C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md#univer) | 一般 | 丢失 | 界面：插入行按普通文字显示，删除行内容消失只剩一条空行，修订标记全无 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#univer) | 一般 | 丢失 | 纵横混排的“12”“05”“AB”“2026”按普通横排显示；往返后纵横混排丢失 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#univer) | 一般 | 丢失 | 双行合一未生效，文字按单行显示、括号也未显示；往返后双行合一丢失，变成普通文字 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#univer) | 一般 | 丢失 | 文本框竖排与整节竖排（p07）均按横排显示；往返后两处竖排都变成横排 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#univer) | 一般 | 部分 | 首字下沉与悬挂都显示成单独一行的大字，正文排在其下；往返后下沉字略小、位置偏上 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#univer) | 一般 | 部分 | 条件格式基本生效，但标题行与首列中文未加粗，首列在镶边行上没有底色；往返后首列镶边底色丢失 |
| [C07-04 嵌套表格](https://quirekit.github.io/docx-bench/probes/C07-04/index.md#univer) | 一般 | 部分 | 两处嵌套表格与 Word 一致；编辑导出中“3 × 3”的“×”字体被改变 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#univer) | 一般 | 部分 | 相对页边距的框跑到页面右上角，栏与字符定位的框不按锚点位置放置、字符框掉到段后，两栏排版也未按栏放置；导出后各框位置偏移 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#univer) | 一般 | 部分 | 裁剪、旋转与翻转方向正确，但旋转 30° 的图片按外接框撑高单元格；编辑导出中“90°”的“°”字体被改变 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#univer) | 一般 | 部分 | 所有箭头头部缺失，绿色虚线曲线显示为实线且方向不同；导出后箭头与虚线丢失 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#univer) | 一般 | 部分 | 纵轴最大值 10（Word 为 12）、横轴间隔 2，图例拟合线带圆点标记；往返后观测值圆点加了深色描边 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#univer) | 一般 | 部分 | 带圈字符整体未显示；往返后圈号仍在，但“优”“急”“秘”与圈号的相对位置略有下移 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#univer) | 一般 | 部分 | “关闭自动加空”一行仍加了中英文空隙；往返后该行也被加空 |
| [C17-03 文档属性与自定义属性](https://quirekit.github.io/docx-bench/probes/C17-03/index.md#univer) | 一般 | 部分 | “已审核”行的值“是”下沉并被单元格下边框截断；导出丢失作者（dc:creator 置空）与经理（Manager）属性，自定义属性与单位保留，页面上的值只是缓存结果 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#univer) | 冷门 | 部分 | 画布、底色、形状与图片正确，但两条连接线缺少箭头；导出后箭头丢失 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#univer) | 冷门 | 部分 | RTL 段落按左对齐显示，希伯来文与混排行的词序错乱；RTL 表格第一列在最左侧；往返后段落正确，但表格从右到左失效、第一列移到最左侧；编辑导出“【已编辑】”只出现在首段标题末尾 |

### 往返扣分项截图

*C01-09 着重号 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p09.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p09.webp)

*C07-05 斜线表头 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p08.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p08.webp)

*C08-12 VML 旧式形状 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p12.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p12.webp)

*C12-01 插入与删除修订 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p01.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p01.webp)

*C12-02 格式修订 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p02.webp)

*C12-05 批注、回复与已解决 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p05.webp)

*C12-06 多作者 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p06.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p06.webp)

*C13-04 矩阵与分段函数 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p04.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p04.webp)

*C13-05 积分、求和与极限 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p05.webp)

*C14-01 拼音指南 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p01.webp)

*C01-03 下划线类型 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p03.webp)

*C01-05 上标与下标、位置提升降低 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p05.webp)

*C02-01 对齐方式 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p01.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p01.webp)

*C02-05 制表位 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p05.webp)

*C02-09 中文版式 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p13.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p13.webp)

*C03-05 直接格式覆盖样式 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p05.webp)

*C05-04 分栏 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p09.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p09.webp)

*C05-09 文字水印与图片水印 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p15.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p15.webp)

*C07-01 横向与纵向合并 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p01.webp)

*C07-09 边框冲突与单元格底纹 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p12.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p12.webp)

*C08-02 环绕方式 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p02.webp)

*C08-05 预设形状与填充线条 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p05.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p05.webp)

*C08-08 文本框与链接文本框 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p08.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p08.webp)

*C09-02 折线图与组合图 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p02.webp)

*C09-03 饼图与圆环图 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p03.webp)

*C13-01 行内公式 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p01.webp)

*C01-08 字符边框 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p08.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p08.webp)

*C01-12 文字效果 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p12.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p12.webp)

*C05-07 行号 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p12.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p12.webp)

*C05-08 页面垂直对齐 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p13.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p13.webp)

*C08-10 艺术字 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p10.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p10.webp)

*C12-03 移动修订 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p03.webp)

*C12-04 表格行插入删除修订 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p04.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p04.webp)

*C14-03 纵横混排 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

*C14-04 双行合一 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p04.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p04.webp)

*C14-06 竖排文字 · 往返 丢失 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

*C02-08 首字下沉与悬挂 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p12.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p12.webp)

*C03-04 表格样式与条件格式 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p04.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p04.webp)

*C07-04 嵌套表格 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p07.webp)

*C08-03 定位基准 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p03.webp)

*C08-04 裁剪、旋转与翻转 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p04.webp)

*C08-06 自由曲线与箭头 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p06.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p06.webp)

*C09-04 散点图 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p04.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p04.webp)

*C14-02 带圈字符 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p02.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p02.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p02.webp)

*C17-03 文档属性与自定义属性 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export/p03.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export-edited/p03.webp)

*C08-11 绘图画布 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p11.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p11.webp)

*C16-01 从右到左段落与表格 · 往返 部分 · 往返：Univer 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开Univer原样导出](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p01.webp)
- ![Word 打开Univer编辑后导出](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p01.webp)

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-univer/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-univer/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-univer/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/mroffice-vs-univer/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-univer/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-univer/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/genoffice-vs-univer/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/euro-office-vs-univer/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-univer/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/docx-editor-vs-univer/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/officecli-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/univer-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
