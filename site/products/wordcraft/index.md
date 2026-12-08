# WordCraft 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/wordcraft/ · zh-CN: https://quirekit.github.io/docx-bench/products/wordcraft/index.md · en: https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md

同类 · 总分第 6 名

- **测试版本**: 0.20.1（2026-12-05 至 2026-12-06 测试）
- **测试入口**: GitHub Releases 桌面版
- **DOCX 读写**: 自研 Rust 实现
- **项目地址**: [https://github.com/storytold/wordcraft](https://github.com/storytold/wordcraft)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WordCraft](https://quirekit.github.io/docx-bench/products/wordcraft/index.md) | **77.6** | 71.3 | 77.4 | 93.8 | 74.3 | 64.0 | 66.7 | 0.20.1 |

显示偏差多、错误少；小数点制表位、标点挤压、图片项目符号、组合图、文字水印扩散到全文是主要错误。

结果只代表测试时的版本。WordCraft 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（53 项未得满分，65 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#wordcraft) | 常用 | 错误 | 左、中、右制表位与四种前导符正确，但界面中小数点对齐制表位仍按右对齐排，各数字小数点未对齐 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#wordcraft) | 常用 | 错误 | 标点挤压未生效（连续标点未压缩为半宽），默认段落句号未悬挂到行尾外而把前一字带到下一行；关闭溢出、关闭首尾控制与中西文自动加空各段正确；往返：Word 打开显示一致，但导出把 characterSpacingControl 由 compressPunctuation 改为 doNotCompress |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#wordcraft) | 常用 | 错误 | 符号字体项目符号正确，但图片项目符号显示成普通圆点•，第五级宋体●变小；往返：导出丢失图片项目符号（lvlPicBulletId 与图片），Word 中变成圆点 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#wordcraft) | 常用 | 错误 | 文字水印与冲蚀图片水印本身正确，但文字水印扩散到全文每一页（含图片水印页和 C05-10 节）；往返后文字水印在 Word 中只剩两条极淡斜线并出现在全文每页，图片水印保留 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#wordcraft) | 常用 | 缺失 | 左上斜线与反斜线单元格两条斜线都未显示；导出丢失 tl2br/tr2bl，Word 中斜线也消失 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#wordcraft) | 常用 | 错误 | 椭圆斜线图案填充显示为纯红，云形显示为椭圆，五角星双线边框显示为粗单线；往返后这三处同样丢失 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#wordcraft) | 常用 | 错误 | 组合图缺少同比增长率折线和右侧次坐标轴，只剩柱形；折线图注册量画成实线（应为虚线），图例标记为方块 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#wordcraft) | 常用 | 偏差 | 黄、绿突出显示与灰色底纹正确，pct25 图案底纹未显示；往返：图案底纹导出为白色实底，Word 中丢失 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#wordcraft) | 常用 | 偏差 | 点式着重号画在字上方（Word 在下方），逗号形着重号画成字上方的小点 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#wordcraft) | 常用 | 偏差 | 左、中、右、两端对齐正确；分散对齐末行把英文拆成字母逐个撑开（Word 按单词分散）；往返后两端对齐首行断行位置略变 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#wordcraft) | 常用 | 偏差 | 同边框段落合并、不同颜色与不同缩进各自成框正确；第二组段落间的段间横线（between）未显示 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#wordcraft) | 常用 | 偏差 | 段落样式加粗＋字符样式加粗应按切换属性变为不加粗，产品仍显示加粗；其余覆盖正确；字体替换：楷体显示为黑体类；1.5 倍行距段落行距约为 Word 两倍（文档网格，不降级） |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#wordcraft) | 常用 | 偏差 | 编号格式正确，但第一级“一、”后多出一个制表间隔，“总则”“职责”明显右移 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#wordcraft) | 常用 | 偏差 | 两栏与不等宽三栏、分栏符正确，但空的第三栏前多画一条分隔线 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#wordcraft) | 常用 | 偏差 | 汉字按 28 字/22 行网格排版，但西文数字未落入字符网格（标题“C05-05”、“28字”“22行”挤在一起） |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#wordcraft) | 常用 | 偏差 | 页眉嵌入图片与浮动图片位置正确，但页眉 2×2 表格行高偏小，文字贴到上框线 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#wordcraft) | 常用 | 偏差 | 单元格边距与垂直对齐正确，“旋转 90 度”中文字符直立堆叠而非侧躺，数字“90”方向颠倒显示为“06” |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#wordcraft) | 常用 | 偏差 | A2/A3 边框冲突显示为蓝色线（Word 为红色双线），25% 图案底纹缺失为白底，横条纹底纹显示为纯色 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#wordcraft) | 常用 | 偏差 | 各行列数、gridBefore/gridAfter 结构正确，但 6 列不等分（首末列偏宽、中间列偏窄） |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#wordcraft) | 常用 | 偏差 | 浮动文本框与链接文本框续排正确，但浮动文本框内第一段“浮动文本框”未加粗 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#wordcraft) | 常用 | 偏差 | VML 矩形、椭圆渐变、三角形正确；浮动圆角矩形右移下移、阴影缺失，正文从其右侧也绕排，紫色虚线箭头显示为实线；往返后同样变化 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#wordcraft) | 常用 | 偏差 | 两图数据、颜色正确，但坐标轴刻度不同：柱形图纵轴最大 175、步长 25（Word 为 180、步长 20），条形图横轴到 500、步长 100（Word 为 450、步长 50） |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#wordcraft) | 常用 | 偏差 | 饼图与圆环图扇区正确，但“类别：百分比”数据标签全部未显示 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#wordcraft) | 常用 | 偏差 | 带圈编号与每页重新编号正确，但正文与脚注区的编号未上标，按正文字号显示 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#wordcraft) | 常用 | 偏差 | 跨页续排与“（转下页）”正确，但编号显示为带圈①②（应为阿拉伯数字 1、2）且未上标，续接分隔线为通栏（Word 为短线） |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#wordcraft) | 常用 | 偏差 | 编辑器渲染：批注范围高亮从段首开始（应只覆盖被批注文字）；渲染不画批注框，回复与已解决状态待在界面复核 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#wordcraft) | 常用 | 偏差 | 编辑器渲染：修订按作者区分颜色，但批注范围高亮从段首开始；渲染不画批注框，批注内容待在界面复核 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#wordcraft) | 常用 | 偏差 | 斜分式 3/8 被缩成小号上下标字形，比 Word 的全尺寸斜分式明显偏小；其余行内公式一致 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#wordcraft) | 常用 | 偏差 | 三个公式之间行距压紧几乎相贴，嵌套分式 1/2 字号偏小 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#wordcraft) | 常用 | 偏差 | 积分号、二重积分号与求和号按行内尺寸绘制偏小，积分上下限贴在积分号旁，公式行距压紧 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#wordcraft) | 一般 | 错误 | 首字下沉“春”与悬挂“夏”在编辑器画布中同样被画成远超三行高度的巨字，压住标题且“夏”伸出页面左缘（截取未识别标题，按 C02-07 裁图末尾核对）；往返：悬挂首字的水平锚点由 page 变为 text，Word 中“夏”不再位于左页边距而成为普通下沉 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#wordcraft) | 一般 | 错误 | 相对栏居中的文本框没有落在右栏顶部而压到相对段落文本框上；多个文本框第二行文字被裁掉；字符定位框位置与环绕不同 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#wordcraft) | 一般 | 错误 | 贝塞尔曲线变形为折线、直线起点圆点变为箭头、左右箭头变为右箭头、弧形箭头变为灰色矩形；往返后曲线变形、左右箭头与弧形箭头同样丢失 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#wordcraft) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#wordcraft) | 一般 | 错误 | 界面：第一行渐变与轮廓生效；拱形字有弧度但字形严重拉伸变形、笔画互相挤叠；波形字明显放大；往返后渐变与拱形恢复，但波形字被放大变平 |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md#wordcraft) | 一般 | 错误 | 域结果中的中文缺字：日期显示为“2026 12 6”缺年月日，主题属性只剩“DOCX”，文件名中文丢失 |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md#wordcraft) | 一般 | 错误 | 合并域名中的中文缺字，«收件人»等显示为乱码或空白；往返后称呼“先生”变为“女” |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#wordcraft) | 一般 | 缺失 | 纵横混排未生效，“12”“05”“AB”“2026”按普通横排文字显示；往返：纵横混排保留 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#wordcraft) | 一般 | 缺失 | 双行合一未生效，按单行普通文字显示且括号丢失；往返：双行合一与括号保留 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#wordcraft) | 一般 | 缺失 | 合并字符内容完全未显示，只剩前后标点；往返：eq 域保留，但域内文字的 5 磅字号丢失，两行文字以正文字号重叠 |
| [C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md#wordcraft) | 一般 | 偏差 | 双删除线显示为单删除线 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#wordcraft) | 一般 | 偏差 | 红色双线字符边框画成单根粗线，所在行与上一行间距偏小 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#wordcraft) | 一般 | 偏差 | 阴影、空心与 Word 参考一致；阴文、阳文未显示，按普通文字绘制 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#wordcraft) | 一般 | 偏差 | 标题行、汇总行、首列、镶边行列、末列着色与倾斜正确，但标题行、首列与汇总行中文未加粗（数字加粗正常）；汇总行上方双线画成单线 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#wordcraft) | 一般 | 偏差 | 页面边框画成粗单线，丢失外粗内细/外细内粗的双线（新材料裁掉了页面边框，按界面整页截图 p11 核对）；往返后双线保留，但度量基准由页面边缘改为正文，边框向内收缩 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#wordcraft) | 一般 | 偏差 | 裁剪、旋转、翻转方向正确，但表格行按旋转后外框撑高，布局与 Word 不同 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#wordcraft) | 一般 | 偏差 | 组合与嵌套组合内对象正确，但浮动副本位置上移，锚定段落被拆到组合上下两侧 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#wordcraft) | 一般 | 偏差 | 纵轴最大值为 10（Word 为 12），横轴从 1 开始（Word 从 0），点和拟合线正确 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#wordcraft) | 一般 | 偏差 | 短分隔线、续排与“（转下页）”正确，但编号显示为带圈①–④（应为阿拉伯数字上标），续接分隔线为通栏（Word 为短线） |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#wordcraft) | 一般 | 偏差 | 圈号画得比 Word 大约三成、相邻圈号相接；往返：带圈结构在，但圈号与字符的字号设置丢失，圈缩小、字符溢出圈外 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#wordcraft) | 一般 | 偏差 | 文本框竖排与整节竖排（p07）均生效，但整节竖排中的冒号未换竖排字形（两点横排）；往返：两种竖排均保留，文本框内字距略紧 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#wordcraft) | 冷门 | 偏差 | 画布底色、边框、连接线与图片正确，但“开始”“结束”的终止符形状显示为圆角矩形；往返后形状同样变为圆角矩形 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#wordcraft) | 冷门 | 偏差 | 从右到左段落与表格列序正确，但 RTL 表格单元格内“1 第一列”显示为“第一列 1”，数字与文字顺序颠倒 |

### 显示扣分项截图

*C02-05 制表位 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p05.webp)

*C02-09 中文版式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p13.webp)

