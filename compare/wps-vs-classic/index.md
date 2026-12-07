# WPS 桌面版 与 QuireKit Classic 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/wps-vs-classic/ · zh-CN: https://quirekit.github.io/docx-bench/compare/wps-vs-classic/index.md · en: https://quirekit.github.io/docx-bench/en/compare/wps-vs-classic/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) | **95.4** | 91.4 | 100.0 | 98.5 | 91.0 | 92.9 | 83.3 | 12.1.29182 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) | **84.9** | 84.3 | 76.0 | 99.7 | 88.7 | 73.8 | 66.7 | main 0402ffd43f |

下表只列两者判定不同的探针（74 个），按维度标出各自的等级；相同的维度标“同”。加权计，WPS 桌面版 领先 194 分权重，QuireKit Classic 领先 43 分权重。表格下方是两者的逐项截图，点探针名看原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | WPS 桌面版 | QuireKit Classic | WPS 桌面版 | QuireKit Classic | WPS 桌面版 | QuireKit Classic |
| [C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) | 常用 | 正确 | 错误 | 可编辑（约定） | 部分 | 同 |  |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md) | 一般 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md) | 常用 | 偏差 | 正确 | 可编辑（约定） | 部分 | 同 |  |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md) | 一般 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md) | 一般 | 正确 | 错误 | 可编辑（约定） | 不可用 | 同 |  |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md) | 一般 | 正确 | 偏差 | 可编辑（约定） | 受损 | 同 |  |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md) | 一般 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md) | 一般 | 偏差 | 错误 | 可编辑（约定） | 部分 | 同 |  |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) | 冷门 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 正确 | 缺失 | 可编辑（约定） | 部分 | 同 |  |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 部分 | 同 |  |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md) | 一般 | 偏差 | 正确 | 可编辑（约定） | 仅保留 | 同 |  |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) | 一般 | 正确 | 错误 | 可编辑（约定） | 仅保留 | 同 |  |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md) | 一般 | 同 |  | 可编辑（约定） | 不可用 | 保留 | 部分 |
| [C12-04 表格行插入删除修订](https://quirekit.github.io/docx-bench/probes/C12-04/index.md) | 一般 | 偏差 | 正确 | 可编辑（约定） | 部分 | 同 |  |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 部分 | 部分 | 保留 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) | 常用 | 偏差 | 正确 | 可编辑（约定） | 部分 | 同 |  |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) | 一般 | 偏差 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 部分 | 同 |  |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) | 一般 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C15-04 嵌入 Excel 对象](https://quirekit.github.io/docx-bench/probes/C15-04/index.md) | 一般 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) | 冷门 | 正确 | 错误 | 同 |  | 同 |  |
| [C16-03 复杂文字](https://quirekit.github.io/docx-bench/probes/C16-03/index.md) | 冷门 | 偏差 | 正确 | 同 |  | 同 |  |

## 逐项截图

*C01-01 中西文分设字体：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C01/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C01/p01.webp)

*C01-01 中西文分设字体：编辑后*

- ![WPS 桌面版 编辑后](https://quirekit.github.io/docx-bench/img/wps/C01/edit/C01-01-after.webp)
- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-after.webp)

*C01-05 上标与下标、位置提升降低：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C01/p06.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C01/p05.webp)

*C01-05 上标与下标、位置提升降低：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-after.webp)

*C01-06 字符间距与缩放：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C01/p07.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C01/p06.webp)

*C01-06 字符间距与缩放：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)

*C01-07 突出显示与字符底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C01/p08.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C01/p07.webp)

*C01-08 字符边框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C01/p09.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C01/p08.webp)

*C01-08 字符边框：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-08-after.webp)

*C01-09 着重号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WPS 桌面版 p10](https://quirekit.github.io/docx-bench/img/wps/C01/p10.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)

*C01-09 着重号：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)

*C01-12 文字效果：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C01/p13.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C01/p12.webp)

*C01-13 主题字体与主题颜色：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![WPS 桌面版 p14](https://quirekit.github.io/docx-bench/img/wps/C01/p14.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C01/p13.webp)

*C01-13 主题字体与主题颜色：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-after.webp)

*C02-01 对齐方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C02/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C02/p01.webp)

*C02-02 缩进：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C02/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C02/p02.webp)

*C02-02 缩进：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-after.webp)

*C02-05 制表位：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C02/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C02/p05.webp)

*C02-05 制表位：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)

*C02-08 首字下沉与悬挂：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WPS 桌面版 p12](https://quirekit.github.io/docx-bench/img/wps/C02/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C02/p12.webp)

*C02-09 中文版式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C02/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C02/p13.webp)

*C02-09 中文版式：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)

*C03-02 文档默认格式与正文样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C03/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C03/p02.webp)

