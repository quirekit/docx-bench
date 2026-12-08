# docx-editor 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/docx-editor/ · zh-CN: https://quirekit.github.io/docx-bench/products/docx-editor/index.md · en: https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md

同类 · 总分第 10 名

- **测试版本**: 2.43.0（2026-12-05 至 2026-12-06 测试）
- **测试入口**: docx-editor.dev 在线编辑器
- **DOCX 读写**: 浏览器端读写（Apache-2.0 核心）
- **项目地址**: [https://github.com/eigenpal/docx-editor](https://github.com/eigenpal/docx-editor)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) | **72.6** | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 | 2.43.0 |

显示常用 81.4 分，排在前列；但 117 个探针里 47 个只能保留、没有修改入口，编辑 47.3 分。拼音不显示，公式线性分式丢斜线。

结果只代表测试时的版本。docx-editor 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（37 项未得满分，79 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#docx-editor) | 常用 | 缺失 | 两种着重号均未显示（往返中仍保留） |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#docx-editor) | 常用 | 错误 | 浮动文本框正确，但链接文本框不续排：左框文字被截断，右框为空 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#docx-editor) | 常用 | 错误 | 矩形文本框与圆角矩形显示，椭圆与三角形只显示“Unsupported shape”占位，圆角矩形右侧正文被挤成一字宽的竖列 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#docx-editor) | 常用 | 错误 | 线性分式与斜分式丢失斜线，显示成“14”“38”，读作别的数字；公式为字体替换，段距偏紧；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#docx-editor) | 常用 | 错误 | 矩阵正确；分段函数退化为单行“{x,&x≥0-x,&x<0”，花括号未拉伸、& 作为字面字符显示 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#docx-editor) | 常用 | 错误 | 极限退化为纯文本“limn→∞(1+1n)n = e”，积分上下限挤在积分号右侧，分式缩成脚本字号 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#docx-editor) | 常用 | 缺失 | 带拼音的基础文字和拼音整体未显示（“拼音指南”“长大、银行、重复”“饕餮”均消失）；编辑导出“【已编辑】”只出现在首段标题末尾 |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#docx-editor) | 常用 | 偏差 | 七种线型与红色正确，仅字下划线画成连续线 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#docx-editor) | 常用 | 偏差 | 标题编号正确生成，但“第1章”编号未加粗 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#docx-editor) | 常用 | 偏差 | 符号字体与图片项目符号正确；第五级宋体●显示为小圆点 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#docx-editor) | 常用 | 偏差 | 每页行数与行距接近 Word，但字符网格未生效，每行 28 字挤在版心左侧约七成宽度内 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#docx-editor) | 常用 | 偏差 | 边距与垂直对齐正确、旋转 270° 正确，但竖排文字与旋转 90° 两格按横排显示 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#docx-editor) | 常用 | 偏差 | 边框冲突红色双线胜出正确，但横条纹底纹显示为纯色 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#docx-editor) | 常用 | 偏差 | 各行列数与 gridBefore/gridAfter 位置正确，但 3-1、3-3 在空网格上方的上边框缺失 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#docx-editor) | 常用 | 偏差 | 簇状柱形图纵轴刻度为 0~200、间隔 50（Word 为 0~180、间隔 20），其余正确；往返与原文件一致，【已编辑】只在首段 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#docx-editor) | 常用 | 偏差 | 组合图左轴刻度为 0~200、间隔 50（Word 为 0~180、间隔 20），其余正确 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#docx-editor) | 常用 | 偏差 | 饼图“产品丁：14%”标签放到扇区外上方（Word 在扇区内），其余正确 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#docx-editor) | 常用 | 偏差 | 界面：新格式（加粗、红色斜体、取消下划线、居中缩进）正确显示，但没有任何格式修订标示与修订竖线 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#docx-editor) | 常用 | 偏差 | 显示公式中的分式整体缩成脚本字号（x+1/x−1 很小），三个公式行距压紧 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#docx-editor) | 一般 | 缺失 | 阴影、空心、阴文、阳文均未显示（往返中仍保留） |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#docx-editor) | 一般 | 缺失 | 行号未显示 |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md#docx-editor) | 一般 | 缺失 | 页面未显示浅黄背景；导出保留 w:background FFF2CC |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#docx-editor) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#docx-editor) | 一般 | 错误 | 渐变、轮廓、阴影均未显示，拱形与波形变形未生效，显示为普通彩色粗体字 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#docx-editor) | 一般 | 错误 | 首个索引条目被拆开：“表格”被推到右端、页码“2, 6”另起一行，其余条目正确 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#docx-editor) | 一般 | 缺失 | 带圈字符整体未显示 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#docx-editor) | 一般 | 缺失 | 纵横混排未生效，按普通横排文字显示 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#docx-editor) | 一般 | 缺失 | 双行合一未生效，文字按单行显示、括号也未显示 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#docx-editor) | 一般 | 缺失 | 合并字符内容未显示 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#docx-editor) | 一般 | 错误 | 文本框内文字整体旋转 90 度、汉字字形横躺；整节竖排（p07）按横排显示 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#docx-editor) | 一般 | 错误 | 同一段落混排中阿拉伯文字母未连写并压到前面的韩文上 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#docx-editor) | 一般 | 偏差 | 首字下沉与悬挂均生效；下沉段只避让 3 行，Word 第 4 行也缩进 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#docx-editor) | 一般 | 偏差 | 条件格式均生效，标题行与首列加粗正确；截图页面横向偏移，表格最右一列被截掉 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#docx-editor) | 一般 | 偏差 | 裁剪与翻转方向正确，但旋转 30° 的图片被缩小，未越出单元格 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#docx-editor) | 一般 | 偏差 | 曲线、连接线与箭头均显示，但红色贝塞尔曲线形状失真 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#docx-editor) | 冷门 | 缺失 | 画布只显示“Unsupported drawing canvas”占位框 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#docx-editor) | 冷门 | 错误 | 阿拉伯文字母未连写且相互重叠（首段与混排行），表格内阿拉伯文字母顺序颠倒；段落方向与表格方向正确；编辑导出“【已编辑】”只出现在首段标题末尾 |

### 显示扣分项截图

*C01-09 着重号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p09.webp)

