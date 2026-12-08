# LibreOffice 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/libreoffice/ · zh-CN: https://quirekit.github.io/docx-bench/products/libreoffice/index.md · en: https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md

标杆 · 总分第 5 名

- **测试版本**: 26.8.3（2026-12-05 至 2026-12-06 测试）
- **测试入口**: macOS 本地版
- **DOCX 读写**: 导入导出过滤器
- **项目地址**: [https://www.libreoffice.org/](https://www.libreoffice.org/)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) | **78.6** | 73.9 | 86.3 | 78.7 | 75.0 | 70.9 | 83.3 | 26.8.3 |

编辑入口最全（73 个常用探针 61 个可编辑）。显示上题注与交叉引用显示 “Error: Reference source not found”，脚注不按页重新编号，中文版式（标点挤压、禁则开关）不生效；往返有 9 项丢失、33 项部分。

结果只代表测试时的版本。LibreOffice 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（46 项未得满分，72 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#libreoffice) | 常用 | 错误 | 标点挤压未生效；关闭“允许标点溢出”与“按中文习惯控制首尾字符”两段仍按默认排；关闭自动调整的段仍加空；往返后这三处段落设置丢失 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#libreoffice) | 常用 | 错误 | 奇数页、偶数页分节符未按奇偶页处理：第 3 节落在偶数页、第 4 节落在奇数页（界面与 Word 界面同为三页，Word 界面隐藏空白页，判定依据为节所在页的奇偶）；往返后由 Word 重新排出空白页，但段末行被分散对齐、全文带行号 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#libreoffice) | 常用 | 缺失 | 两条斜线表头都未显示；导出后 Word 中斜线也丢失 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#libreoffice) | 常用 | 错误 | 题注章节号显示为“Error: Reference source not found”；往返后 Word 中显示“错误!文档中没有指定样式的文字” |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#libreoffice) | 常用 | 错误 | 图、表题注的交叉引用显示 Error: Reference source not found；往返后仍为错误文字 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#libreoffice) | 常用 | 错误 | 第二页未重新编号，显示④⑤；往返后脚注紧随正文排在页中，第二页仍为④⑤ |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#libreoffice) | 常用 | 错误 | 分段函数中对齐符“&”作为字面字符显示；往返后对齐丢失、改为左对齐 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#libreoffice) | 常用 | 错误 | 拼音只显示零散字母（如 n、ng、è），大部分拼音字符缺失；往返后拼音文字同样残缺 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#libreoffice) | 常用 | 偏差 | 点式着重号画在字上方（Word 在下方） |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#libreoffice) | 常用 | 偏差 | 缩进与层级正确；界面中大纲段落只有数字加粗，“大纲”“级：总体说明”等中文未加粗（Word 整行加粗）；导航窗格层级无法从界面截图核对 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#libreoffice) | 常用 | 偏差 | “切换属性示例”按切换属性显示为不加粗，与 Word 一致；但“标题 1＋直接格式”与“保留样式格式”中文未显示加粗；字体替换 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#libreoffice) | 常用 | 偏差 | 编号格式正确，但第一级“一、”后多出约 20 磅制表间隔，“总则”“职责”明显右移 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#libreoffice) | 常用 | 偏差 | 显示：第五级宋体●项目符号变成小圆点，图片符号略大；往返：图片项目符号放大约一倍、所在行距变大 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#libreoffice) | 常用 | 偏差 | 栏宽与分栏符正确，但扩散的行号压在两栏栏间文字上，且空的第三栏前多画一条分隔线 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#libreoffice) | 常用 | 偏差 | 汉字按 28 字/22 行网格排版，但西文数字未落入字符网格（“28字”“22行”挤在一起）；另有扩散的行号 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#libreoffice) | 常用 | 偏差 | “旋转 90 度”中文字符直立堆叠而非侧躺，数字“90”方向颠倒；往返后“竖排文字”变为整体旋转 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#libreoffice) | 常用 | 偏差 | 边框冲突正确，横条纹底纹显示为纯色 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#libreoffice) | 常用 | 偏差 | 星形双线边框显示为粗单线；往返后星形边框同样变为粗单线 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#libreoffice) | 常用 | 偏差 | 界面中浮动、链接与无边框文本框位置和续排正确，但浮动文本框内第一段“浮动文本框”未加粗；导出后 Word 中链接断开，第二个框为空 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#libreoffice) | 常用 | 偏差 | 浮动圆角矩形右移、阴影缺失，正文从其右侧也绕排；往返后矩形文本框移到右侧、阴影丢失 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#libreoffice) | 常用 | 偏差 | 饼图“产品丁：14%”标签放到扇区外上方（Word 在扇区内），其余扇区标签在扇区内换行显示；字体替换 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#libreoffice) | 常用 | 偏差 | 跨页续排生效，缺“（转下页）”；编号为带圈数字且延续上节（⑥⑦），应为每节重新编号的阿拉伯数字；往返后同样编号错误且通知丢失 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#libreoffice) | 常用 | 偏差 | 界面：格式修订以绿色加粗标示整段，原有红色斜体外观被覆盖 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#libreoffice) | 常用 | 偏差 | 行内分式未缩小、撑大行距，斜分式显示为上下分式；往返后斜分式变成上下分式 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md#libreoffice) | 常用 | 偏差 | 公式 (2) 的分式按显示尺寸放大，编号与公式行高变化 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#libreoffice) | 常用 | 偏差 | e 的上标中负号移入分子（-t/τ）；往返后同样改为 -t/τ，x+1 间距变化 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#libreoffice) | 常用 | 偏差 | 积分上下限改为上下方放置，n(n+1) 括号显示异常；往返后 lim 变斜体、二重积分缩为行内尺寸 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#libreoffice) | 常用 | 偏差 | 五种控件内容都在，复选框 ☒/☐ 正确（字符略小）；但格式文本中的“可含加粗”在界面中未显示加粗；控件灰色底纹为编辑器字段标记，不计 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#libreoffice) | 一般 | 错误 | 界面中首字悬挂仍显示成正文内下沉（未伸入左页边距，首字带灰色域底纹属界面标记）；往返后首字下沉与悬挂都变成段首大字 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#libreoffice) | 一般 | 错误 | 本节行号正确，但行号扩散到全文每一页并把页眉空行也计数；往返后 Word 中全文各节都带行号 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#libreoffice) | 一般 | 缺失 | 两页内容都顶端对齐，垂直对齐未生效；往返后 Word 中恢复居中与底端 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#libreoffice) | 一般 | 错误 | 栏定位框错位并与段落框重叠，字符定位框内文字未显示；往返后栏定位框错位 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#libreoffice) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#libreoffice) | 一般 | 错误 | 界面：第一行渐变缺失为纯红；拱形字弧度很小并紧贴第一行；波形字被放大、几乎无波形；往返后拱形与波形形状改变 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#libreoffice) | 一般 | 缺失 | 带圈字符未显示；往返后带圈字符丢失 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#libreoffice) | 一般 | 缺失 | 合并字符内容未显示；往返后内容丢失 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#libreoffice) | 一般 | 偏差 | 阴影与空心正确；阴文、阳文画成浅灰浮雕，与 Word 深色错位效果不同 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md#libreoffice) | 一般 | 偏差 | “强调字符样式”与“基于强调字符再加下划线”中文未显示加粗，颜色与下划线正确；链接样式“标题 2”加粗与字号正确 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#libreoffice) | 一般 | 偏差 | 标题行、汇总行、镶边行列、首列与末列着色和倾斜正确，但标题行、首列与汇总行中文未加粗（数字加粗正常） |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#libreoffice) | 一般 | 偏差 | 方向正确；按旋转后外框撑高行，表格布局与 Word 不同；往返后同样变化 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#libreoffice) | 一般 | 偏差 | 分隔线与续排正确，缺“（转下页）”，编号为带圈⑦–⑩；往返后编号同样错误且通知丢失 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md#libreoffice) | 一般 | 偏差 | 重复节表格三行成员正确，但表头“姓名/职责”在界面中未显示加粗；行高略紧 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#libreoffice) | 一般 | 偏差 | “关闭自动加空”一行仍加了空隙；往返后该行也被加空 |
| [C17-03 文档属性与自定义属性](https://quirekit.github.io/docx-bench/probes/C17-03/index.md#libreoffice) | 一般 | 偏差 | 关键词分隔符显示为逗号；导出丢失类别属性，关键词分隔符改变，自定义“页数上限”由整数变为浮点 |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md#libreoffice) | 一般 | 偏差 | 主题色与 Georgia/Verdana、中文黑体/楷体主题字体正确，但强调色行中文未加粗；往返后首段字距略有变化 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#libreoffice) | 冷门 | 偏差 | 段落方向、阿拉伯文连写、混排顺序与 RTL 表格列序正确，但表格单元格“1 第一列”显示为“第一列 1”；往返后同样为“第一列 1” |

### 显示扣分项截图

*C02-09 中文版式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p13.webp)

*C05-03 分节符类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p05.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p06.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p07.webp)

