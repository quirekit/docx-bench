# QuireKit Classic 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/classic/ · zh-CN: https://quirekit.github.io/docx-bench/products/classic/index.md · en: https://quirekit.github.io/docx-bench/en/products/classic/index.md

同类 · 总分第 2 名

- **测试版本**: main 0402ffd43f（2026-12-05 至 2026-12-06 测试）
- **测试入口**: Classic 演示页
- **DOCX 读写**: 自研 LitAST 编解码
- **项目地址**: [https://quirekit.com/](https://quirekit.com/)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) | **84.6** | 83.8 | 76.0 | 99.7 | 88.7 | 72.1 | 66.7 | main 0402ffd43f |

显示常用 88.7 分；往返几乎全部保留。问题在逗号式着重号、不等宽分栏、图形渐变与图案填充、VML 旧式形状、修订按类型而非按作者着色；编辑方面页眉页脚页码设置、装订线、分节符类型等 10 个常用项未达“可编辑”，已记入台账并在修复中。

这些扣分项的修复进度逐项公开在 [Classic 短板补齐进度](https://quirekit.github.io/docx-bench/classic-progress/index.md)，修好一项打一个钩，下一轮测评复测。

结果只代表测试时的版本。QuireKit Classic 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（29 项未得满分，88 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#classic) | 常用 | 错误 | 点式着重号正确，逗号式着重号未显示 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#classic) | 常用 | 错误 | 渐变填充与图案填充显示为空白，“渐变填充”文字缺失，箭头阴影缺失，星形双线边框显示为粗单线 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#classic) | 常用 | 缺失 | VML 形状未渲染，只显示“已保留的图形”占位框，并与正文重叠 |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#classic) | 常用 | 偏差 | 五级中文编号格式正确，但第二级（一）与第四级（1）编号后文字起点比 Word 靠左约 8～13 磅（编号后制表位计算不同） |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#classic) | 常用 | 偏差 | 两栏、分隔线、分栏符生效，但不等宽三栏第二栏文字按约 3.5 cm（第一栏宽度）折行，应为 4.59 cm，导致文字溢入第三栏 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#classic) | 常用 | 偏差 | A2/A3 边框冲突显示为蓝色（Word 为红色双线胜出）；横条纹底纹显示为纯色 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#classic) | 常用 | 偏差 | 第三系列显示为绿色（应为灰色），坐标轴刻度间隔与 Word 不同（30/100 对 20/50），图表无外框；往返与原文件一致，【已编辑】只在首段 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#classic) | 常用 | 偏差 | 扇区颜色与“类别：百分比”标签正确，但标签位置与 Word 不同，饼图中部分标签相互重叠 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#classic) | 常用 | 偏差 | 依据新 pages：格式修订标记与修订竖线已显示，“这几个字改为加粗”已描边加粗；段落格式修订那一段没有修订竖线（Word 有） |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#classic) | 常用 | 偏差 | 依据新 pages：四位作者的修订都显示，“实施日期另行通知”加粗已显示，但修订颜色按类型（插入绿、删除红）而非按作者区分；“术语”上两条批注只见锚点，卡片不在页面内 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#classic) | 常用 | 偏差 | 行内分式、根式、下标与基线对齐正确；斜分式 3/8 字号明显小于 Word；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#classic) | 常用 | 偏差 | 结构正确，但分子中的嵌套分式 1/2 缩成脚本字号（Word 接近正文字号），第一、二个公式间距偏紧 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#classic) | 常用 | 偏差 | 五种控件内容都在，复选框显示为 ☒/☐ 与 Word 一致；但“可含加粗”未显示为粗体；加粗标记在，合成加粗描边过细（0.44px），看起来像常规；旧版同样，非回归 |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md#classic) | 一般 | 错误 | 两个浮动表格都按普通表格独占一行显示，第一个未靠右、正文不环绕 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#classic) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#classic) | 一般 | 错误 | 渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通粗体字 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#classic) | 一般 | 错误 | 首个索引条目被拆开：“表格”被推到右端、页码“2, 6”另起一行，其余条目正确 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#classic) | 一般 | 缺失 | 带圈字符整体未显示（“缩小文字型/增大圈号型”后为空） |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#classic) | 一般 | 缺失 | 纵横混排的“12”“05”“AB”“2026”按普通横排显示，未压缩旋转 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#classic) | 一般 | 缺失 | 双行合一未生效，文字按单行普通文字显示，括号也未显示 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#classic) | 一般 | 缺失 | 合并字符内容未显示（两处合并字符位置为空） |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#classic) | 一般 | 缺失 | 文本框竖排与整节竖排（p07）均按横排显示 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#classic) | 一般 | 偏差 | 四种效果都有体现，但空心的中文仍为实心、阴文与阳文画成相同的模糊阴影，与 Word 外观不同 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#classic) | 一般 | 偏差 | 首字下沉与悬挂均生效；下沉段只避让 3 行，Word 第 4 行也缩进 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#classic) | 一般 | 偏差 | 标题行（含加粗）、汇总行、镶边行列、末列条件格式均生效，但首列与汇总行的中文未加粗（数字加粗正确），标题行单元格底色间可见细竖缝 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#classic) | 一般 | 偏差 | 五个框位置正确，正文已让开各框；但右栏锚定框所在段落的首行“排版引…擎需要”留在左栏底部，并按右栏框的位置空出一段 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#classic) | 一般 | 偏差 | 裁剪与旋转翻转方向正确；旋转图片位置上移越出单元格，“顺时针旋转 30°”说明被遮挡 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#classic) | 一般 | 偏差 | 依据新 pages：移动的丙段首尾都有标记，但按普通插入/删除样式显示，不是 Word 的移动样式；导出丢了 moveFrom/moveToRangeStart，Word 重开后成普通插入/删除 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#classic) | 冷门 | 错误 | RTL 段落只做了右对齐：句号跑到右端，阿拉伯文中“Word 2016/120/2026”的排列顺序错误；RTL 表格首个单元格“المنتج”仍在最左侧，列序未翻转 |

### 显示扣分项截图

*C01-09 着重号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)

*C08-05 预设形状与填充线条 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)