*C03-02 文档默认格式与正文样式：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-after.webp)

*C03-04 表格样式与条件格式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C03/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C03/p04.webp)

*C03-05 直接格式覆盖样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C03/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C03/p05.webp)

*C03-05 直接格式覆盖样式：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-after.webp)

*C04-02 中文编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)

*C04-03 标题编号与标题样式关联：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C04/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C04/p03.webp)

*C04-05 正规形式编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C04/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C04/p05.webp)

*C04-05 正规形式编号：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-after.webp)

*C04-06 项目符号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C04/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C04/p06.webp)

*往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export/p06.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C04/reopen/export-edited/p06.webp)

*C04-07 编号后的制表符与空格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C04/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C04/p07.webp)

*C04-07 编号后的制表符与空格：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-after.webp)

*C05-02 页边距与装订线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C05/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C05/p04.webp)

*C05-02 页边距与装订线：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-after.webp)

*C05-03 分节符类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C05/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C05/p05.webp)

*C05-03 分节符类型：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-after.webp)

*C05-04 分栏：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C05/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C05/p09.webp)

*C05-09 文字水印与图片水印：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WPS 桌面版 p16](https://quirekit.github.io/docx-bench/img/wps/C05/p16.webp)
- ![QuireKit Classic p15](https://quirekit.github.io/docx-bench/img/classic/C05/p15.webp)

*C05-09 文字水印与图片水印：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-after.webp)

*C06-04 页码格式与重新起始：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C06/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C06/p07.webp)

*C06-04 页码格式与重新起始：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-after.webp)

*C06-05 第 X 页共 Y 页：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![WPS 桌面版 p11](https://quirekit.github.io/docx-bench/img/wps/C06/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C06/p11.webp)

*C06-05 第 X 页共 Y 页：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-after.webp)

*C06-06 页眉中的图片、表格与浮动对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C06/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C06/p13.webp)

*C06-06 页眉中的图片、表格与浮动对象：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-06-after.webp)

*C06-07 页眉边框线与距边界距离：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![WPS 桌面版 p14](https://quirekit.github.io/docx-bench/img/wps/C06/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C06/p14.webp)

*C06-07 页眉边框线与距边界距离：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-after.webp)

*C07-05 斜线表头：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C07/p09.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C07/p08.webp)

*C07-05 斜线表头：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-after.webp)

*C07-07 固定列宽与根据内容调整：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WPS 桌面版 p11](https://quirekit.github.io/docx-bench/img/wps/C07/p11.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C07/p10.webp)

*C07-07 固定列宽与根据内容调整：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)

*C07-08 浮动表格与文字环绕：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![WPS 桌面版 p12](https://quirekit.github.io/docx-bench/img/wps/C07/p12.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C07/p11.webp)

*C07-08 浮动表格与文字环绕：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-08-after.webp)

*C07-10 表格对齐与缩进：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WPS 桌面版 p14](https://quirekit.github.io/docx-bench/img/wps/C07/p14.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C07/p13.webp)

*C07-10 表格对齐与缩进：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-after.webp)

*C07-11 不规则表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WPS 桌面版 p15](https://quirekit.github.io/docx-bench/img/wps/C07/p15.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C07/p14.webp)

*C07-11 不规则表格：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-after.webp)

*C08-02 环绕方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C08/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C08/p02.webp)

*C08-02 环绕方式：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-after.webp)

*C08-03 定位基准：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C08/p04.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)

*C08-03 定位基准：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-after.webp)

*C08-04 裁剪、旋转与翻转：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C08/p06.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C08/p04.webp)

*C08-05 预设形状与填充线条：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C08/p07.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)

*C08-06 自由曲线与箭头：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C08/p08.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C08/p06.webp)

*C08-06 自由曲线与箭头：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-after.webp)

*C08-07 组合对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![WPS 桌面版 p09](https://quirekit.github.io/docx-bench/img/wps/C08/p09.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C08/p07.webp)

*C08-07 组合对象：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-07-after.webp)

*C08-09 SmartArt：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![WPS 桌面版 p11](https://quirekit.github.io/docx-bench/img/wps/C08/p11.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C08/p09.webp)

*C08-09 SmartArt：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-after.webp)

*C08-10 艺术字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS 桌面版 p12](https://quirekit.github.io/docx-bench/img/wps/C08/p12.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C08/p10.webp)

*C08-10 艺术字：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-10-after.webp)

*C08-11 绘图画布：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WPS 桌面版 p13](https://quirekit.github.io/docx-bench/img/wps/C08/p13.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C08/p11.webp)

*C08-11 绘图画布：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-11-after.webp)