*C08-08 文本框与链接文本框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p08.webp)

*C08-12 VML 旧式形状 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p12.webp)

*C13-01 行内公式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p01.webp)

*C13-04 矩阵与分段函数 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p04.webp)

*C13-05 积分、求和与极限 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p05.webp)

*C14-01 拼音指南 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p01.webp)

*C01-03 下划线类型 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p03.webp)

*C04-03 标题编号与标题样式关联 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p03.webp)

*C04-06 项目符号 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p06.webp)

*C05-05 文档网格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p10.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p09.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p12.webp)

*C07-11 不规则表格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p14.webp)

*C09-01 柱形图与条形图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p01.webp)

*C09-02 折线图与组合图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p02.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p03.webp)

*C12-02 格式修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p02.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p03.webp)

*C01-12 文字效果 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p12.webp)

*C05-07 行号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p12.webp)

*C05-10 页面背景色 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![docx-editor p17](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p17.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p09.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p10.webp)

*C10-08 索引 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p08.webp)

*C14-02 带圈字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p02.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p03.webp)

*C14-04 双行合一 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p05.webp)

*C14-06 竖排文字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p06.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p02.webp)

*C02-08 首字下沉与悬挂 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p12.webp)

*C03-04 表格样式与条件格式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p04.webp)

*C08-04 裁剪、旋转与翻转 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p04.webp)

*C08-06 自由曲线与箭头 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p06.webp)

*C08-11 绘图画布 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p11.webp)

*C16-01 从右到左段落与表格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p01.webp)

