# MROffice 与 GenOffice 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/mroffice-vs-genoffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/mroffice-vs-genoffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-genoffice/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) | **78.8** | 70.4 | 78.8 | 100.0 | 74.6 | 59.3 | 83.3 | 0.1.10 |
| 2 | [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) | **76.9** | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 | 0.14.96 |

下表只列两者判定不同的探针（68 个），按维度标出各自的等级；相同的维度标“同”。加权计，MROffice 领先 125 分权重，GenOffice 领先 105 分权重。表格下方是两者的逐项截图，点探针名看原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | MROffice | GenOffice | MROffice | GenOffice | MROffice | GenOffice |
| [C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C01-02 字号与中文字号名](https://quirekit.github.io/docx-bench/probes/C01-02/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md) | 常用 | 偏差 | 正确 | 部分 | 可编辑 | 同 |  |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) | 常用 | 偏差 | 正确 | 受损 | 可编辑 | 同 |  |
| [C04-01 多级列表](https://quirekit.github.io/docx-bench/probes/C04-01/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md) | 常用 | 同 |  | 仅保留 | 部分 | 同 |  |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) | 常用 | 错误 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) | 常用 | 错误 | 正确 | 可编辑 | 部分 | 同 |  |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md) | 常用 | 偏差 | 错误 | 同 |  | 同 |  |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md) | 一般 | 偏差 | 缺失 | 同 |  | 同 |  |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md) | 常用 | 正确 | 偏差 | 受损 | 部分 | 同 |  |
| [C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md) | 常用 | 正确 | 偏差 | 受损 | 可编辑 | 同 |  |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md) | 常用 | 错误 | 偏差 | 受损 | 可编辑 | 同 |  |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) | 一般 | 错误 | 偏差 | 同 |  | 同 |  |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) | 常用 | 正确 | 错误 | 可编辑 | 部分 | 同 |  |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md) | 一般 | 正确 | 错误 | 同 |  | 同 |  |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) | 冷门 | 正确 | 错误 | 同 |  | 同 |  |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 偏差 | 错误 | 可编辑 | 部分 | 同 |  |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 仅保留 | 同 |  |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) | 常用 | 正确 | 错误 | 部分 | 仅保留 | 同 |  |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md) | 常用 | 同 |  | 部分 | 仅保留 | 同 |  |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) | 常用 | 错误 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) | 一般 | 错误 | 偏差 | 同 |  | 同 |  |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md) | 常用 | 偏差 | 正确 | 部分 | 可编辑 | 同 |  |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md) | 常用 | 偏差 | 错误 | 同 |  | 同 |  |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) | 常用 | 偏差 | 错误 | 可编辑 | 受损 | 同 |  |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md) | 一般 | 错误 | 偏差 | 同 |  | 同 |  |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) | 一般 | 缺失 | 偏差 | 同 |  | 同 |  |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) | 一般 | 错误 | 正确 | 同 |  | 同 |  |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) | 一般 | 偏差 | 缺失 | 同 |  | 同 |  |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) | 冷门 | 偏差 | 正确 | 同 |  | 同 |  |

## 逐项截图

*C01-01 中西文分设字体：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C01/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C01/p01.webp)

*C01-01 中西文分设字体：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

*C01-02 字号与中文字号名：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C01/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C01/p02.webp)

*C01-02 字号与中文字号名：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-02-after.webp)

*C01-06 字符间距与缩放：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*C01-08 字符边框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C01/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C01/p08.webp)

*C02-01 对齐方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)

*C02-02 缩进：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C02/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C02/p02.webp)

*C02-02 缩进：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)

*C02-06 段落边框与底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*C02-10 大纲级别：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C02/p14.webp)

*C03-01 样式继承链：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C03/p01.webp)

*C03-01 样式继承链：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-01-after.webp)

*C03-02 文档默认格式与正文样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C03/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C03/p02.webp)

*C03-02 文档默认格式与正文样式：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-02-after.webp)

*C03-04 表格样式与条件格式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C03/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

*C03-05 直接格式覆盖样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)

*C03-05 直接格式覆盖样式：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C03/edit/C03-05-after.webp)

*C04-01 多级列表：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C04/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C04/p01.webp)

*C04-01 多级列表：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-01-after.webp)

*C04-02 中文编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)

*C04-02 中文编号：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

*C04-03 标题编号与标题样式关联：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*C04-03 标题编号与标题样式关联：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