*C04-06 项目符号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p06.webp)

*C05-09 文字水印与图片水印 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WordCraft p15](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p15.webp)
- ![WordCraft p16](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p16.webp)

*C07-05 斜线表头 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p08.webp)

*C08-05 预设形状与填充线条 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p05.webp)

*C09-02 折线图与组合图 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p02.webp)

*C01-07 突出显示与字符底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p07.webp)

*C01-09 着重号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p09.webp)

*C02-01 对齐方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p01.webp)

*C02-06 段落边框与底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p06.webp)

*C03-05 直接格式覆盖样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p06.webp)

*C04-02 中文编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p02.webp)

*C05-04 分栏 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p09.webp)

*C05-05 文档网格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p10.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p13.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p09.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p12.webp)

*C07-11 不规则表格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p14.webp)

*C08-08 文本框与链接文本框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p08.webp)

*C08-12 VML 旧式形状 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p12.webp)

*C09-01 柱形图与条形图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p01.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p03.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p02.webp)

*C11-02 跨页续排的长脚注 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p03.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p04.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p05.webp)

*C12-05 批注、回复与已解决 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p05.webp)

*C12-06 多作者 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p06.webp)

*C13-01 行内公式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p01.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p03.webp)

*C13-05 积分、求和与极限 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p05.webp)