*C07-05 斜线表头 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p08.webp)

*C10-02 题注 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p02.webp)

*C10-03 交叉引用 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p03.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p02.webp)

*C13-04 矩阵与分段函数 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p04.webp)

*C14-01 拼音指南 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p01.webp)

*C01-09 着重号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p09.webp)

*C02-10 大纲级别 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p14.webp)

*C03-05 直接格式覆盖样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p05.webp)

*C04-02 中文编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p02.webp)

*C04-06 项目符号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p06.webp)

*C05-04 分栏 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p08.webp)

*C05-05 文档网格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p09.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p09.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p12.webp)

*C08-05 预设形状与填充线条 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p05.webp)

*C08-08 文本框与链接文本框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p08.webp)

*C08-12 VML 旧式形状 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p12.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p03.webp)

*C11-02 跨页续排的长脚注 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p03.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p04.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p05.webp)

*C12-02 格式修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p02.webp)

*C13-01 行内公式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p01.webp)

*C13-02 显示公式与公式编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p02.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p03.webp)

*C13-05 积分、求和与极限 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p05.webp)

*C15-01 内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p01.webp)

*C02-08 首字下沉与悬挂 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p12.webp)

*C05-07 行号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p11.webp)

*C05-08 页面垂直对齐 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p12.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p13.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p03.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p09.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p10.webp)