*C08-12 VML 旧式形状：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WPS 桌面版 p14](https://quirekit.github.io/docx-bench/img/wps/C08/p14.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C08/p12.webp)

*C08-12 VML 旧式形状：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-after.webp)

*C09-01 柱形图与条形图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)

*C09-01 柱形图与条形图：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)

*C09-02 折线图与组合图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C09/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C09/p02.webp)

*C09-02 折线图与组合图：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C09/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C09/p03.webp)

*C09-03 饼图与圆环图：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-after.webp)

*C09-04 散点图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C09/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C09/p04.webp)

*C09-04 散点图：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-04-after.webp)

*C10-07 邮件合并域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WPS 桌面版 p07](https://quirekit.github.io/docx-bench/img/wps/C10/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C10/p07.webp)

*C10-07 邮件合并域：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-07-after.webp)

*C10-08 索引：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C10/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C10/p08.webp)

*C10-08 索引：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-08-after.webp)

*C11-02 跨页续排的长脚注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C11/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C11/p03.webp)

*C11-04 脚注分隔线与续接分隔线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS 桌面版 p08](https://quirekit.github.io/docx-bench/img/wps/C11/p08.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C11/p07.webp)

*C12-01 插入与删除修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C12/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C12/p01.webp)

*C12-02 格式修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C12/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C12/p02.webp)

*C12-03 移动修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C12/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C12/p03.webp)

*C12-03 移动修订：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-after.webp)

*往返：QuireKit Classic 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word 打开QuireKit Classic原样导出](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export/p03.webp)
- ![Word 打开QuireKit Classic编辑后导出](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export-edited/p03.webp)

*C12-04 表格行插入删除修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C12/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C12/p04.webp)

*C12-04 表格行插入删除修订：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-04-after.webp)

*C12-05 批注、回复与已解决：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C12/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C12/p05.webp)

*往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p05.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p05.webp)

*C12-06 多作者：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C12/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C12/p06.webp)

*C12-06 多作者：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-after.webp)

*往返：WPS 桌面版 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开WPS 桌面版原样导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export/p06.webp)
- ![Word 打开WPS 桌面版编辑后导出](https://quirekit.github.io/docx-bench/img/wps/C12/reopen/export-edited/p06.webp)

*C13-02 显示公式与公式编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C13/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C13/p02.webp)

*C13-04 矩阵与分段函数：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C13/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C13/p04.webp)

*C13-04 矩阵与分段函数：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-after.webp)

*C13-05 积分、求和与极限：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C13/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C13/p05.webp)

*C13-06 旧式公式对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C13/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C13/p06.webp)

*C13-06 旧式公式对象：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)

*C14-01 拼音指南：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C14/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C14/p01.webp)

*C14-01 拼音指南：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-after.webp)

*C14-02 带圈字符：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C14/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C14/p02.webp)

*C14-02 带圈字符：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-02-after.webp)

*C14-03 纵横混排：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C14/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C14/p03.webp)

*C14-03 纵横混排：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-03-after.webp)

*C14-04 双行合一：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C14/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C14/p04.webp)

*C14-04 双行合一：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-after.webp)

*C14-05 合并字符：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![WPS 桌面版 p05](https://quirekit.github.io/docx-bench/img/wps/C14/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C14/p05.webp)

*C14-05 合并字符：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-05-after.webp)

*C14-06 竖排文字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WPS 桌面版 p06](https://quirekit.github.io/docx-bench/img/wps/C14/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C14/p06.webp)

*C14-06 竖排文字：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-06-after.webp)

*C15-01 内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C15/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C15/p01.webp)

*C15-01 内容控件：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-after.webp)

*C15-02 重复节内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![WPS 桌面版 p02](https://quirekit.github.io/docx-bench/img/wps/C15/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C15/p02.webp)

*C15-02 重复节内容控件：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-02-after.webp)

*C15-03 旧式窗体域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C15/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C15/p03.webp)

*C15-03 旧式窗体域：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-03-after.webp)

*C15-04 嵌入 Excel 对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p04.webp)
- ![WPS 桌面版 p04](https://quirekit.github.io/docx-bench/img/wps/C15/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C15/p04.webp)

*C15-04 嵌入 Excel 对象：编辑后*

- ![QuireKit Classic 编辑后](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-after.webp)

*C16-01 从右到左段落与表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WPS 桌面版 p01](https://quirekit.github.io/docx-bench/img/wps/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)

*C16-03 复杂文字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS 桌面版 p03](https://quirekit.github.io/docx-bench/img/wps/C16/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C16/p03.webp)

[WPS 桌面版 全部扣分项](https://quirekit.github.io/docx-bench/products/wps/index.md)[QuireKit Classic 全部扣分项](https://quirekit.github.io/docx-bench/products/classic/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