*C08-12 VML 旧式形状 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C08/p12.webp)

*C04-02 中文编号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)

*C05-04 分栏 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C05/p09.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C07/p12.webp)

*C09-01 柱形图与条形图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C09/p03.webp)

*C12-02 格式修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C12/p02.webp)

*C12-06 多作者 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C12/p06.webp)

*C13-01 行内公式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C13/p01.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C13/p03.webp)

*C15-01 内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C15/p01.webp)

*C07-08 浮动表格与文字环绕 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C07/p11.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C08/p09.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C08/p10.webp)

*C10-08 索引 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C10/p08.webp)

*C14-02 带圈字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C14/p02.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C14/p03.webp)

*C14-04 双行合一 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C14/p05.webp)

*C14-06 竖排文字 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C14/p06.webp)

*C01-12 文字效果 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C01/p12.webp)

*C02-08 首字下沉与悬挂 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C02/p12.webp)

*C03-04 表格样式与条件格式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C03/p04.webp)

*C08-03 定位基准 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)

*C08-04 裁剪、旋转与翻转 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C08/p04.webp)

*C12-03 移动修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C12/p03.webp)

*C16-01 从右到左段落与表格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)

## 编辑扣分项（54 项未得满分，63 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#classic) | 常用 | 仅保留 | 正规形式编号显示正确，但自定义编号对话框（样式、缩进、字体三页）与右键菜单都没有“正规形式编号”开关；导出核对：第二级仍为正规形式（isLgl） |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#classic) | 常用 | 仅保留 | 页码显示正确，但“页面 → 页码”中修改编号格式与起始页码不生效，位置选项均不可用。；导出核对：前言节格式 upperRoman→upperRoman，起始页码 [1, 1]→[1, 1] |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#classic) | 常用 | 仅保留 | “第 x 页共 y 页”页脚显示正确，但页脚编辑时点击功能区会退出页脚，页码位置不可用，无法在页脚插入页码或总页数域。；导出核对：“第 X 页 共 Y 页”2→2 处，PAGE 域 2→2，NUMPAGES 域 2→2 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#classic) | 常用 | 仅保留 | “编辑图表数据”只能改分类、数值与系列名称，没有修改折线系列颜色与数据标记的入口。；导出核对：改色的折线 无，改标记的折线 无 |
| [C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md#classic) | 常用 | 部分 | 开始 → 格式设置 → 文本 可分设中文/西文字体：中文改为“Noto 黑体”（字体列表里没有“黑体”），西文 Arial 不在可选字体中，字体中心添加 Arimo 也失败，西文未能改；导出核对：汉字字体 Noto Sans SC，英文字体 Times New Roman（汉字改成了非黑体） |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#classic) | 常用 | 部分 | 格式设置 → 文本 → 下标把 m2 的上标改为下标；位置框输入 3 磅把降低文字改为提升 3 磅；导出核对：上标 1→0、下标 1→2；新增提升 3 磅的文字：无 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#classic) | 常用 | 部分 | 格式设置 → 文本 → 字符间距输入 -1 磅、字符缩放输入 150%，显示随之改变；导出核对：加宽行间距 ['60']（要 -20），缩放行 ['150']（要 150） |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#classic) | 常用 | 部分 | 格式设置 → 文本 → 着重号选“圆点”，逗号形着重号改为圆点；导出核对：只把已有着重号文字改了类型（dot），没有给新文字加 |
| [C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md#classic) | 常用 | 部分 | 格式设置 → 段落 → 特殊格式选“悬挂缩进”2 字符，文本之前改为 3 字符，显示随之改变；导出核对：首行缩进段未改悬挂；左缩进有变化的示例段：[0]；悬挂缩进出现在别的段（第 1 个示例） |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#classic) | 常用 | 部分 | 格式设置 → 段落 → 制表位…：能新增带点线前导符的制表位并删除一个，但对齐方式只有起始/居中/末尾，没有小数点对齐；已有小数点制表位的段落对话框不允许编辑；导出核对：新增制表位 [('right', 6803, 'dot')]；删除制表位 [('center', 4513, 'none')]（新增的不是带前导符的小数点制表位） |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#classic) | 常用 | 部分 | 格式设置 → 段落 → 中文排版可关闭中西文、中文数字自动加空；文档级“标点挤压”（只压缩标点符号）在界面里找不到入口；导出核对：标点挤压未变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 0）；中西文自动加空有切换 2 处（关→开仅在显式写出属性时计） |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md#classic) | 常用 | 部分 | 样式管理修改“正文”字号为 12 磅后全文随之变化；但样式表单只有字体、字号、颜色、对齐与行距，没有段前段后，段后间距改不了；导出核对：正文样式字号 21→24，段后 无→无；示例段实际字号 24，段后 None（只改了一项） |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#classic) | 常用 | 部分 | 开始 → 清除格式能去掉红色小三号的直接格式，但同时把段落样式重置为“正文”，需再在样式框里重新选“标题 1”才恢复为样式格式 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#classic) | 常用 | 部分 | 页面 → 页边距 → 自定义页边距可改上下左右并应用到当前节，但没有装订线及其位置的设置项；导出核对：边距变化 top,left；装订线宽 567→567，位置在上=False（装订线位置未改） |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#classic) | 常用 | 部分 | 插入 → 分节符能新插入奇数页分节符；已有分节符的类型（下一页改连续）在分节符菜单、右键菜单和页面设置里都没有修改入口 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#classic) | 常用 | 部分 | 页面 → 水印能把文字改为“严禁复制”，但改文字时“应用于当前节”不可用，只能应用到整篇，图片水印页也被换成文字水印；删除水印可按当前节，两项无法各自只作用于本节；导出核对：文字水印 ['内部资料']→['严禁复制']；图片页无图片水印，且被叠加了文字水印 |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#classic) | 常用 | 部分 | 页眉表格单元格可输入、浮动图片可拖动，但鼠标点不进页眉表格单元格，只能从页眉段落按方向键进入。 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#classic) | 常用 | 部分 | 页眉工具条“距顶端”可改距离，但打开“边框与底纹”或右键都会退出页眉编辑，无法修改页眉边框线。；导出核对：页眉边框 未变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→1134 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#classic) | 常用 | 部分 | 斜线表头文字可改、“选择边框位置 → 清除斜线”可删斜线，但点右对齐文字末尾会变成单元格选区，改后文字被单元格右边界裁切。 |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md#classic) | 常用 | 部分 | 悬停列边界出现手柄可拖动改列宽，但表格设置与菜单中没有“根据内容调整”入口。；导出核对：列宽 [1200, 3000, 4826]→[1200, 2100, 4826]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#classic) | 常用 | 部分 | “表格整体对齐”改为表格右对齐，“表格设置 → 表格 → 左缩进”改为 2 cm，结果正确。；导出核对：居中表格 jc center→right（行级 ['center']）；左缩进 840→1134；行级 jc 仍与表格级冲突 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#classic) | 常用 | 部分 | 右键“在右侧插入列”可在不规则表格中插列，但没有删除单个单元格的入口（只能删行、列或整表）。；导出核对：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#classic) | 常用 | 部分 | “文字环绕”可把四周型改为上下型且正文重排，但拖动四周型或上下型图片放手后回到原位，只有浮于文字上方的图片能拖动。；导出核对：第一张图环绕 wrapTopAndBottom；位置/尺寸变化的图片 无（仅比较 XML 偏移，重排效果无法判断） |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#classic) | 常用 | 部分 | 单击 VML 矩形可用“形状填充”改色，但 VML 椭圆与三角形只显示“已保留的图形”占位，无法修改。 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#classic) | 常用 | 部分 | 选中图表后“编辑图表数据”可修改数值且图形随之更新，但原生柱形图的编辑框没有图表标题入口。；导出核对：数据变化的图表 [1]，标题变化的图表 无（只看缓存值，嵌入工作簿未核对） |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#classic) | 常用 | 部分 | “编辑图表数据”可修改饼图扇区的值，但没有数据标签设置入口。；导出核对：值变化的系列 ['占比']，数据标签变化的系列 无 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#classic) | 常用 | 部分 | “接受”菜单只有“接受文档中全部修订”，没有按作者筛选或接受的入口，只能逐条找到审阅者甲的修订单独接受。 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#classic) | 常用 | 部分 | 矩阵可在公式编辑器中把元素 0 改为 5，但双击分段函数提示“该公式不兼容当前编辑方案”，无法给分段函数加一行。；导出核对：矩阵元素有改动（9→9 个单元）；分段函数行数 2→2（eqArr 或矩阵写法均计） |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md#classic) | 常用 | 部分 | 旧式公式对象可单击选中，但双击无编辑入口、拖动不能移动，只能用剪切粘贴把它移到段首。 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#classic) | 常用 | 部分 | 完整选中导入的拼音后“开始 → 拼音指南”只提示复杂导入注音暂不支持编辑，只能把“长大”重打成普通文字再加拼音，改为 cháng、字号 8 磅。 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#classic) | 常用 | 部分 | 纯文本控件可输入、单击下拉列表控件在控件面板中选到“选项三”、单击复选框可勾选，但日期控件面板提示导入日期配置暂不可修改，无法选择日期。；导出核对：已体现 3/4：文字、下拉项、复选框 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#classic) | 一般 | 仅保留 | 字符边框显示正确，但功能区、右键菜单与格式面板都没有字符边框入口（段落边框与“边框与底纹”只作用于段落），加不上也去不掉 |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md#classic) | 一般 | 不可用 | 浮动表格显示为左侧行内表格且正文不环绕，“表格设置 → 布局”改水平对齐后画面不变，也无法拖动定位。 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#classic) | 一般 | 受损 | 可拖动文本框改水平偏移，但没有定位基准入口；在页面定位的文本框上选“随文字移动”后导出 DOCX 报错失败（move-with-text 不能两轴都相对页面）。 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#classic) | 一般 | 仅保留 | 组合对象可选中，但右键与工具条都没有取消组合、选中子对象或重新组合的入口。 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#classic) | 一般 | 仅保留 | SmartArt 只能整体选中，无操作工具条，双击也不能进入文字编辑或增加节点。 |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#classic) | 一般 | 仅保留 | 散点图“编辑图表数据”可改坐标数据与标题，但没有修改坐标轴范围的入口。 |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md#classic) | 一般 | 仅保留 | 合并域双击只显示“域信息”，域代码只读不能改域名，视图中也没有切换域代码与域结果的入口。 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#classic) | 一般 | 仅保留 | 索引显示正常，但“域与参数”中没有索引项（XE）类别，也没有更新索引的入口。 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#classic) | 一般 | 不可用 | 移动修订被拆成普通插入与删除，“接受当前修订”和修订卡片上的接受都没有效果，丙段仍同时留在两处。 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#classic) | 一般 | 不可用 | 带圈字符（EQ 域）显示为空白，双击没有任何编辑入口，功能区也没有带圈字符命令。 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#classic) | 一般 | 不可用 | 纵横混排文字可直接改写且保留属性，但纵横混排效果不显示，也没有纵横混排的设置入口。 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#classic) | 一般 | 不可用 | 双行合一文字可直接改写且保留属性，但显示为普通单行文字，没有双行合一及括号的设置入口。 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#classic) | 一般 | 不可用 | 合并字符（EQ 域）显示为空白，双击没有任何编辑入口，功能区也没有合并字符命令。 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#classic) | 一般 | 不可用 | 文本框经“编辑文字”可以输入，但框内文字与整节竖排都按横排显示，对象工具栏也没有文字方向入口。 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#classic) | 一般 | 仅保留 | 旧式复选框与下拉窗体域单击没有反应，双击只弹出只读“域信息”（此域暂不支持编辑），无法勾选或选择下拉项。 |
| [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md#classic) | 一般 | 部分 | 字体颜色与字体只能选固定颜色/字体：改成了蓝色与 Noto 宋体，但颜色板和字体列表都没有主题颜色、主题字体，不能改为另一主题色或主题字体 |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md#classic) | 一般 | 部分 | 自定义编号 → 缩进 → 编号之后可把制表符改为空格；但对话框没有编号制表位位置，段落“制表位…”里也看不到该制表位，制表位位置改不了 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#classic) | 一般 | 部分 | 可用“形状轮廓”改曲线颜色，但轮廓线型中没有箭头样式入口。 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#classic) | 一般 | 部分 | “编辑文字”可修改艺术字文字，但“形状填充”只改文本框底色，没有修改艺术字文字填充（渐变）的入口。 |
| [C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md#classic) | 一般 | 部分 | 整行选中时“拒绝当前修订”不可用，只能逐格拒绝插入内容，拒绝后表格留下一个空行而不是删除该行。 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md#classic) | 一般 | 部分 | 没有新增重复项的“+”入口，“更多表格操作”只有“行内容控件属性”，只能用表格“在第 4 行后插入一行”新增普通行，新行不属于重复节。 |
| [C15-04 嵌入 Excel 对象](https://quirekit.github.io/docx-bench/probes/C15-04/index.md#classic) | 一般 | 部分 | 嵌入 Excel 预览可单击选中，但双击无编辑入口、拖动不能移动，只能剪切后粘贴到下一段段首。 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#classic) | 冷门 | 仅保留 | 绘图画布只能整体选中，无工具条，双击也不能选中其中的形状移动。 |

### 编辑扣分项截图

*C04-05 正规形式编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-after.webp)

*C06-04 页码格式与重新起始 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-after.webp)

*C06-05 第 X 页共 Y 页 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-after.webp)

*C09-02 折线图与组合图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-after.webp)

*C01-01 中西文分设字体 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-after.webp)