*C14-02 带圈字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p02.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p05.webp)

*C01-12 文字效果 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p12.webp)

*C03-03 字符样式与链接样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p03.webp)

*C03-04 表格样式与条件格式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p04.webp)

*C08-04 裁剪、旋转与翻转 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p04.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p08.webp)

*C15-02 重复节内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p02.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p02.webp)

*C17-03 文档属性与自定义属性 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p03.webp)

*C17-04 主题 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p04.webp)

*C16-01 从右到左段落与表格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p01.webp)

## 编辑扣分项（19 项未得满分，54 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#libreoffice) | 常用 | 不可用 | 斜线表头的斜线不显示，Table Properties → Borders 也没有斜线选项；表头文字可改（部门→单位），斜线删不了；导出核对：首格文字已改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条 |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md#libreoffice) | 常用 | 部分 | Format → Paragraph → Line Spacing：1.5 倍段改为 Fixed 20 磅，最小值段改为 Double，界面即时重排；导出核对：原1.5倍行 exact 400（要 exact 400），原最小值行 atLeast 400（要 auto 480） |
| [C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md#libreoffice) | 常用 | 部分 | Format → Paragraph → Text Flow：勾选 Keep with next paragraph、取消 Allow to split（段中不分页）、Insert 段前分页，界面即时分页；导出核对：与下段同页切换 1 处，段中不分页切换 1 处，新增段前分页 0 处 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#libreoffice) | 常用 | 部分 | Format → Paragraph → Asian Typography 可调标点间距；文档级“只压缩标点”在 Tools → Options → Asian Layout，属文档设置但入口在选项里；导出 settings.xml 不含 characterSpacingControl，文档级标点压缩丢失；导出核对：标点挤压未变（characterSpacingControl compressPunctuation→None，段落 topLinePunct 新增 0）；中西文自动加空有切换 1 处（关→开仅在显式写出属性时计）（另有 2 处关→开但属性被省略，可能是导出丢了属性，不计） |
| [C04-04 继续编号与重新开始](https://quirekit.github.io/docx-bench/probes/C04-04/index.md#libreoffice) | 常用 | 部分 | 右键 → List → Restart Numbering，继续编号的 4、5 改为从 1 重新开始；导出核对：该项 numId 15（列表 A 为 4），起始值 1；下一项 numId 4（下一项仍挂在原列表，会接续原编号而不是 2） |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#libreoffice) | 常用 | 部分 | 没有“分节符类型”入口：取消段落 Text Flow 的分页只能并入上一节（本节页面设置随之丢失），奇数页分节靠 Insert → More Breaks → Manual Break 选 Right Page 页面样式实现 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#libreoffice) | 常用 | 部分 | Format → Columns 把两栏改为三栏并把分隔线设为实线；cmd+shift+Enter 插入分栏符，后文转入下一栏；导出核对：栏数 2→3，分隔线 True→True，分栏符 1→2；已体现 三栏、分栏符 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#libreoffice) | 常用 | 部分 | Format → Watermark 不识别 Word 水印（文字为空，只能另加新水印）；要经导航窗格 Drawing objects 选中页眉里的水印形状，双击改字为“严禁外传”，图片水印同样选中后删除 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#libreoffice) | 常用 | 部分 | 点击首页页眉追加文字；Format → Page Style → Header 勾选 Same content on first page 关闭首页不同，首页改显示普通页眉；导出核对：首页页眉文字未改；首页不同已关闭（首页页眉在关闭首页不同后与普通页眉相同，改动未留存） |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md#libreoffice) | 常用 | 部分 | 导入后每节是独立页面样式，第二节页眉可直接修改且不影响第一节；没有“链接到前一节”开关，无法恢复链接；导出核对：第二节页眉与第一节不同（断开并修改了，但没有恢复链接） |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md#libreoffice) | 常用 | 部分 | 表格 → 属性 → 列改第 1 列宽度可行，拖动列边框未生效；表格 → 大小 → 最佳列宽按内容一次性调宽，没有持续的“根据内容调整”开关，导出仍为 tblLayout fixed；导出核对：列宽 [1200, 3000, 4826]→[3059, 2068, 3899]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#libreoffice) | 常用 | 部分 | 表格 → 插入 → 在之后插入列可行，但各行新单元格位置不齐；表格菜单与右键“删除”只有行、列、表格，没有删除单元格；导出核对：网格列数 6→8；消失的单元格 无；已体现 插入一列，缺 删除一个单元格 |
| [C08-01 嵌入型图片](https://quirekit.github.io/docx-bench/probes/C08-01/index.md#libreoffice) | 常用 | 部分 | 拖动行内小图角点放大到 1.60×1.20 cm；右键 → 替换…换成绿色图片，保持 12×9 cm；导出核对：图片已换图，但尺寸未变 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#libreoffice) | 常用 | 部分 | 插入 → 题注（类别“表”，按 1 级章节编号）插入“表 2-2: 新增表格”，后续题注顺延为 2-3、2-4；但原题注的 STYLEREF 章节号显示 Error: Reference source not found，设章节编号后原题注又多出一段“2-”，新题注左对齐、用冒号分隔，与原题注格式不一致；导出核对：“表”题注 3→4 个，序号 [1, 2, 3, 4]；题注显示错误文字 图 Error: Reference s |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#libreoffice) | 常用 | 部分 | 插入 → 脚注和尾注 → 脚注，新脚注编为 2，后续顺延为 3、4；工具 → 脚注和尾注设置改编号格式，界面显示 1, 2, 3，但导出为 decimalFullWidth（全角数字）；每页重新编号在打开时已变成按节（未编辑导出同样如此） |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#libreoffice) | 常用 | 部分 | 右键 → 接受修订接受“改为加粗”的格式修订，文字保留加粗、修订标记消失；导出核对：字符格式修订剩余 0 处；{'这几个字改为加粗': '已接受', '这几个字改为红色斜体': '已接受'}；其余字符格式修订也已消失（被一并接受或导出丢失） |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#libreoffice) | 常用 | 部分 | 批注右键 → 回复批注、已解决会话可用，导出回复挂在第一条批注下、整串 done=1；但回复正文被自动加上“Reply to 审阅者丁 (2026/03/06, 16:30): …”引用，作者与内容都不是被回复的批注 |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md#libreoffice) | 常用 | 部分 | 旧式公式对象可选中，剪切粘贴可移到行尾（拖动只改垂直偏移）；对象只带预览图，不能修改公式内容 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#libreoffice) | 常用 | 部分 | 格式 → 注音对话框把“长”的注音改为 cháng；对话框无字号，只能改注音字符样式，全部注音一起变为 8 磅；原注音由多段文字组成，导入后只剩最后一段，导出同样丢失（编辑前已有）；导出核对：拼音 11→11 处；新的拼音文字 ['n', 'n', 'n']；新的拼音字号（半磅）['16']；同时有多处拼音文字改变，像是导出把原拼音改坏了 |

### 编辑扣分项截图

*C07-05 斜线表头 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-after.webp)

*C02-03 行距 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-after.webp)

*C02-07 分页控制 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-after.webp)