*C02-08 首字下沉与悬挂 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p12.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p03.webp)

*C08-06 自由曲线与箭头 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p06.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p09.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p10.webp)

*C10-05 日期与文档属性域 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p05.webp)

*C10-07 邮件合并域 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p07.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p03.webp)

*C14-04 双行合一 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p05.webp)

*C01-04 删除线与双删除线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p04.webp)

*C01-08 字符边框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p08.webp)

*C01-12 文字效果 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p12.webp)

*C03-04 表格样式与条件格式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p05.webp)

*C05-06 页面边框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p11.webp)

*C08-04 裁剪、旋转与翻转 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p04.webp)

*C08-07 组合对象 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p07.webp)

*C09-04 散点图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p04.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p08.webp)

*C14-02 带圈字符 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p02.webp)

*C14-06 竖排文字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p06.webp)

*C08-11 绘图画布 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p11.webp)

*C16-01 从右到左段落与表格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p01.webp)

## 编辑扣分项（25 项未得满分，48 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#wordcraft) | 常用 | 仅保留 | 点式着重号显示正确；功能区、字体对话框（⌘D）和右键菜单都没有着重号入口，加不了着重号；导出核对：没有新增或改类型的着重号 |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md#wordcraft) | 常用 | 仅保留 | 第二节沿用第一节页眉显示正确，但插入 → 页眉、右键菜单和页面设置里都没有“链接到前一节”，断开与恢复链接都做不到 |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#wordcraft) | 常用 | 仅保留 | 原有 PAGE/NUMPAGES/SECTIONPAGES 页脚显示正确；插入 → 页码 → “第 X 页，共 Y 页”在正文与页脚中点击都没有插入任何内容，存盘后 XML 也无新域；导出核对：“第 X 页 共 Y 页”2→2 处，PAGE 域 2→2，NUMPAGES 域 2→2 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#wordcraft) | 常用 | 不可用 | 左上角斜线与反斜线都没有显示，单元格只是普通文字；边框对话框也没有斜线选项，无法修改或删除斜线；导出核对：首格文字未改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#wordcraft) | 常用 | 受损 | 表设计 → 底纹可给单元格改色；表设计 → 边框即使先“选择单元格”也作用于整张表，原有红色双线、绿色 3 磅、蓝色虚线等单元格边框全部被统一成细黑线（已撤销边框改动）；导出核对：边框变化的单元格 0 个，底纹变化 1 个；表格级边框无变化；已体现 单元格底纹，缺 单元格边框 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#wordcraft) | 常用 | 仅保留 | 图表显示正确；选中、双击、右键都没有编辑数据或标题的入口（右键只有通用文字项和环绕文字）；导出核对：数据变化的图表 无，标题变化的图表 无（只看缓存值，嵌入工作簿未核对） |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#wordcraft) | 常用 | 仅保留 | 折线图可显示，但没有图表编辑入口，改不了系列颜色与数据标记（注册量系列也未按虚线方块显示）；导出核对：改色的折线 无，改标记的折线 无 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#wordcraft) | 常用 | 仅保留 | 饼图可显示（数据标签未显示），没有图表编辑入口，改不了扇区值与数据标签；导出核对：值变化的系列 无，数据标签变化的系列 无 |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#wordcraft) | 常用 | 部分 | 开始 → 下标按钮把 m² 的上标改为下标成功；字体对话框（⌘D）只有字间距，没有位置提升/降低，提升 3 磅做不到；导出核对：上标 1→1、下标 1→2；新增提升 3 磅的文字：无（下标加在了别处，上标仍在） |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#wordcraft) | 常用 | 部分 | 字体对话框（⌘D）把加宽 3 磅改为间距 -1 磅（紧缩）生效；功能区、字体对话框和段落工具里都没有字符缩放入口，200%→150% 做不到；导出核对：加宽行间距 ['-20']（要 -20），缩放行 ['200']（要 150） |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#wordcraft) | 常用 | 部分 | 视图 → 大纲 → 级别下拉把“大纲 2 级”段改为 1 级，导航窗格层级随之更新；但段落被套成标题 1 样式、字号颜色都变了，段落对话框也没有大纲级别项 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#wordcraft) | 常用 | 部分 | 开始 → 清除所有格式会把段落样式一并重置为正文；Ctrl+空格无效；改为对该段重新应用“标题 1”样式才去掉红色与小三号、恢复样式格式 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#wordcraft) | 常用 | 部分 | 多级列表 → 定义新的多级列表：一级格式改为“第%1、”、起始编号改为 3，当前段显示“第三、”；但只作用于当前段，同列表的“二、职责”仍为原格式，列表被拆开；编号样式下拉没有中文数字 |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#wordcraft) | 常用 | 部分 | 多级列表 → 定义新的多级列表 → 2 级取消“正规形式编号”，当前段变为“一.1”；但只作用于当前段，同列表下一项仍显示“1.2”；导出核对：只有 1/3 个第二级示例项关闭了正规形式 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#wordcraft) | 常用 | 部分 | 布局 → 页边距 → 自定义页边距：上边距改为 3 cm、装订线改为 1.5 cm，版心随之移动；页面设置对话框没有装订线位置（左/上）选项；导出核对：边距变化 top；装订线宽 567→850，位置在上=False（装订线位置未改） |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#wordcraft) | 常用 | 部分 | 布局 → 分隔符 → 奇数页在第 2 节末插入奇数页分节符，后文移到下一奇数页（总页数 17→19）；页面设置没有“节的起始位置”，已有分节符无法从下一页改为连续 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#wordcraft) | 常用 | 部分 | 设计 → 水印 → 自定义水印改文字为“仅供评测”；双击页眉选中图片水印按删除键删掉；导出核对：文字水印 ['内部资料']→['仅供评测']；图片页无图片水印，且被叠加了文字水印 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#wordcraft) | 常用 | 部分 | 页眉中开始 → 边框 → 边框和底纹把下边框由双线改为粗线；页面设置里没有页眉/页脚距边界，距离改不了；导出核对：页眉边框 已变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('bottom', 'thick', '6', '1f3864')]）；页眉距边界 567→567 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#wordcraft) | 常用 | 部分 | 右键 → 插入 → 在右侧插入列、删除 → 删除单元格都能执行，但插入的列在有前空格的第 2 行错位一格，删除 2-4 后第 1 行 1-5 列宽也随之改变 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#wordcraft) | 常用 | 部分 | 形状格式 → 形状填充改深绿、设置形状格式改 3 磅虚线轮廓；已有文字的形状可双击加字，但无字的心形没有“添加文字”入口，双击后打字会把整个嵌入形状替换掉 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#wordcraft) | 常用 | 部分 | 引用 → 插入题注只有 图/表格/公式 内置标签，插入得到英文 Table 1，接不上文档的“表”编号（新建标签需输入中文，本轮未能验证）；复制已有题注再全选 F9 更新域后，后续题注正确顺延为表 2-3、2-4 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#wordcraft) | 常用 | 部分 | 引用 → 交叉引用可插入标题文字引用（XNEW）；标题编号与题注编号引用在 F9 后正确更新为 1.3、表 2-4，但把被引标题改为 NEWY、范围 Z 后，右键更新域与全选 F9 都不更新标题文字引用 |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md#wordcraft) | 常用 | 部分 | 插入 → 书签可新建 bkx，插入超链接选“本文档中的位置”可链到 bkx；但链接对话框不读出已有地址，改外部链接只能重新选中文字再设地址（ex.org），重设后的链接与新链接都不带超链接样式 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#wordcraft) | 常用 | 部分 | 引用 → 插入尾注新增尾注（nen），后续编号顺延为 iii、iv；脚注和尾注对话框把尾注位置从节的结尾改为文档结尾，本节尾注随即移到全文末；导出核对：尾注引用 2→3；位置 sectEnd→docEnd；位置不是节末 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#wordcraft) | 常用 | 部分 | 审阅 → 显示标记只有“所有标记/无标记”，接受菜单没有按审阅者筛选或“接受所有显示的修订”；只能逐条把光标放进审阅者甲的插入再 接受，导出其余三位作者的修订保留 |

