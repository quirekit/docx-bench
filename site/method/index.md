# 测评方法与计分

> HTML: https://quirekit.github.io/docx-bench/method/ · zh-CN: https://quirekit.github.io/docx-bench/method/index.md · en: https://quirekit.github.io/docx-bench/en/method/index.md

## 常用、一般、冷门分别是哪些

每个探针按真实文档里出现的频率标一个权重。下面列出每一档的全部探针，点进去能看到这个探针在各产品里的截图和判定。

### 常用（权重 3，73 个）

日常公文、合同、论文、报告里几乎都会出现的格式，例如中西文字体、行距、缩进、编号、表格合并、页眉页码、脚注、修订。

- [C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md) · 字符格式
- [C01-02 字号与中文字号名](https://quirekit.github.io/docx-bench/probes/C01-02/index.md) · 字符格式
- [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md) · 字符格式
- [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md) · 字符格式
- [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) · 字符格式
- [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md) · 字符格式
- [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) · 字符格式
- [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md) · 段落
- [C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md) · 段落
- [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md) · 段落
- [C02-04 段前段后](https://quirekit.github.io/docx-bench/probes/C02-04/index.md) · 段落
- [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md) · 段落
- [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) · 段落
- [C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md) · 段落
- [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) · 段落
- [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md) · 段落
- [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md) · 样式
- [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md) · 样式
- [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) · 样式
- [C04-01 多级列表](https://quirekit.github.io/docx-bench/probes/C04-01/index.md) · 编号与列表
- [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md) · 编号与列表
- [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md) · 编号与列表
- [C04-04 继续编号与重新开始](https://quirekit.github.io/docx-bench/probes/C04-04/index.md) · 编号与列表
- [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md) · 编号与列表
- [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) · 编号与列表
- [C05-01 纸张与方向混排](https://quirekit.github.io/docx-bench/probes/C05-01/index.md) · 页面与分节
- [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md) · 页面与分节
- [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) · 页面与分节
- [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md) · 页面与分节
- [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) · 页面与分节
- [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) · 页面与分节
- [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md) · 页眉页脚与页码
- [C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md) · 页眉页脚与页码
- [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md) · 页眉页脚与页码
- [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md) · 页眉页脚与页码
- [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md) · 页眉页脚与页码
- [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md) · 页眉页脚与页码
- [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) · 页眉页脚与页码
- [C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md) · 表格
- [C07-02 跨页重复标题行](https://quirekit.github.io/docx-bench/probes/C07-02/index.md) · 表格
- [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md) · 表格
- [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) · 表格
- [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md) · 表格
- [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md) · 表格
- [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md) · 表格
- [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md) · 表格
- [C08-01 嵌入型图片](https://quirekit.github.io/docx-bench/probes/C08-01/index.md) · 图片与绘图
- [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md) · 图片与绘图
- [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) · 图片与绘图
- [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md) · 图片与绘图
- [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) · 图片与绘图
- [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) · 图表
- [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) · 图表
- [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md) · 图表
- [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md) · 域与引用
- [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md) · 域与引用
- [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md) · 域与引用
- [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md) · 域与引用
- [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md) · 脚注与尾注
- [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) · 脚注与尾注
- [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md) · 脚注与尾注
- [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md) · 审阅
- [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md) · 审阅
- [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md) · 审阅
- [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md) · 审阅
- [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md) · 公式
- [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md) · 公式
- [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md) · 公式
- [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) · 公式
- [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md) · 公式
- [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md) · 公式
- [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md) · 中文特殊排版
- [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md) · 控件与对象

### 一般（权重 2，44 个）

部分文档会用到的格式，例如首字下沉、文字效果、链接文本框、SmartArt、旧式域。

- [C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md) · 字符格式
- [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md) · 字符格式
- [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md) · 字符格式
- [C01-11 全部大写与小型大写字母](https://quirekit.github.io/docx-bench/probes/C01-11/index.md) · 字符格式
- [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md) · 字符格式
- [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md) · 字符格式
- [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md) · 段落
- [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md) · 样式
- [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md) · 样式
- [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md) · 编号与列表
- [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md) · 页面与分节
- [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md) · 页面与分节
- [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md) · 页面与分节
- [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md) · 页面与分节
- [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md) · 表格
- [C07-04 嵌套表格](https://quirekit.github.io/docx-bench/probes/C07-04/index.md) · 表格
- [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md) · 表格
- [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md) · 图片与绘图
- [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) · 图片与绘图
- [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md) · 图片与绘图
- [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md) · 图片与绘图
- [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md) · 图片与绘图
- [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md) · 图片与绘图
- [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md) · 图表
- [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) · 域与引用
- [C10-06 计算域与 IF 域](https://quirekit.github.io/docx-bench/probes/C10-06/index.md) · 域与引用
- [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md) · 域与引用
- [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) · 域与引用
- [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) · 脚注与尾注
- [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md) · 审阅
- [C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md) · 审阅
- [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md) · 中文特殊排版
- [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) · 中文特殊排版
- [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md) · 中文特殊排版
- [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md) · 中文特殊排版
- [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) · 中文特殊排版
- [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) · 控件与对象
- [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) · 控件与对象
- [C15-04 嵌入 Excel 对象](https://quirekit.github.io/docx-bench/probes/C15-04/index.md) · 控件与对象
- [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md) · 国际化
- [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md) · 文档级设置
- [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md) · 文档级设置
- [C17-03 文档属性与自定义属性](https://quirekit.github.io/docx-bench/probes/C17-03/index.md) · 文档级设置
- [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md) · 文档级设置

### 冷门（权重 1，4 个）

很少遇到但出现时不能错的特性，例如绘图画布、从右到左文字、复杂文字、嵌入字体。

- [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) · 图片与绘图
- [C15-05 嵌入字体](https://quirekit.github.io/docx-bench/probes/C15-05/index.md) · 控件与对象
- [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) · 国际化
- [C16-03 复杂文字](https://quirekit.github.io/docx-bench/probes/C16-03/index.md) · 国际化

## 判定等级

| 维度 | 满分 | 半分 | 零分 | 不计分 |
| --- | --- | --- | --- | --- |
| 显示：打开后的样子与 Word 是否一致 | 正确 | 偏差 看得出不同但不影响理解 | 错误 缺失 | 待复核（探针本身未做好） |
| 编辑：能否在界面里完成该探针的编辑操作 | 可编辑 | 部分 只完成一部分，或导出丢了改动 | 仅保留 能显示不能改 受损 不可用 | — |
| 往返：保存后用 Word 打开是否完好 | 保留 | 部分 | 丢失 损坏 无法导出 | — |

页数不同、分页位置前后移动只记录不扣分；字体缺失造成的字形替换单独注明，不算排版错误。往返分“原样”（打开后直接保存）和“编辑后”（改过再保存）两次，各占该探针往返权重的一半。

## 计分公式

1. 每个探针的权重：常用 3、一般 2、冷门 1。
2. 维度得分 = Σ(权重 × 等级分) ÷ Σ(权重) × 100，等级分为满分 1、半分 0.5、零分 0；不计分的探针不进分子也不进分母。
3. 编辑只比较所有产品都测过的 73 个常用探针，保证各家分母一致。界面判“可编辑”、但导出的 DOCX 里改动只带出一部分或没有的，按“部分”计。
4. 总分 = 显示 × 0.5 + 编辑 × 0.3 + 往返 × 0.2。显示最重，因为打开就错的文件后面都无从谈起。

权重与 5:3:2 是本测评自定的口径。我们同时公开不加权的原始计数和逐项数据，读者可以按自己的口径重算。

## 完整方法

本测评回答一个问题：**一份真实的 Word 文档交给某个编辑器，能不能正确显示、正常编辑、保存后在 Word 里依然完好。** 所有测试文件、操作步骤、截图和原始结果都公开，任何人可以用同一批文件复测。

## 1. 测评对象

以 Microsoft Word 为参考。产品分三层：专业标杆代表成熟办公内核的水位，是对照线而非对手；同类对比是这一轮新出现的开源与 AI 编辑器， 是测评主体。产品清单、版本、测试入口和授权说明见 [products/](https://github.com/quirekit/docx-bench/blob/main/products/README.zh-CN.md)。

| 层次 | 产品 |
| --- | --- |
| 参考 | Microsoft Word（Mac 本地版） |
| 专业标杆 | WPS（桌面版 + WPS 网页版）、ONLYOFFICE、LibreOffice、永中 Office |
| 同类对比 | ArtCraft WordCraft、GenOffice、MROffice（MRNote）、JitWord、Univer、OfficeCLI、docx-editor、QuireKit Classic |
| 内核溯源 | ElyOffice（LibreOfficeKit）、Euro-Office（ONLYOFFICE 分支）等复用成熟内核的产品：查明内核来源，抽样复测与原内核是否一致 |

**内核溯源**：每个产品都写明编辑模型与 DOCX 读写由谁完成（自研、复用成熟内核、转换库或未开源组件），依据是公开源码、 依赖清单和官方文档，逐条附出处。复用成熟内核的产品只抽样复测，结论写成“与某内核一致 / 不一致”。

**未纳入的产品**：许可不允许用于基准测试的产品（如 SuperDoc 的 DOCX 引擎）不纳入本测评。

QuireKit 由本仓库作者开发。为避免“自己出题自己判卷”：测试文件先于测评定稿并公开；判定标准逐条写死在文件元数据里； QuireKit 的失败与其他产品的失败用同一格式记录、同样公开；欢迎各厂商按同一流程复核并提交更正。

**探针范围**：探针由 AI 按我们给定的范围设计和执行，选的是市面上最常用的功能，以及多数人碰到过的冷门操作。我们无法还原 Word 的全部边缘情况，探针也可能不完整；得分只代表产品在已有探针上的表现，不等于完整的 DOCX 兼容性。

## 2. 测试文件

分三层。**公开集**进入本仓库并随仓库开源；**内部集**只在本机运行，只公开汇总数字，不公开文件。公开集又按用途分为回归集与留出集，对外分数只取留出集，见 2.5。

### 2.1 特性探针（公开）

每个 Word 特性一个探针，按类别组成探针文档：一份文档覆盖一类特性，每个探针独占一页，页首写探针编号和判定要点， 截图即可归因到具体特性。探针文档用 Microsoft Word 制作并保存，保证 XML 是 Word 真实写法；同时保存 Word 页面视图的逐页界面截图作为显示的参考答案，Word 导出的 PDF 作为往返与导出 PDF 两项的参考。 特性清单见 `documents/probes/catalog.yaml`。

### 2.2 真实场景综合文档（公开）

覆盖真实使用场景，每份文档同时使用大量特性，检验特性叠加后的分页、引用与排版：

| 场景 | 来源原则 |
| --- | --- |
| 党政机关公文 | 国家机关公开发布的公文（著作权法第五条，不适用著作权保护），选不含个人信息的文件；另按 GB/T 9704 自制一份完整版式样例（虚构机关名） |
| 学位论文 / 期刊论文 | 采用 CC BY 等允许再分发的论文与公开的高校、期刊模板；不满足许可的只进内部集 |
| 合同、招投标文件 | 自制，结构对照真实文件（目录、多级编号、表格、签章页、附件） |
| 技术手册、财务报告、试卷、简历、宣传册 | 自制，分别侧重多级编号与题注、大表格与图表、复杂图文与题号、浮动对象、图文环绕 |

### 2.3 开源边界样本（公开）

从 LibreOffice（MPL-2.0）、Apache POI（Apache-2.0）、Open XML SDK（MIT）的测试文件中挑选，保留原许可证与出处。 这些文件多来自真实 bug 报告，用来检验畸形与边界写法。

### 2.4 内部集（不公开文件）

本机语料库约 3,900 份真实 DOCX（公网文档、真实合同与公文、用户样本）。版权和隐私不允许公开，只公开抽样方法与汇总数字。 内部集主要用于 QuireKit 自身的改进与回归。

### 2.5 回归集与留出集

本测评的作者同时开发参测产品 QuireKit Classic，Classic 也照着探针反复修过问题。在 Classic 修过的文件上给它打分，测到的是“修过的题”，而不是陌生文档上的真实水平。所以测试文件按用途分成两组：

| 组别 | 文件 | 用途 |
| --- | --- | --- |
| 回归集 | `documents/probes`（特性探针）、`documents/composite`（GW/PA 综合文档）以及往轮公布过的留出集 | 开发自查：定位缺陷、验证修复、防止退化。所有产品都可以在上面跑，结果不进入对外分数 |
| 留出集 | `documents/holdout`（每轮一批约 30 份真实 DOCX） | 对外公布的总分、各维度得分和排名**只取自留出集** |

留出集的规则（详见 [documents/holdout/README.md](https://github.com/quirekit/docx-bench/blob/main/documents/holdout/README.md)）：

- **开发期间不接触**：修复 Classic 时不得打开、渲染或引用留出集文件及其 Word 参考页，也不得把它们放进 QuireKit 的夹具、语料库或文档。
- **冻结后测评**：只在冻结版本的正式测评轮里渲染判定。先记下各产品的版本或提交号，再处理留出集；判定完成前不为留出集改动被测版本。
- **每轮替换**：结果公布后，这批文件转入回归集，下一轮整体换成新收集的一批。新一批与 QuireKit 语料库和以往各批比对 sha256，确认不重复。
- **来源规范**与综合文档相同：国家机关公开公文（著作权法第五条）和以 CC BY 发布的论文、报告、模板、表单。来源 URL、许可依据、sha256 和特性逐份记入 manifest，并排除含个人信息的文件。

Classic 照常用回归集补功能。回归集分数可以随报告附上，供读者看到开发进展，但要标明“回归集，开发者修过”，不与留出集分数合并。

## 3. 测评维度

每个探针在每个产品上判三项，综合文档另加整体指标。三项的轻重见 3.5。

### 3.1 显示

与 Word 编辑界面（页面视图）的截图对照。

| 等级 | 含义 |
| --- | --- |
| 正确 | 判定要点全部满足 |
| 偏差 | 特性生效，但位置、尺寸、间距等可见地不同 |
| 错误 | 显示成别的样子，或影响到周围内容 |
| 缺失 | 内容或特性没有显示 |

### 3.2 编辑

在产品界面里修改探针的特性本身，而不只是在它旁边打字。每个探针的操作写在 catalog 的 `op`，例如把四周型环绕改为上下型、修改图表数据、接受一处修订、修改带圈字符的文字。

| 等级 | 含义 |
| --- | --- |
| 可编辑 | 界面里有入口，能完成操作，结果正确 |
| 部分 | 只能完成部分操作，或要绕路（例如只能删掉重建、只能改源码） |
| 仅保留 | 显示正确，可以在周围编辑文字，但不能修改特性本身 |
| 受损 | 操作或编辑附近内容后特性被破坏 |
| 不可用 | 不能编辑，或整篇变成只读预览 |

判定依据是操作前后的界面截图（存为 `<产品>/<文件>/edit/<探针>-before.png` 与 `-after.png`）。操作完成后导出一次 DOCX，由 Word 打开核对改动是否保留；改动在界面上生效但导出丢失的，降为“部分”并写进说明。 显示为“缺失”的探针仍要测：产品没显示的特性通常也无法编辑，记“不可用”。 WPS 桌面版是 Word 之外最成熟的编辑内核，编辑维度不逐项实测，按全部“可编辑”计分；WPS 网页版照常实测。

### 3.3 往返

每份文件做两次导出：**原样导出**（打开后不编辑直接保存为 DOCX）和**局部编辑导出**（只在第一段末尾输入“【已编辑】”）。导出文件用 Word 打开：

| 等级 | 含义 |
| --- | --- |
| 保留 | Word 中显示与原文件一致，局部编辑只改了目标位置 |
| 部分 | 特性还在但有变化 |
| 丢失 | 特性或内容丢失 |
| 损坏 | Word 提示修复或无法打开 |
| 无法导出 | 产品不能导出 DOCX，或只能导出其他格式 |

另用 XML 语义比较脚本统计原样导出与原文件的部件等价率，作为辅助数字。

局部编辑只在第一段末尾改一处，测的是“小改之后其余内容会不会丢”；保留原始文件包、只重写被改部分的产品在这一维容易拿满分。大范围编辑后改动是否写进文件，由编辑维度的 XML 断言核对（3.2）。 局部编辑没有进入导出文件时，编辑导出这一半不判保留：查明是产品丢了改动的记丢失，否则记待复核并补测。脚本未能导出的文件同样先记待复核，补测后再计分。

### 3.4 综合文档的整体指标

- 页数与 Word 的差异，逐页对照截图；页数本身只作记录，不单独判为缺陷（见 4 节）；
- 目录、交叉引用、页码等引用是否正确；
- 打开耗时、编辑卡顿（大文档另测峰值内存与输入延迟）；
- 往返后 Word 是否提示修复。

### 3.5 维度的轻重与计分

用户导入文档后的感受依次是：样子变没变、内容和位置对不对；能不能改；导出会不会丢。报告按这个顺序排列维度，总分按 5 : 3 : 2 合成：

| 维度 | 权重 | 用户的不可接受点 |
| --- | --- | --- |
| 显示 | 50% | 样子变了、内容没显示、位置不对 |
| 编辑 | 30% | 看得到却改不了 |
| 往返 | 20% | 导出后丢东西或文件损坏 |

打开耗时、性能、导出 PDF 等其他指标单独列出，不计入总分。

**显示的取图口径**：显示只看编辑界面截图，这是用户打开文档时看到的样子；参考答案 Word 也一样，取页面视图的界面截图。 任何产品的显示都不用 PDF 或打印输出：导出的 PDF 常与界面不同（行距放大、复杂文字不成形、字体回退、底纹丢失）， 修订与批注、隐藏文字、页面背景等也不输出。网页产品与 ONLYOFFICE（本地 Docs 网页编辑器）截网页编辑界面； Word、WPS、LibreOffice、Euro-Office、WordCraft 桌面端在页面视图中逐页截编辑界面，关闭拼写检查波浪线，审阅标记按各产品默认显示。 OfficeCLI 没有编辑界面，显示取它自带的 HTML 预览，与其他产品的界面不完全可比。

**导出 PDF**：各产品用自己的“导出 PDF”功能输出，与 Word 导出的 PDF 对照，另查文字能否提取、字体是否嵌入、超链接与书签是否保留。 PDF 只用于这一项，单独公布，不计入总分。

每个维度内，探针按 catalog 的 `weight` 加权（3 常用、2 一般、1 冷门）。权重由三项依据取最高档得出（明细见 `documents/probes/weights-draft.zh-CN.md`，脚本 `tools/weights/draft.py`）： 抽样——真实来源中文文档（公共机构网站、Common Crawl 的 gov.cn/edu.cn/org.cn、真实公文，测试套件与导出产物除外）里的出现率，10% 以上记 3、2% 以上记 2；标准——Word 与 WPS 功能区一键可达的功能至少记 2；场景——论文、公文、合同、报告、简历、试卷、表单这些场景要用到的功能记 3，次要用途记 2。 显示：正确 1、偏差 0.5、错误与缺失 0。编辑：可编辑 1、部分 0.5、其余 0，只计各产品都测过的常用探针，参与比较的探针数随结果公布。往返：保留 1、部分 0.5、其余 0，原样导出与局部编辑导出各占一半。待复核的项不计入分子和分母。 总分之外同时公布各维度得分和三档得分，避免单一总数掩盖产品的取向。

## 4. 环境与公平性

- 参考基准：Microsoft Word for Mac（版本记在每次结果的 `environment.json`，本轮为 16.115.2）。“正确”指与 Word 打开后的样子一致， 而不是符合 OOXML 规范：用户心中文档“本来的样子”就是 Word 显示的样子，即便某产品更贴合规范，只要与 Word 不同也记为差异。 Mac 版与 Windows 版的排版核心相同，主要差别在字体环境（Mac 缺少仿宋_GB2312、方正小标宋等公文字体）；参考页上的字体替换在判定说明中注明。 Word 自身的兼容特例（如兼容模式）按 Word 实际表现判定，并在探针说明中标出。
- 计分规则（偏差记半分、三档权重、维度 5 : 3 : 2）是本测评自定的口径，报告同时公布不加权的原始计数，读者可按自己的口径重算。
- 固定日期、产品版本、操作系统、浏览器版本与字体环境，写入每次结果的 `environment.json`。
- 字体：文件使用真实文档常见字体（宋体、黑体、仿宋、楷体、方正小标宋、Times New Roman、Calibri 等）。 产品缺字体导致的字形替换单独记为“字体替换”，不把字形差异算作排版错误；但因字宽变化引起的分页差异照常记录。
- 分页与页数：同一文件在不同排版引擎里行高、字宽、断行规则的细小差异都会改变分页， 同一厂商的桌面版与网页版也常常不同。页数不同、分页位置前后移动几行，只记录、不判缺陷； 只有分页导致具体错误时才判，例如表格跨页丢标题行、“段中不分页/与下段同页”失效、内容溢出页面或被裁掉、页眉页脚与页码错位。
- Word 与 WPS 显示不一致时，以 Word 为参考，WPS 的差异照常记录。
- 在线产品使用作者注册的普通账号，免费版能用的功能按免费版测；需付费或试用的功能注明版本。
- 上传到在线产品的只有公开集文件。

## 5. 证据与复现

每个产品、每份文件的证据保存在 `results/<日期>/<产品>/<文件>/`：

- `ui/`：编辑界面逐页截图，显示判定的依据（网页产品存于 `pages/`；桌面产品的 `pages/` 是导出 PDF 的渲染，只用于导出 PDF 一项）；
- `export.docx`、`export-edited.docx`：导出文件；
- `word-reopen/`：导出文件由 Word 打开后的逐页渲染，与 Word 参考的 PDF 渲染同一路径，只用于往返；
- `verdict.json`：逐探针判定与备注。

脚本放在 `tools/`：桌面编辑器逐页截界面（`tools/ui/`），Word、WPS、LibreOffice 本地出 PDF，截图对齐与差异图，XML 语义比较，汇总报表生成。

## 6. 改进闭环

测评对 QuireKit 同时是验收标准：QuireKit 的每个非“正确 / 保留”结果都记入缺陷台账，修复后用同一批文件复测， 在结果中保留每轮的变化。公开报告以发布时的最新一轮为准，并给出历史轮次。 缺陷台账与修复复测只用回归集；留出集上的结果在公布之后才允许进入台账，届时这批文件已转入回归集。

## 判定细则

逐项判定按本细则执行，等级定义见 [测评方法](https://github.com/quirekit/docx-bench/blob/main/METHODOLOGY.zh-CN.md) 第 3 节。

## 输入

一轮结果目录 `results/<日期>/` 下：

- `word/<文件>/ui/pNN.png`：Word 页面视图的界面截图，显示的参考。
- `<产品>/<文件>/ui/pNN.png`：产品编辑界面的逐页截图，显示的依据；网页产品存于 `pages/`。显示一律不看 PDF。 OfficeCLI 没有编辑界面，取其 HTML 预览（`pages/`）。
- `word/<文件>/pages/pNN.png`：Word 导出的 PDF 渲染（与 `documents/reference/word/` 相同），往返的参考。
- `<产品>/<文件>/word-reopen/<导出名>/pNN.png`：产品导出的 DOCX 再由 Word 打开的渲染。 `export` 为原样导出，`export-edited` 为在首个非空段末尾输入“【已编辑】”后的导出。
- 探针原文件 `documents/probes/docx/<文件>.docx`，判定要点在 `documents/probes/catalog.yaml` 的 `check`。

每个探针页顶部有探针编号标题，按标题在各产品的页面里找到对应位置；分页不同时一个探针可能跨两页。

## 判定

- **显示**：产品界面截图对照 Word 界面截图，按判定要点给“正确 / 偏差 / 错误 / 缺失”。
- **往返**：Word 重新打开导出文件后的页面对照 Word 参考页面，给“保留 / 部分 / 丢失 / 损坏 / 无法导出”。 局部编辑导出另要核对“【已编辑】”只出现在目标位置，其他内容未被改动。
- 看不清时先放大裁剪页面；仍不能确定探针应该是什么样时，读探针 DOCX 的 XML 核对。
- 依据不足时写“待复核”，不要猜。

## 不算缺陷的差异

- 页数不同、分页位置前后移动几行；只有分页造成具体错误时才判（表格跨页丢标题行、段中不分页失效、内容溢出或被裁掉、页码错位等）。
- 缺字体导致的字形不同，记为“字体替换”写在说明里，不降等级；字宽变化引起的换行差异同样不降级。
- C05-10 页面背景：Word 界面显示背景色，打印与 PDF 不输出；以“屏幕上应显示背景色”判定。
- C10-05 日期时间域：打开时会刷新，只核对格式。
- 文档网格带来的整体行距差异（某些产品行距约为 Word 的两倍或偏紧）：只在 C05-05 文档网格探针上判，其余探针写进说明、不降级。
- 编辑器界面标记（拼写检查波浪线、页面角标、编辑时页眉页脚变淡）不算差异。

## 只能在界面中判定的特性

修订标记、批注与回复、批注已解决状态等只显示在编辑界面里，导出 PDF 或打印通常不包含它们。显示只看界面截图， 这类探针（C12 全类）与其他探针同样判定。界面证据缺失时写“待复核”。

## 记录

每类写一份 `results/<日期>/verdicts/<类别编号>.csv`（UTF-8 带 BOM），列为：

`探针, 产品, 显示, 往返-原样, 往返-编辑, 页码, 说明`

- 页码写判定所依据的产品页，例如 `p03`。
- 说明一句话写清看到的差异，偏差以上必须写。
- 产品没有对应导出时，往返列留空。

## 公正

每个产品用同一标准。QuireKit 是作者自己的产品，判定时同样严格；问题写清楚，作为后续改进清单。

## 盲评

显示维度的正式判定采用盲评：判卷人看不到产品名，避免“既当裁判又当运动员”。往返与编辑暂不盲评。

### 材料

由 `tools/judge/blind.py` 生成，一键重跑：

`bash python3 tools/judge/blind.py prepare results/<日期>`

- 输出 `results/<日期>/blind/pack/`（判卷材料包）与 `results/<日期>/blind/sealed/key.json`（封存的字母对应表）。 重跑前已有的材料包、对应表与答卷会先归档到 `blind/archive/`，不会被新一轮覆盖。
- 每个探针一个目录 `pack/probes/<探针>/`：`overview.png` 总览（左上为 Word 参考，其余为 A、B、C… 各产品）， `ref.png` 与 `<字母>.png` 为原尺寸裁图，供放大核对。
- 产品顺序每个探针单独随机打乱，每次生成都重新打乱；字母与产品的对应只写进封存文件。
- 探针位置沿用本细则“输入”一节的规则：按页面上的探针编号标题定位，截到下一个探针标题为止，跨页时把各页依次拼接。 标题由 OCR 识别；个别页面识别不到时按前后探针的位置截取，并在 `probes.json` 的“备注”里注明。
- 取图口径同 METHODOLOGY 3.5：Word 参考与各桌面产品取编辑界面截图 `ui/`（WPS 左侧段落拖动手柄涂白），ONLYOFFICE 取 Docs 网页编辑器截图， 金山文档取编辑界面截图中的页面区域（去掉工具栏与状态栏）；金山文档要求逐页截整页、不带弹出菜单，否则无法定位探针。
- 界面截图取窗口原生像素（如 macOS `screencapture -l <窗口>`），每磅不少于 3 像素（Word 150%，LibreOffice 86%，Euro-Office 113%；WordCraft 用编辑器的页面渲染，每磅 3 像素）。 2026-12-05 轮 WPS 桌面版的界面截图约每磅 1.24 像素，低于这一要求，细线粗细要对照放大图判断。 分辨率过低时，编辑器把细线画成整像素，0.5 磅表格线看起来比 Word 参考粗一倍以上。
- 一律只保留页面内容区：裁掉页面外的界面背景、页边的编辑器角标与页框，再按文字墨迹收紧四边，不出现任何产品界面元素。 C05 页面与分节、C06 页眉页脚判的是页面级特性，保留整页，不收紧。
- `pack/probes.json` 列出每个探针的名称、判定要点（`catalog.yaml` 的 `check`）、所在文件、字母与备注； `pack/answer-template.csv` 是答卷模板，列为 `探针, 字母, 显示, 说明`。
- C12 审阅类只能在产品界面里判定（见上节），界面截图必然暴露产品，默认不进入盲评，仍按原流程判定并在报告中注明。

### 判卷人

- 判卷人只拿到材料包 `blind/pack/` 与探针原文件 `documents/probes/docx/`（读 XML 核对探针应有的样子）。
- 判卷人不得读取 `results/<日期>/` 下的产品目录、`blind/sealed/`、`verdicts/`、notes 与各类日志，也不得根据画面特征 猜测或讨论产品身份；判定只依据画面与判定要点。
- 等级、“不算缺陷的差异”沿用本细则前文；依据不足写“待复核”。偏差以上必须写一句说明。
- 两名判卷人独立判卷，互不查看对方结果，可以是不同的人或不同的模型。答卷存为 `blind/judgments/judge-1.csv`、`judge-2.csv`。

### 合并与裁定

`bash python3 tools/judge/blind.py disagreements results/<日期> # 生成 pack/arbitration.csv，只含字母 python3 tools/judge/blind.py reveal results/<日期> # 揭晓，生成 blind/revealed.csv`

- 两人等级相同即为盲评结论。
- 不一致的条目交给第三方裁定：裁定人同样只看材料包，拿到两人的等级与说明（不含产品名），给出最终等级， 答卷存为 `blind/judgments/arbiter.csv`（与 `arbitration.csv` 同列）。
- 全部条目有了结论之后才揭晓对应表。揭晓后不再改动盲评结论；对结论有异议的，作为新一轮复核另行记录。
- 盲评结论与非盲的原判定并列报告，按产品统计一致率与偏差方向：

`bash python3 tools/judge/compare.py results/<日期> --void <参考页无效的探针>`

- 参考页本身有问题的探针（如 Word 参考页为空）用 `--void` 作废，盲评与原判都不计。
- 揭晓后发现某产品取错材料时，用 `prepare --products <产品>,<另一产品> --pack <包名> --first-letter P` 另起补判包， 与至少一个其他产品一起打乱后重判，比较时用 `compare.py --replace revealed-<包名>.csv:<产品>` 替换。
- 揭晓后经复核确认的误判（如截图分辨率造成的假象）不改 `revealed.csv`，记入 `blind/corrections.csv` （列为 `探针, 产品, 盲评, 依据`，依据写明复核方法与证据位置），比较时用 `compare.py --correct corrections.csv` 叠加。

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