## 编辑扣分项（87 项未得满分，30 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#docx-editor) | 常用 | 仅保留 | 工具栏与格式菜单只有单下划线开关，没有下划线线型与下划线颜色入口，无法改为波浪线或改颜色；旁边可以输入；导出核对：仍为 single，无颜色 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#docx-editor) | 常用 | 仅保留 | 没有字符间距与缩放入口（无字体对话框），无法把加宽改为紧缩或修改缩放；旁边可以输入；导出核对：加宽行间距 ['60']（要 -20），缩放行 ['200']（要 150） |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#docx-editor) | 常用 | 不可用 | 着重号本身不显示，且格式菜单、工具栏与右键菜单都没有着重号入口；导出核对：没有新增或改类型的着重号 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#docx-editor) | 常用 | 仅保留 | 格式菜单、工具栏、段落对话框与右键菜单都没有段落边框与底纹入口（边框、底纹按钮只在表格中出现），无法修改线型、颜色与底纹；旁边可以输入；导出核对：边框线型未改，颜色未改，底纹色未改 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#docx-editor) | 常用 | 仅保留 | 没有中文版式设置入口（标点挤压、中西文自动加空均无开关）；旁边可以输入；导出核对：标点挤压未变（characterSpacingControl compressPunctuation→compressPunctuation，段落 topLinePunct 新增 0）；中西文自动加空有切换 0 处（关→开仅在显式写出属性时计） |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#docx-editor) | 常用 | 仅保留 | 段落对话框没有大纲级别项，只能改段落样式；导航窗格可打开，无法把 2 级改为 1 级；导出核对：原 2 级段落的大纲级别仍为 [1, 1] |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md#docx-editor) | 常用 | 仅保留 | 样式列表（Normal、Heading 1、Heading 2、Probe Title、Probe Check、派生标题、继承层级 1、继承层级 2、继承层级 3、无基准样式）只能套用样式，右键与格式菜单都没有“修改样式”入口，无法修改中间层级样式的字体；导出核对：标题1/继承层级各组的生效字体都未变 |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md#docx-editor) | 常用 | 仅保留 | 没有修改“正文/Normal”样式的入口（样式列表只能套用：Normal、Heading 1、Heading 2、Probe Title…），只能对段落直接改字号与段后，不会改样式本身；导出核对：正文样式字号 21→21，段后 无→无；示例段实际字号 21，段后 None |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#docx-editor) | 常用 | 仅保留 | 编号只有项目符号/编号开关与增减缩进，没有定义编号格式或设置起始值的入口（右键菜单与“更多 → List formatting”均无），无法改为“第一、”；导出核对：一级编号 chineseCounting “%1、”，起始值 1 |
| [C04-04 继续编号与重新开始](https://quirekit.github.io/docx-bench/probes/C04-04/index.md#docx-editor) | 常用 | 仅保留 | 右键菜单、工具栏与“更多 → List formatting”都没有“重新开始编号/继续编号”入口，无法把列表改为重新开始于 1；导出核对：仍与列表 A 同为 numId 4，会接着编号 |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#docx-editor) | 常用 | 仅保留 | 没有编号定义对话框，无法关闭“正规形式编号”；导出核对：第二级仍为正规形式（isLgl） |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#docx-editor) | 常用 | 仅保留 | 项目符号按钮只能开关列表，没有选择符号或图片项目符号的入口；导出核对：各层项目符号的字符、字体和图片设置都与原文一致 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#docx-editor) | 常用 | 仅保留 | 分节符类型不能修改（页面设置没有节类型），“插入 → Break”只有Page break、Section break (next page)、Section break (continuous)，没有奇数页分节符 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#docx-editor) | 常用 | 仅保留 | 没有分栏设置入口（页面设置、格式菜单均无），“插入 → Break”也没有分栏符，无法改为三栏、开关分隔线或插入分栏符；导出核对：栏数 2→2，分隔线 True→True，分栏符 1→1 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#docx-editor) | 常用 | 仅保留 | “文件 → Page setup”只有纸张、方向、页边距，没有文档网格（每行字数、每页行数）设置；导出核对：换算为每行 28 字、每页 22 行，与原文件相同 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#docx-editor) | 常用 | 受损 | “插入 → Watermark”能把文字水印“内部资料”改为“内部资料（已改）”，但对话框作用于整篇：修改后第 1、2、3、4、5、7、8、9、10、11、12、13、14、15、16、17 页都出现新文字水印（原文只有第 15 页文字水印、第 16 页图片水印），图片水印被换成文字水印（在图片水印页打开对话框显示为文字水印，选项序号 2）；在图片水印页选“No watermark”后全部水印一起消失（仍显示新水印的页：无）；导出核对：文字水印 ['内部资料']→[]；图片页无图片水印（文字水印没有改成新文字） |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#docx-editor) | 常用 | 仅保留 | 页眉页脚“Options”只有插入页码/总页数/本节页数、首页不同、奇偶页不同、链接到前一节与页眉页脚距离，没有页码格式与起始页码设置；导出核对：前言节格式 upperRoman→upperRoman，起始页码 [1, 1]→[1, 1] |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#docx-editor) | 常用 | 仅保留 | 选中整表后工具栏“右对齐”只改单元格文字对齐，表格位置不变（单元格位移 0px）；没有表格对齐与左缩进入口（无表格属性）；导出核对：居中表格 jc center→center（行级 ['center']）；左缩进 840→840 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#docx-editor) | 常用 | 仅保留 | 不规则表格中右键菜单的“Insert column left/right”为灰色不可用，无法插入列；右键菜单只有Delete row/Delete column/Delete table，没有删除单个单元格；导出核对：网格列数 6→6；消失的单元格 无 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#docx-editor) | 常用 | 仅保留 | VML 椭圆、三角形只显示“Unsupported shape”占位；VML 矩形文本框可选中，拖动后位置 {"x":96,"y":193,"w":203,"h":75} → {"x":96,"y":193,"w":203,"h":75}；没有填充色入口；导出核对：形状 5→5 个；新出现的填充色：无；VML 位置样式改变：无（只比较 XML） |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#docx-editor) | 常用 | 仅保留 | 插入菜单与右键菜单都没有“题注”入口，无法插入新题注，也没有更新域让后续编号刷新；旁边可以输入（菜单中没有：Insert → Caption）；导出核对：题注数 4→4，没有新题注 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#docx-editor) | 常用 | 仅保留 | 插入菜单与右键菜单都没有“交叉引用”与“更新域”入口，无法插入交叉引用或在修改标题后更新引用；旁边可以输入（菜单中没有：Insert → Cross）；导出核对：引用域 7→7 个；标题被改的书签 0 个，其文字型引用已更新 0 个、仍是旧结果 0 个 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#docx-editor) | 常用 | 仅保留 | 公式是整体对象：单击只能把光标放在公式前后，双击把整个公式选中（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑器（插入菜单、右键与双击均无公式入口），无法只改其中一个字母；旁边可以输入（菜单中没有：Insert → Equation）；导出核对：公式 6→6 个；改动 无 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#docx-editor) | 常用 | 仅保留 | 分式与根式是整体公式对象（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑入口，无法修改分子或给根式加次数；旁边可以输入（菜单中没有：Insert → Equation）；导出核对：出现新的分子 无；有次数的根式 1→1 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#docx-editor) | 常用 | 仅保留 | 矩阵与分段函数是整体公式对象（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑入口，无法修改矩阵元素或给分段函数加行；旁边可以输入（菜单中没有：Insert → Equation）；导出核对：矩阵元素无改动（9→9 个单元）；分段函数行数 2→2（eqArr 或矩阵写法均计） |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#docx-editor) | 常用 | 仅保留 | 积分是整体公式对象（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑入口，无法修改积分上下限；旁边可以输入（菜单中没有：Insert → Equation）；导出核对：n 元运算符 3→3 个；新的上下限 无 |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md#docx-editor) | 常用 | 仅保留 | 旧式公式对象显示为预览图，单击不能作为对象选中（“更多”菜单没有图片项）；拖动不能移动（194,217 → 194,217）；没有编辑对象入口（预览图本身不可编辑属预期） |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#docx-editor) | 常用 | 不可用 | 带拼音的基础文字与拼音整体不显示（只剩“：每个汉字上方标注拼音。”），无法选中或修改拼音文字与字号，也没有拼音指南入口；旁边可以输入；导出核对：拼音 11→11 处；新的拼音文字 无；新的拼音字号（半磅）无 |
| [C01-02 字号与中文字号名](https://quirekit.github.io/docx-bench/probes/C01-02/index.md#docx-editor) | 常用 | 部分 | 把“三号”一行改为 12 磅（小四）再改为 20 磅，字号框只有数值，没有中文字号名（实测 16px → 26.6667px）；导出核对：改了字号但不是 20 磅：三号字号 → ['32', '40'] |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#docx-editor) | 常用 | 部分 | 把 m² 的上标经“更多 → Subscript”改为下标；没有字符位置提升/降低的入口；导出核对：上标 1→0、下标 1→2；新增提升 3 磅的文字：无 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#docx-editor) | 常用 | 部分 | 黄色突出显示经工具栏突出显示颜色改为绿色（背景 rgb(0, 255, 0)）；没有字符底纹入口，只能用突出显示代替；导出核对：黄色行示例已变绿色；新增字符底纹的文字：无 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#docx-editor) | 常用 | 部分 | 工具栏对齐下拉与段落对话框只有Left/Centered/Right/Justified，没有分散对齐，只能把居中段改为两端对齐（Justified）；导出核对：居中段的对齐为 both，不是分散对齐 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#docx-editor) | 常用 | 部分 | “格式 → Clear formatting”去掉了红色小三号直接格式（rgb(255, 0, 0) → rgb(0, 0, 0)），但同时把段落样式重置为 Normal，标题 1 格式也丢失；需再从样式列表重新套用 Heading 1 才恢复为样式格式（Ctrl+Space 无效） |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#docx-editor) | 常用 | 部分 | 用样式列表把正文段落改为 Heading 2，段首编号为“目标” |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#docx-editor) | 常用 | 部分 | “文件 → Page setup”可改页边距（上 1.46→1.2 in、左 1.1→1.3 in），但没有装订线及其位置的设置；导出核对：边距变化 top,left；装订线宽 567→567，位置在上=False（装订线位置未改） |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#docx-editor) | 常用 | 部分 | 页眉“Options → Header distance from edge”可把页眉距边界从 0.39 改为 0.6 英寸；页眉段落边框线没有入口（段落对话框与格式菜单都无边框设置）；导出核对：页眉边框 未变（[('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]）；页眉距边界 567→864 |
| [C07-02 跨页重复标题行](https://quirekit.github.io/docx-bench/probes/C07-02/index.md#docx-editor) | 常用 | 部分 | 右键“Insert row below”在标题行下方插入一行成功；右键菜单与“更多”里没有“重复标题行”开关（无表格属性） |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#docx-editor) | 常用 | 部分 | 斜线表头文字可改（“季度”后输入成功）；“更多 → Borders”只有All borders/Outside borders/Inside borders/Top border/Bottom border/Left border/Right border/No borders/Border Color/Border Color/Border style/Border width，没有斜线，无法删除斜线；导出核对：首格文字已改；左上斜线仍在，右上斜线仍在；已体现 改表头文字，缺 删除斜线 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#docx-editor) | 常用 | 部分 | 右键菜单“Vertical alignment”可把单元格改为底端对齐；没有单元格边距与文字方向设置；导出核对：变化的单元格数：边距 0，垂直对齐 1，文字方向 0；已体现 垂直对齐，缺 边距、文字方向 |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md#docx-editor) | 常用 | 部分 | 拖动第一列右边框改列宽（80→120px）；右键菜单与“更多”都没有“根据内容调整”；导出核对：列宽 [1200, 3000, 4826]→[1800, 2400, 4826]；布局 fixed→fixed；已体现 改列宽，缺 改为根据内容调整 |
| [C08-01 嵌入型图片](https://quirekit.github.io/docx-bench/probes/C08-01/index.md#docx-editor) | 常用 | 部分 | 选中居中大图拖动右下角手柄缩放（454×340 → 369×276px）；没有“更改图片”入口，只能删除后经“插入 → Image”重新插入（插入后本页图片 6 张） |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#docx-editor) | 常用 | 部分 | 选中形状只有缩放手柄，“更多”与右键菜单都没有填充色与线型设置；在形状内文字后输入成功；导出核对：形状 8→8 个；改变：文字；缺：填充、线型 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#docx-editor) | 常用 | 部分 | 在文本框“链接文本框的文字…”中输入文字成功；文本框没有边框设置入口；导出核对：文本框 4→4 个；文字变化 1 处，边框变化 0 处 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#docx-editor) | 常用 | 部分 | 图表面板“Colors”可把注册量系列改为 #00B050；没有数据标记样式与大小设置，只能在图表类型中整体切换“带/不带数据标记”；导出核对：改色的折线 ['注册量']，改标记的折线 无 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#docx-editor) | 常用 | 部分 | 图表面板把产品甲的值改为 80，扇区占比 42% → 58%；数据标签只能整体开关（关闭后带“类别：百分比”标签的图 1 个，再打开后 1 个，标签变成纯数值，原“类别：百分比”格式丢失），没有标签内容、位置与格式设置；导出核对：值变化的系列 ['占比']，数据标签变化的系列 无 |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md#docx-editor) | 常用 | 部分 | 右键“Edit link”把地址改为 https://example.net/changed；“插入 → Bookmark…”新增书签“新书签”；链接对话框只有显示文字与 URL，没有“本文档中的位置”，只能手工输入 #新书签 |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md#docx-editor) | 常用 | 部分 | 在右侧 Changes 面板对插入“请各部门提前十分钟到场”点 ✓ 接受、对删除“两天”点 × 拒绝，待处理修订 21 → 19，“两天”恢复为正文；导出核对：已接受的插入 ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落']，已拒绝（恢复）的删除 ['两天']；剩余修订 0 处；导出里再没有任何修订标记，其余修订被一并接受或丢失 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md#docx-editor) | 常用 | 部分 | 编号“(1)”是普通文字，选中数字改为 3 成功；公式本身是整体对象（双击后选区不显示文字、字体框显示 Cambria Math），没有公式编辑入口，无法修改显示公式内容（菜单中没有：Insert → Equation）；导出核对：公式内容改动 无；编号 ['1', '2']→['3', '2'] |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#docx-editor) | 常用 | 部分 | 纯文本控件中输入成功；下拉列表经控件旁“▾”选“选项三”成功；日期控件经日历按钮选 20 日成功；单击未选复选框后变为已选；导出核对：已体现 3/4：文字、下拉项、日期；导出缺陷：checkbox 内容为空 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#docx-editor) | 一般 | 仅保留 | 没有字符边框入口，无法添加或去掉字符边框；旁边可以输入 |
| [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md#docx-editor) | 一般 | 仅保留 | 没有隐藏文字格式入口，也没有显示隐藏文字的开关，无法设置或取消隐藏；旁边可以输入 |
| [C01-11 全部大写与小型大写字母](https://quirekit.github.io/docx-bench/probes/C01-11/index.md#docx-editor) | 一般 | 仅保留 | 没有全部大写/小型大写字母入口，Word 快捷键 ⌘⇧K 也无效（small-caps）；旁边可以输入 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#docx-editor) | 一般 | 不可用 | 阴影、空心、阴文、阳文效果本身不显示，也没有文字效果入口 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#docx-editor) | 一般 | 仅保留 | 没有首字下沉入口（格式菜单、插入菜单、右键菜单均无），无法改为悬挂或修改下沉行数；旁边可以输入 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md#docx-editor) | 一般 | 仅保留 | 样式列表只有段落样式（Normal、Heading 1、Heading 2、Probe Title、Probe Check、派生标题、继承层级 1、继承层级 2、继承层级 3、无基准样式），没有字符样式，无法给文字套用字符样式或修改字符样式颜色 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#docx-editor) | 一般 | 仅保留 | 表格右键菜单与“更多”中的表格项只有插入/删除行列、合并拆分、边框与底纹，没有表格样式选项（镶边行、末列） |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md#docx-editor) | 一般 | 仅保留 | 没有设置编号后字符（制表符/空格）的入口；段落对话框可改制表位，但不涉及编号后的分隔符；旁边可以输入 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#docx-editor) | 一般 | 仅保留 | 没有页面边框入口（页面设置、格式菜单、插入菜单均无） |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#docx-editor) | 一般 | 不可用 | 行号本身不显示，页面设置中也没有行号选项 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#docx-editor) | 一般 | 仅保留 | 页面设置没有“垂直对齐方式”，无法把居中改为顶端 |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md#docx-editor) | 一般 | 不可用 | 页面背景色本身不显示，也没有页面颜色入口 |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md#docx-editor) | 一般 | 仅保留 | 右键菜单与“更多”中的表格项没有行属性，无法开关“允许跨页断行” |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md#docx-editor) | 一般 | 仅保留 | 拖动表格左上角手柄（“Select entire table”）尝试移动浮动表格，相对页面位移 0,0；手柄只能选中整表，没有其他移动或定位入口（无表格属性） |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#docx-editor) | 一般 | 仅保留 | 选中浮动文本框后“更多”菜单没有图片/形状属性，也没有位置对话框，无法修改定位基准与偏移 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#docx-editor) | 一般 | 仅保留 | 选中图片打开“更多 → Image properties”，裁剪四项为灰色不可用（裁剪项不可用）；没有旋转角度与水平翻转入口 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#docx-editor) | 一般 | 仅保留 | 可选中曲线（缩放手柄），但“更多”与右键菜单没有线条颜色与箭头样式设置 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#docx-editor) | 一般 | 仅保留 | 组合对象可整体选中，但没有取消组合/组合入口，无法单独移动其中一个对象 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#docx-editor) | 一般 | 不可用 | SmartArt 区域只有空白占位框，节点与文字都不显示，无法修改节点文字或增加节点（探针中的 SmartArt 尚未在 Word 中制作，Word 参考页同样为空，见显示维度“待复核”） |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md#docx-editor) | 一般 | 仅保留 | 图表面板只有类型、标题、图例、数据标签、坐标轴与网格线开关、轴标题和数据，没有坐标轴最小值/最大值设置，无法修改坐标轴范围 |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md#docx-editor) | 一般 | 仅保留 | 右键日期域结果没有“更新域”，文件菜单没有文档属性入口，无法刷新日期或修改属性后更新属性域；旁边可以输入（菜单中没有：File → Properties） |
| [C10-06 计算域与 IF 域](https://quirekit.github.io/docx-bench/probes/C10-06/index.md#docx-editor) | 一般 | 仅保留 | 把“材料”改为 1500后选中合计按 F9，SUM 域结果仍为 2350；右键也没有“更新域”，无法更新计算域 |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md#docx-editor) | 一般 | 受损 | 按 Alt+F9 可显示域代码（MERGEFIELD 出现 1 → 6 次），但在代码中把“金额”改为“总额”后再按 Alt+F9，整个合并域变成普通文字“总额”，导出中该 MERGEFIELD 消失 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#docx-editor) | 一般 | 仅保留 | 没有“标记索引项”与“更新索引”入口（插入、引用与右键菜单均无），无法新增索引项并更新索引；旁边可以输入（菜单中没有：Insert → Index） |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#docx-editor) | 一般 | 不可用 | 带圈字符整体不显示（“缩小文字型：”后为空），无法修改圈内文字与圈形，也没有带圈字符入口；旁边可以输入 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#docx-editor) | 一般 | 不可用 | 纵横混排不生效，按普通横排文字显示；把“05”改为“06”可以，但没有纵横混排入口，特性本身不显示 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#docx-editor) | 一般 | 不可用 | 双行合一不生效，文字按单行显示、括号也不显示；文字改动可以输入，但没有双行合一入口，无法修改括号 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#docx-editor) | 一般 | 不可用 | 合并字符内容不显示（“合并字符（…）：”后为空），无法修改合并字符的文字，也没有合并字符入口；旁边可以输入 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#docx-editor) | 一般 | 仅保留 | 在竖排文本框中单击文字、双击文字后输入“（加）”，文字落在文本框外的锚点段落里，框内无法输入（框内文字整体旋转 90 度、汉字横躺）；选中文本框后“更多”与右键菜单没有文字方向入口，无法把竖排改为横排 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md#docx-editor) | 一般 | 仅保留 | 末行旁没有“+”添加按钮，重复节没有专门入口；右键表格的“Insert row below”为灰色（提示 the table target is no longer valid），无法新增重复项 |
| [C15-04 嵌入 Excel 对象](https://quirekit.github.io/docx-bench/probes/C15-04/index.md#docx-editor) | 一般 | 仅保留 | 嵌入对象显示为预览图，单击不能作为对象选中（“更多”菜单没有图片项）；拖动不能移动；没有双击编辑工作簿的入口（探针只带预览图，本身不可编辑） |
| [C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md#docx-editor) | 一般 | 部分 | 只有单删除线开关，没有双删除线入口；用工具栏删除线按钮取消删除线成功 |
| [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md#docx-editor) | 一般 | 部分 | 主题颜色经字体颜色的 Theme Colors 改为 Accent 2；字体列表没有“+标题/+正文”主题字体项，只能改成具体字体 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#docx-editor) | 一般 | 部分 | 艺术字文字可修改（输入成功），工具栏字体颜色能改文字颜色，但渐变、轮廓、阴影与变形本身不显示，也没有艺术字填充/效果入口 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#docx-editor) | 一般 | 部分 | 在续排脚注中输入“（改）”成功；但本页三条短脚注与长脚注开头不显示，只有下一页续排段落可编辑，无法核对第一页的短分隔线 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#docx-editor) | 一般 | 部分 | 单击旧式未选复选框后变为已选；单击/双击下拉型窗体域“乙方案”只会选中整个域，不弹出选项，无法改选其他项 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#docx-editor) | 冷门 | 不可用 | 绘图画布只显示“Unsupported drawing canvas”占位框，其中形状无法显示与选中 |
| [C15-05 嵌入字体](https://quirekit.github.io/docx-bench/probes/C15-05/index.md#docx-editor) | 冷门 | 部分 | 在示例文字后输入“新字”成功（字体 Source Han Serif SC）；探针尚未在 Word 中制作真实嵌入字体，无法验证新字是否用嵌入字体显示 |

### 编辑扣分项截图

*C01-03 下划线类型 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-after.webp)

*C01-06 字符间距与缩放 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-after.webp)

*C01-09 着重号 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-after.webp)

*C02-06 段落边框与底纹 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-after.webp)

*C02-09 中文版式 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-after.webp)

*C02-10 大纲级别 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-after.webp)

*C03-01 样式继承链 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-after.webp)

*C03-02 文档默认格式与正文样式 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-after.webp)

*C04-02 中文编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-after.webp)

*C04-04 继续编号与重新开始 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-after.webp)

*C04-05 正规形式编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-after.webp)