*C02-09 中文版式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-after.webp)

*C04-04 继续编号与重新开始 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-04-after.webp)

*C05-03 分节符类型 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-after.webp)

*C05-04 分栏 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-after.webp)

*C05-09 文字水印与图片水印 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-after.webp)

*C06-01 首页不同 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-after.webp)

*C06-03 链接到前一节与断开 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-after.webp)

*C07-07 固定列宽与根据内容调整 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-07-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-after.webp)

*C08-01 嵌入型图片 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-01-after.webp)

*C10-02 题注 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-after.webp)

*C11-01 脚注编号格式与每页重新编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-after.webp)

*C12-02 格式修订 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-after.webp)

*C12-05 批注、回复与已解决 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-after.webp)

*C13-06 旧式公式对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-after.webp)

*C14-01 拼音指南 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-after.webp)

## 往返扣分项（42 项未得满分，75 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#libreoffice) | 常用 | 丢失 | 两条斜线表头都未显示；导出后 Word 中斜线也丢失 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#libreoffice) | 常用 | 丢失 | 界面中浮动、链接与无边框文本框位置和续排正确，但浮动文本框内第一段“浮动文本框”未加粗；导出后 Word 中链接断开，第二个框为空 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#libreoffice) | 常用 | 丢失 | 题注章节号显示为“Error: Reference source not found”；往返后 Word 中显示“错误!文档中没有指定样式的文字” |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#libreoffice) | 常用 | 丢失 | 图、表题注的交叉引用显示 Error: Reference source not found；往返后仍为错误文字 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#libreoffice) | 常用 | 丢失 | 拼音只显示零散字母（如 n、ng、è），大部分拼音字符缺失；往返后拼音文字同样残缺 |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#libreoffice) | 常用 | 部分 | 显示正确；往返后“仅字下划线”变成连续下划线 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#libreoffice) | 常用 | 部分 | 显示正确；往返后段间横线只剩一部分（第 1、2 段之间横线丢失） |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#libreoffice) | 常用 | 部分 | 标点挤压未生效；关闭“允许标点溢出”与“按中文习惯控制首尾字符”两段仍按默认排；关闭自动调整的段仍加空；往返后这三处段落设置丢失 |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md#libreoffice) | 常用 | 部分 | 显示正确；往返后“无基准样式段落”的字距与断行变为普通正文的样子 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#libreoffice) | 常用 | 部分 | 显示：第五级宋体●项目符号变成小圆点，图片符号略大；往返：图片项目符号放大约一倍、所在行距变大 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#libreoffice) | 常用 | 部分 | “旋转 90 度”中文字符直立堆叠而非侧躺，数字“90”方向颠倒；往返后“竖排文字”变为整体旋转 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#libreoffice) | 常用 | 部分 | 显示正确；往返后右对齐表格向右超出右边距约 9 像素 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#libreoffice) | 常用 | 部分 | 星形双线边框显示为粗单线；往返后星形边框同样变为粗单线 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#libreoffice) | 常用 | 部分 | 浮动圆角矩形右移、阴影缺失，正文从其右侧也绕排；往返后矩形文本框移到右侧、阴影丢失 |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md#libreoffice) | 常用 | 部分 | 往返后目录条目丢失点状前导符与右对齐页码 |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md#libreoffice) | 常用 | 部分 | 往返后内部链接文字“返回第 1 章”变成“返回第 1 1” |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#libreoffice) | 常用 | 部分 | 第二页未重新编号，显示④⑤；往返后脚注紧随正文排在页中，第二页仍为④⑤ |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#libreoffice) | 常用 | 部分 | 跨页续排生效，缺“（转下页）”；编号为带圈数字且延续上节（⑥⑦），应为每节重新编号的阿拉伯数字；往返后同样编号错误且通知丢失 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#libreoffice) | 常用 | 部分 | 往返后节末尾注 i、ii 被移到文档末尾 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#libreoffice) | 常用 | 部分 | 行内分式未缩小、撑大行距，斜分式显示为上下分式；往返后斜分式变成上下分式 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#libreoffice) | 常用 | 部分 | e 的上标中负号移入分子（-t/τ）；往返后同样改为 -t/τ，x+1 间距变化 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#libreoffice) | 常用 | 部分 | 分段函数中对齐符“&”作为字面字符显示；往返后对齐丢失、改为左对齐 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#libreoffice) | 常用 | 部分 | 积分上下限改为上下方放置，n(n+1) 括号显示异常；往返后 lim 变斜体、二重积分缩为行内尺寸 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#libreoffice) | 一般 | 丢失 | 界面中首字悬挂仍显示成正文内下沉（未伸入左页边距，首字带灰色域底纹属界面标记）；往返后首字下沉与悬挂都变成段首大字 |
| [C10-06 计算域与 IF 域](https://quirekit.github.io/docx-bench/probes/C10-06/index.md#libreoffice) | 一般 | 丢失 | 计算结果与 IF 域正确；表头与“域代码示例：”加粗未显示（非检查点）；往返后嵌套 IF 域结果变为“3”和“FORMULA” |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#libreoffice) | 一般 | 丢失 | 带圈字符未显示；往返后带圈字符丢失 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#libreoffice) | 一般 | 丢失 | 合并字符内容未显示；往返后内容丢失 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#libreoffice) | 一般 | 部分 | 本节行号正确，但行号扩散到全文每一页并把页眉空行也计数；往返后 Word 中全文各节都带行号 |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md#libreoffice) | 一般 | 部分 | 显示正确；往返后第二个表格右移、环绕换行位置变化 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#libreoffice) | 一般 | 部分 | 栏定位框错位并与段落框重叠，字符定位框内文字未显示；往返后栏定位框错位 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#libreoffice) | 一般 | 部分 | 方向正确；按旋转后外框撑高行，表格布局与 Word 不同；往返后同样变化 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#libreoffice) | 一般 | 部分 | 界面：第一行渐变缺失为纯红；拱形字弧度很小并紧贴第一行；波形字被放大、几乎无波形；往返后拱形与波形形状改变 |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md#libreoffice) | 一般 | 部分 | 域结果与格式正确；文件名域显示截图时打开的副本名“benchui-C10-350000.docx”（测试环境所致，不计）；关键词分隔符显示为“,”（Word 为“;”）；往返后关键词属性分隔符由“;”变为“,” |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md#libreoffice) | 一般 | 部分 | 合并域显示正确；“域代码示例：”加粗未显示（非检查点）；往返后称呼由“先生”变为“女” |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#libreoffice) | 一般 | 部分 | 分隔线与续排正确，缺“（转下页）”，编号为带圈⑦–⑩；往返后编号同样错误且通知丢失 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#libreoffice) | 一般 | 部分 | 显示正确；往返后花括号组被拆成两段（ABCD 与“双行”分开） |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#libreoffice) | 一般 | 部分 | 文本框与整节竖排均正确；往返后文本框下方说明段变成分散对齐 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#libreoffice) | 一般 | 部分 | “关闭自动加空”一行仍加了空隙；往返后该行也被加空 |
| [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md#libreoffice) | 一般 | 部分 | 页面内容一致；导出丢失只读推荐（writeProtection recommended），并新增“标记为最终”自定义属性 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md#libreoffice) | 一般 | 部分 | 显示与 Word 一致；导出丢失 spaceForUL、doNotLeaveBackslashAlone、useFELayout 兼容选项，Word 中外观未见变化 |
| [C17-03 文档属性与自定义属性](https://quirekit.github.io/docx-bench/probes/C17-03/index.md#libreoffice) | 一般 | 部分 | 关键词分隔符显示为逗号；导出丢失类别属性，关键词分隔符改变，自定义“页数上限”由整数变为浮点 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#libreoffice) | 冷门 | 部分 | 段落方向、阿拉伯文连写、混排顺序与 RTL 表格列序正确，但表格单元格“1 第一列”显示为“第一列 1”；往返后同样为“第一列 1” |

### 往返扣分项截图

*C07-05 斜线表头 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p08.webp)

*C08-08 文本框与链接文本框 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p07.webp)

*C10-02 题注 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p02.webp)