### 编辑扣分项截图

*C01-09 着重号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-after.webp)

*C06-03 链接到前一节与断开 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-after.webp)

*C06-05 第 X 页共 Y 页 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-after.webp)

*C07-05 斜线表头 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-after.webp)

*C07-09 边框冲突与单元格底纹 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-after.webp)

*C09-01 柱形图与条形图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-after.webp)

*C09-02 折线图与组合图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-after.webp)

*C01-05 上标与下标、位置提升降低 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-after.webp)

*C01-06 字符间距与缩放 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-after.webp)

*C02-10 大纲级别 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-after.webp)

*C03-05 直接格式覆盖样式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-after.webp)

*C04-02 中文编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-after.webp)

*C04-05 正规形式编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-after.webp)

*C05-02 页边距与装订线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-after.webp)

*C05-03 分节符类型 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-after.webp)

*C05-09 文字水印与图片水印 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-after.webp)

*C06-07 页眉边框线与距边界距离 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-after.webp)

*C08-05 预设形状与填充线条 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-05-after.webp)

*C10-02 题注 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-after.webp)

*C10-03 交叉引用 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-after.webp)

*C10-04 超链接与书签 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-after.webp)

*C11-03 尾注位置 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-after.webp)

*C12-06 多作者 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-after.webp)

