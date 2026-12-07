# QuireKit Classic 与 MROffice 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/classic-vs-mroffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/classic-vs-mroffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/classic-vs-mroffice/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) | **84.9** | 84.3 | 76.0 | 99.7 | 88.7 | 73.8 | 66.7 | main 0402ffd43f |
| 2 | [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) | **79.1** | 70.9 | 78.8 | 100.0 | 75.0 | 60.0 | 83.3 | 0.1.10 |

下表只列两者判定不同的探针（55 个），按维度标出各自的等级；相同的维度标“同”。加权计，QuireKit Classic 领先 114 分权重，MROffice 领先 71 分权重。表格下方是两者的逐项截图，点探针名看原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | QuireKit Classic | MROffice | QuireKit Classic | MROffice | QuireKit Classic | MROffice |
| [C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C01-02 字号与中文字号名](https://quirekit.github.io/docx-bench/probes/C01-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) | 常用 | 错误 | 正确 | 部分 | 可编辑 | 同 |  |
| [C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md) | 常用 | 正确 | 错误 | 部分 | 可编辑 | 同 |  |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) | 常用 | 正确 | 偏差 | 部分 | 可编辑 | 同 |  |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) | 常用 | 正确 | 偏差 | 部分 | 受损 | 同 |  |
| [C04-01 多级列表](https://quirekit.github.io/docx-bench/probes/C04-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) | 常用 | 正确 | 错误 | 部分 | 可编辑 | 同 |  |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md) | 一般 | 正确 | 缺失 | 同 |  | 同 |  |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md) | 常用 | 同 |  | 可编辑 | 受损 | 同 |  |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md) | 一般 | 错误 | 正确 | 同 |  | 同 |  |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md) | 常用 | 正确 | 错误 | 可编辑 | 部分 | 同 |  |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 缺失 | 偏差 | 部分 | 可编辑 | 同 |  |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) | 常用 | 偏差 | 正确 | 部分 | 可编辑 | 同 |  |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) | 常用 | 同 |  | 仅保留 | 部分 | 同 |  |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) | 一般 | 错误 | 偏差 | 同 |  | 同 |  |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md) | 常用 | 正确 | 错误 | 可编辑 | 部分 | 同 |  |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md) | 常用 | 正确 | 错误 | 可编辑 | 部分 | 同 |  |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) | 一般 | 正确 | 错误 | 同 |  | 同 |  |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) | 常用 | 正确 | 偏差 | 部分 | 可编辑 | 同 |  |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) | 冷门 | 错误 | 偏差 | 同 |  | 同 |  |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |

## 逐项截图

*C01-01 中西文分设字体：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C01/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C01/p01.webp)

*C01-01 中西文分设字体：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-01-after.webp)

*C01-02 字号与中文字号名：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C01/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C01/p02.webp)

*C01-02 字号与中文字号名：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-02-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-after.webp)

*C01-05 上标与下标、位置提升降低：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C01/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C01/p05.webp)

*C01-05 上标与下标、位置提升降低：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-05-after.webp)

*C01-06 字符间距与缩放：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C01/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C01/p06.webp)

*C01-06 字符间距与缩放：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-06-after.webp)

*C01-09 着重号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C01/p09.webp)

*C01-09 着重号：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-09-after.webp)

*C02-02 缩进：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C02/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C02/p02.webp)

*C02-02 缩进：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-02-after.webp)

*C02-05 制表位：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C02/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C02/p05.webp)

*C02-05 制表位：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-05-after.webp)

*C02-09 中文版式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C02/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C02/p13.webp)

*C02-09 中文版式：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C02/edit/C02-09-after.webp)

*C02-10 大纲级别：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)

*C03-01 样式继承链：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)

*C03-01 样式继承链：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-01-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)

*C03-03 字符样式与链接样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C03/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C03/p03.webp)

*C03-05 直接格式覆盖样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)

*C03-05 直接格式覆盖样式：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)

*C04-01 多级列表：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C04/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C04/p01.webp)

*C04-01 多级列表：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-01-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)

*C04-02 中文编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C04/p02.webp)