*C01-05 上标与下标、位置提升降低 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-after.webp)

*C01-06 字符间距与缩放 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)

*C01-09 着重号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)

*C02-02 缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-after.webp)

*C02-05 制表位 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)

*C02-09 中文版式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)

*C03-02 文档默认格式与正文样式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-after.webp)

*C03-05 直接格式覆盖样式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-after.webp)

*C05-02 页边距与装订线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-after.webp)

*C05-03 分节符类型 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-after.webp)

*C05-09 文字水印与图片水印 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-after.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-06-after.webp)

*C06-07 页眉边框线与距边界距离 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-after.webp)

*C07-05 斜线表头 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-after.webp)

*C07-07 固定列宽与根据内容调整 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)

*C07-10 表格对齐与缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-after.webp)

*C08-02 环绕方式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-after.webp)

*C08-12 VML 旧式形状 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-after.webp)

*C09-01 柱形图与条形图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)

*C09-03 饼图与圆环图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-after.webp)

*C12-06 多作者 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-after.webp)

*C13-04 矩阵与分段函数 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-after.webp)

*C13-06 旧式公式对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)

*C14-01 拼音指南 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-after.webp)

*C15-01 内容控件 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-after.webp)

*C01-08 字符边框 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-08-after.webp)

*C07-08 浮动表格与文字环绕 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-08-after.webp)