*C04-05 正规形式编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C04/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C04/p05.webp)

*C04-05 正规形式编号：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

*C04-06 项目符号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*C04-06 项目符号：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-06-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

*C04-07 编号后的制表符与空格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C04/p07.webp)

*C05-02 页边距与装订线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C05/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C05/p04.webp)

*C05-02 页边距与装订线：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-after.webp)

*C05-03 分节符类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C05/p05.webp)

*C05-03 分节符类型：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-after.webp)

*C05-04 分栏：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C05/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*C05-05 文档网格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C05/p10.webp)

*C05-06 页面边框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C05/p10.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

*C05-09 文字水印与图片水印：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)
- ![GenOffice p15](https://quirekit.github.io/docx-bench/img/genoffice/C05/p15.webp)

*C06-01 首页不同：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)

*C06-01 首页不同：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

*C06-02 奇偶页不同：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)

*C06-02 奇偶页不同：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

*C06-03 链接到前一节与断开：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)

*C06-03 链接到前一节与断开：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

*C06-04 页码格式与重新起始：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)

*C06-04 页码格式与重新起始：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-04-after.webp)

*C06-05 第 X 页共 Y 页：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)

*C06-05 第 X 页共 Y 页：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-05-after.webp)

*C06-07 页眉边框线与距边界距离：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*C06-07 页眉边框线与距边界距离：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-after.webp)

*C07-01 横向与纵向合并：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)

*C07-01 横向与纵向合并：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

*C07-03 行跨页断开与禁止断开：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)

*C07-06 单元格边距、垂直对齐与文字方向：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C07/p09.webp)

*C07-09 边框冲突与单元格底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*C07-09 边框冲突与单元格底纹：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-09-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

*C07-10 表格对齐与缩进：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C07/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C07/p13.webp)

*C07-10 表格对齐与缩进：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-after.webp)

*C07-11 不规则表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)

*C07-11 不规则表格：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)

*C08-04 裁剪、旋转与翻转：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C08/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C08/p04.webp)

*C08-05 预设形状与填充线条：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*C08-05 预设形状与填充线条：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

*C08-06 自由曲线与箭头：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

*C08-07 组合对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C08/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)

*C08-11 绘图画布：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C08/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

*C08-12 VML 旧式形状：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*C08-12 VML 旧式形状：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-12-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

*C09-01 柱形图与条形图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*C09-01 柱形图与条形图：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)

*C09-02 折线图与组合图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*C09-02 折线图与组合图：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)

*C09-03 饼图与圆环图：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)

*C09-04 散点图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C09/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C09/p04.webp)

*C10-01 目录：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C10/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C10/p01.webp)

*C10-01 目录：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

*C10-05 日期与文档属性域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C10/p05.webp)

*C10-08 索引：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C10/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C10/p08.webp)

*C11-02 跨页续排的长脚注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)

*C11-02 跨页续排的长脚注：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

*C11-03 尾注位置：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)

*C11-03 尾注位置：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-03-after.webp)

*C11-04 脚注分隔线与续接分隔线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C11/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C11/p07.webp)

*C12-01 插入与删除修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C12/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C12/p01.webp)

*C12-01 插入与删除修订：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-01-after.webp)

*C12-02 格式修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C12/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C12/p02.webp)

*C12-03 移动修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C12/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C12/p03.webp)

*C12-06 多作者：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C12/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C12/p06.webp)

*C12-06 多作者：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-after.webp)

*C13-01 行内公式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*C13-03 分式、根式、上下标：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C13/p03.webp)

*C13-03 分式、根式、上下标：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-03-after.webp)

*C13-04 矩阵与分段函数：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*C13-04 矩阵与分段函数：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-04-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

*C13-05 积分、求和与极限：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)

*C14-01 拼音指南：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C14/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C14/p01.webp)

*C14-01 拼音指南：编辑后*

- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-after.webp)

*C14-02 带圈字符：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

*C14-03 纵横混排：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)

*C14-06 竖排文字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C14/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C14/p06.webp)

*C15-01 内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C15/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C15/p01.webp)

*C15-02 重复节内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C15/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C15/p02.webp)

*C15-03 旧式窗体域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C15/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C15/p03.webp)

*C16-01 从右到左段落与表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C16/p01.webp)

[MROffice 全部扣分项](https://quirekit.github.io/docx-bench/products/mroffice/index.md)[GenOffice 全部扣分项](https://quirekit.github.io/docx-bench/products/genoffice/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