*C04-06 项目符号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-after.webp)

*C05-03 分节符类型 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-after.webp)

*C05-04 分栏 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-after.webp)

*C05-05 文档网格 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-after.webp)

*C05-09 文字水印与图片水印 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-after.webp)

*C06-04 页码格式与重新起始 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-after.webp)

*C07-10 表格对齐与缩进 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-after.webp)

*C07-11 不规则表格 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-after.webp)

*C08-12 VML 旧式形状 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-after.webp)

*C10-02 题注 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-after.webp)

*C10-03 交叉引用 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-after.webp)

*C13-01 行内公式 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-after.webp)

*C13-03 分式、根式、上下标 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-after.webp)

*C13-04 矩阵与分段函数 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-after.webp)

*C13-05 积分、求和与极限 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-after.webp)

*C13-06 旧式公式对象 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-after.webp)

*C14-01 拼音指南 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-after.webp)

*C01-02 字号与中文字号名 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-after.webp)

*C01-05 上标与下标、位置提升降低 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-after.webp)

*C01-07 突出显示与字符底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-after.webp)

*C02-01 对齐方式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-after.webp)

*C03-05 直接格式覆盖样式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-after.webp)

*C04-03 标题编号与标题样式关联 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-after.webp)

*C05-02 页边距与装订线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-after.webp)