*C08-03 定位基准 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-after.webp)

*C08-07 组合对象 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-07-after.webp)

*C08-09 SmartArt · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-after.webp)

*C09-04 散点图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-04-after.webp)

*C10-07 邮件合并域 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-07-after.webp)

*C10-08 索引 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-08-after.webp)

*C12-03 移动修订 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-after.webp)

*C14-02 带圈字符 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-02-after.webp)

*C14-03 纵横混排 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-03-after.webp)

*C14-04 双行合一 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-after.webp)

*C14-05 合并字符 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-05-after.webp)

*C14-06 竖排文字 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-06-after.webp)

*C15-03 旧式窗体域 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-03-after.webp)

*C01-13 主题字体与主题颜色 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-after.webp)

*C04-07 编号后的制表符与空格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-after.webp)

*C08-06 自由曲线与箭头 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-after.webp)

*C08-10 艺术字 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-10-after.webp)

*C12-04 表格行插入删除修订 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-04-after.webp)

*C15-02 重复节内容控件 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-02-after.webp)

*C15-04 嵌入 Excel 对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-after.webp)

*C08-11 绘图画布 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-11-after.webp)

## 往返扣分项（1 项未得满分，116 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#classic) | 一般 | 部分 | 依据新 pages：移动的丙段首尾都有标记，但按普通插入/删除样式显示，不是 Word 的移动样式；导出丢了 moveFrom/moveToRangeStart，Word 重开后成普通插入/删除 |

### 往返扣分项截图

*C12-03 移动修订 · 往返 部分 · 往返：QuireKit Classic 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word 打开QuireKit Classic原样导出](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export/p03.webp)
- ![Word 打开QuireKit Classic编辑后导出](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export-edited/p03.webp)

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-classic/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-classic/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/classic-vs-mroffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/classic-vs-libreoffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/classic-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/classic-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/classic-vs-euro-office/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/classic-vs-onlyoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/classic-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/classic-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/classic-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/classic-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