*C04-03 标题编号与标题样式关联：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)

*C04-06 项目符号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)

*C04-07 编号后的制表符与空格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)

*C05-02 页边距与装订线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C05/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C05/p04.webp)

*C05-02 页边距与装订线：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-02-after.webp)

*C05-03 分节符类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)

*C05-03 分节符类型：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-03-after.webp)

*C05-05 文档网格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C05/p10.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)

*C05-06 页面边框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C05/p11.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C05/p10.webp)

*C05-07 行号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C05/p12.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C05/p11.webp)

*C05-09 文字水印与图片水印：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![QuireKit Classic p15](https://quirekit.github.io/docx-bench/img/classic/C05/p15.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)

*C06-01 首页不同：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C06/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C06/p01.webp)

*C06-01 首页不同：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-01-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)

*C06-05 第 X 页共 Y 页：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)

*C06-07 页眉边框线与距边界距离：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C06/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C06/p14.webp)

*C06-07 页眉边框线与距边界距离：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-07-after.webp)

*C07-06 单元格边距、垂直对齐与文字方向：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)

*C07-07 固定列宽与根据内容调整：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C07/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C07/p10.webp)

*C07-07 固定列宽与根据内容调整：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-07-after.webp)

*C07-08 浮动表格与文字环绕：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C07/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C07/p11.webp)

*C07-10 表格对齐与缩进：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C07/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C07/p13.webp)

*C07-10 表格对齐与缩进：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-after.webp)

*C08-02 环绕方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C08/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C08/p02.webp)

*C08-03 定位基准：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C08/p03.webp)

*C08-04 裁剪、旋转与翻转：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C08/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C08/p04.webp)

*C08-05 预设形状与填充线条：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C08/p05.webp)

*C08-07 组合对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C08/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C08/p07.webp)

*C08-08 文本框与链接文本框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C08/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C08/p08.webp)

*C08-08 文本框与链接文本框：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-08-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-after.webp)

*C08-12 VML 旧式形状：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C08/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C08/p12.webp)

*C08-12 VML 旧式形状：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-12-after.webp)

*C09-01 柱形图与条形图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C09/p01.webp)

*C09-01 柱形图与条形图：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-01-after.webp)

*C09-02 折线图与组合图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C09/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C09/p02.webp)

*C09-02 折线图与组合图：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-after.webp)

*C10-02 题注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C10/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C10/p02.webp)

*C10-02 题注：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-02-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-after.webp)

*C10-03 交叉引用：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C10/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C10/p03.webp)

*C10-03 交叉引用：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-03-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-after.webp)

*C10-05 日期与文档属性域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)

*C10-08 索引：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C10/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C10/p08.webp)

*C11-01 脚注编号格式与每页重新编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C11/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C11/p01.webp)

*C11-01 脚注编号格式与每页重新编号：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-01-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-after.webp)

*C11-02 跨页续排的长脚注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)

*C11-03 尾注位置：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C11/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)

*C11-03 尾注位置：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C11/edit/C11-03-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)

*C11-04 脚注分隔线与续接分隔线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C11/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C11/p07.webp)

*C12-01 插入与删除修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C12/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C12/p01.webp)

*C12-01 插入与删除修订：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-01-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)

*C13-03 分式、根式、上下标：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)

*C13-03 分式、根式、上下标：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-03-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)

*C13-04 矩阵与分段函数：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)

*C13-04 矩阵与分段函数：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-04-after.webp)

*C13-06 旧式公式对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C13/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C13/p06.webp)

*C13-06 旧式公式对象：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)
- ![MROffice 编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-06-after.webp)

*C15-02 重复节内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C15/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C15/p02.webp)

*C15-03 旧式窗体域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C15/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C15/p03.webp)

*C16-01 从右到左段落与表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)

*C17-04 主题：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C17/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C17/p04.webp)

[QuireKit Classic 全部扣分项](https://quirekit.github.io/docx-bench/products/classic/index.md)[MROffice 全部扣分项](https://quirekit.github.io/docx-bench/products/mroffice/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