*C06-07 页眉边框线与距边界距离 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-after.webp)

*C07-02 跨页重复标题行 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-after.webp)

*C07-05 斜线表头 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-after.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-after.webp)

*C07-07 固定列宽与根据内容调整 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-after.webp)

*C08-01 嵌入型图片 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-01-after.webp)

*C08-05 预设形状与填充线条 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-after.webp)

*C08-08 文本框与链接文本框 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-after.webp)

*C09-02 折线图与组合图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-after.webp)

*C10-04 超链接与书签 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-after.webp)

*C12-01 插入与删除修订 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-after.webp)

*C13-02 显示公式与公式编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-after.webp)

*C15-01 内容控件 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-after.webp)

*C01-08 字符边框 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-08-after.webp)

*C01-10 隐藏文字 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-10-after.webp)

*C01-11 全部大写与小型大写字母 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-11-after.webp)

*C01-12 文字效果 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-12-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-12-after.webp)

*C02-08 首字下沉与悬挂 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-08-after.webp)

*C03-03 字符样式与链接样式 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-03-after.webp)

*C03-04 表格样式与条件格式 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-04-after.webp)

*C04-07 编号后的制表符与空格 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-07-after.webp)

*C05-06 页面边框 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-06-after.webp)

*C05-07 行号 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-07-after.webp)