*C10-03 交叉引用 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*C14-01 拼音指南 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p01.webp)

*C01-03 下划线类型 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C01/reopen/export/p03.webp)

*C02-06 段落边框与底纹 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p06.webp)

*C02-09 中文版式 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p13.webp)

*C03-02 文档默认格式与正文样式 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C03/reopen/export/p02.webp)

*C04-06 项目符号 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C04/reopen/export/p06.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p09.webp)

*C07-10 表格对齐与缩进 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p13.webp)

*C08-05 预设形状与填充线条 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

*C08-12 VML 旧式形状 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p11.webp)

*C10-01 目录 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*C10-04 超链接与书签 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p04.webp)

*C11-01 脚注编号格式与每页重新编号 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p01.webp)

*C11-02 跨页续排的长脚注 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p03.webp)

*C11-03 尾注位置 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p06.webp)

*C13-01 行内公式 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p01.webp)

*C13-03 分式、根式、上下标 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p03.webp)

*C13-04 矩阵与分段函数 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p04.webp)

*C13-05 积分、求和与极限 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p05.webp)

*C02-08 首字下沉与悬挂 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p12.webp)

*C10-06 计算域与 IF 域 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p06.webp)

*C14-02 带圈字符 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p02.webp)

*C14-05 合并字符 · 往返 丢失 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p05.webp)

*C05-07 行号 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C05/reopen/export/p12.webp)

*C07-08 浮动表格与文字环绕 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p11.webp)

*C08-03 定位基准 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p03.webp)

*C08-04 裁剪、旋转与翻转 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

*C08-10 艺术字 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p09.webp)

*C10-05 日期与文档属性域 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p05.webp)

*C10-07 邮件合并域 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p07.webp)

*C11-04 脚注分隔线与续接分隔线 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p07.webp)

*C14-04 双行合一 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p04.webp)

*C14-06 竖排文字 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p03.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p02.webp)

*C17-01 限制编辑与只读推荐 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p01.webp)

*C17-02 兼容模式 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p02.webp)

*C17-03 文档属性与自定义属性 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p03.webp)

*C16-01 从右到左段落与表格 · 往返 部分 · 往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p01.webp)

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-libreoffice/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-libreoffice/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-libreoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-euro-office/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-onlyoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