## 往返扣分项（15 项未得满分，103 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#wordcraft) | 常用 | 丢失 | 左上斜线与反斜线单元格两条斜线都未显示；导出丢失 tl2br/tr2bl，Word 中斜线也消失 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#wordcraft) | 常用 | 部分 | 黄、绿突出显示与灰色底纹正确，pct25 图案底纹未显示；往返：图案底纹导出为白色实底，Word 中丢失 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#wordcraft) | 常用 | 部分 | 符号字体项目符号正确，但图片项目符号显示成普通圆点•，第五级宋体●变小；往返：导出丢失图片项目符号（lvlPicBulletId 与图片），Word 中变成圆点 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#wordcraft) | 常用 | 部分 | 文字水印与冲蚀图片水印本身正确，但文字水印扩散到全文每一页（含图片水印页和 C05-10 节）；往返后文字水印在 Word 中只剩两条极淡斜线并出现在全文每页，图片水印保留 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#wordcraft) | 常用 | 部分 | 椭圆斜线图案填充显示为纯红，云形显示为椭圆，五角星双线边框显示为粗单线；往返后这三处同样丢失 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#wordcraft) | 常用 | 部分 | VML 矩形、椭圆渐变、三角形正确；浮动圆角矩形右移下移、阴影缺失，正文从其右侧也绕排，紫色虚线箭头显示为实线；往返后同样变化 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#wordcraft) | 一般 | 部分 | 首字下沉“春”与悬挂“夏”在编辑器画布中同样被画成远超三行高度的巨字，压住标题且“夏”伸出页面左缘（截取未识别标题，按 C02-07 裁图末尾核对）；往返：悬挂首字的水平锚点由 page 变为 text，Word 中“夏”不再位于左页边距而成为普通下沉 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#wordcraft) | 一般 | 部分 | 页面边框画成粗单线，丢失外粗内细/外细内粗的双线（新材料裁掉了页面边框，按界面整页截图 p11 核对）；往返后双线保留，但度量基准由页面边缘改为正文，边框向内收缩 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#wordcraft) | 一般 | 部分 | 贝塞尔曲线变形为折线、直线起点圆点变为箭头、左右箭头变为右箭头、弧形箭头变为灰色矩形；往返后曲线变形、左右箭头与弧形箭头同样丢失 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#wordcraft) | 一般 | 部分 | 界面：第一行渐变与轮廓生效；拱形字有弧度但字形严重拉伸变形、笔画互相挤叠；波形字明显放大；往返后渐变与拱形恢复，但波形字被放大变平 |
| [C10-06 计算域与 IF 域](https://quirekit.github.io/docx-bench/probes/C10-06/index.md#wordcraft) | 一般 | 部分 | 计算结果与 IF 域正确；表头加粗未显示（非检查点）；往返后嵌套 IF 域结果“条件成立”变为“3” |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md#wordcraft) | 一般 | 部分 | 合并域名中的中文缺字，«收件人»等显示为乱码或空白；往返后称呼“先生”变为“女” |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#wordcraft) | 一般 | 部分 | 圈号画得比 Word 大约三成、相邻圈号相接；往返：带圈结构在，但圈号与字符的字号设置丢失，圈缩小、字符溢出圈外 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#wordcraft) | 一般 | 部分 | 合并字符内容完全未显示，只剩前后标点；往返：eq 域保留，但域内文字的 5 磅字号丢失，两行文字以正文字号重叠 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#wordcraft) | 冷门 | 部分 | 画布底色、边框、连接线与图片正确，但“开始”“结束”的终止符形状显示为圆角矩形；往返后形状同样变为圆角矩形 |

### 往返扣分项截图

*C07-05 斜线表头 · 往返 丢失 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C07/reopen/export/p08.webp)

*C01-07 突出显示与字符底纹 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C01/reopen/export/p07.webp)

*C04-06 项目符号 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C04/reopen/export/p06.webp)

*C05-09 文字水印与图片水印 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p15.webp)

*C08-05 预设形状与填充线条 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p05.webp)

*C08-12 VML 旧式形状 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p12.webp)

*C02-08 首字下沉与悬挂 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C02/reopen/export/p12.webp)

*C05-06 页面边框 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p11.webp)

*C08-06 自由曲线与箭头 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p06.webp)

*C08-10 艺术字 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p10.webp)

*C10-06 计算域与 IF 域 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p06.webp)

*C10-07 邮件合并域 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p07.webp)

*C14-02 带圈字符 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p02.webp)

*C14-05 合并字符 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p05.webp)

*C08-11 绘图画布 · 往返 部分 · 往返：WordCraft 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开WordCraft原样导出](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p11.webp)

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-wordcraft/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-wordcraft/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-wordcraft/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/mroffice-vs-wordcraft/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/euro-office-vs-wordcraft/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-wordcraft/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