*C05-08 页面垂直对齐 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-08-after.webp)

*C05-10 页面背景色 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-10-after.webp)

*C07-03 行跨页断开与禁止断开 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-03-after.webp)

*C07-08 浮动表格与文字环绕 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-08-after.webp)

*C08-03 定位基准 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-03-after.webp)

*C08-04 裁剪、旋转与翻转 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-04-after.webp)

*C08-06 自由曲线与箭头 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-06-after.webp)

*C08-07 组合对象 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-07-after.webp)

*C08-09 SmartArt · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-09-after.webp)

*C09-04 散点图 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-04-after.webp)

*C10-05 日期与文档属性域 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-05-after.webp)

*C10-06 计算域与 IF 域 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-06-after.webp)

*C10-07 邮件合并域 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-07-after.webp)

*C10-08 索引 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-08-after.webp)

*C14-02 带圈字符 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-02-after.webp)

*C14-03 纵横混排 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-03-after.webp)

*C14-04 双行合一 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-04-after.webp)

*C14-05 合并字符 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-05-after.webp)

*C14-06 竖排文字 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-06-after.webp)

*C15-02 重复节内容控件 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-02-after.webp)

*C15-04 嵌入 Excel 对象 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-04-after.webp)

*C01-04 删除线与双删除线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-04-after.webp)

*C01-13 主题字体与主题颜色 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-13-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-13-after.webp)

*C08-10 艺术字 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-10-after.webp)

*C11-04 脚注分隔线与续接分隔线 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-04-after.webp)

*C15-03 旧式窗体域 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-03-after.webp)

*C08-11 绘图画布 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-11-after.webp)

*C15-05 嵌入字体 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-05-after.webp)

## 往返扣分项（0 项未得满分，117 项满分）

没有扣分项。

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-docx-editor/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-docx-editor/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-docx-editor/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/mroffice-vs-docx-editor/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-docx-editor/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/wordcraft-vs-docx-editor/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/genoffice-vs-docx-editor/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/euro-office-vs-docx-editor/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/docx-editor-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/docx-editor-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/docx-editor-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
