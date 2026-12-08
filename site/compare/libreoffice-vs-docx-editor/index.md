# LibreOffice 与 docx-editor 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/libreoffice-vs-docx-editor/ · zh-CN: https://quirekit.github.io/docx-bench/compare/libreoffice-vs-docx-editor/index.md · en: https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-docx-editor/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [LibreOffice](https://quirekit.github.io/docx-bench/products/libreoffice/index.md) | **78.6** | 73.9 | 86.3 | 78.7 | 75.0 | 70.9 | 83.3 | 26.8.3 |
| 2 | [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) | **72.6** | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 | 2.43.0 |

下表只列两者判定不同的探针（87 个），按维度标出各自的等级；相同的维度标“同”。加权计，LibreOffice 领先 186 分权重，docx-editor 领先 188 分权重。表格下方是两者的逐项截图，点探针名看原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | LibreOffice | docx-editor | LibreOffice | docx-editor | LibreOffice | docx-editor |
| [C01-02 字号与中文字号名](https://quirekit.github.io/docx-bench/probes/C01-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 仅保留 | 部分 | 保留 |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 同 |  |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) | 常用 | 偏差 | 缺失 | 可编辑 | 不可用 | 同 |  |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md) | 一般 | 偏差 | 缺失 | 同 |  | 同 |  |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 部分 | 保留 |
| [C02-07 分页控制](https://quirekit.github.io/docx-bench/probes/C02-07/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md) | 一般 | 错误 | 偏差 | 同 |  | 丢失 | 保留 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) | 常用 | 错误 | 正确 | 部分 | 仅保留 | 部分 | 保留 |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md) | 常用 | 偏差 | 正确 | 可编辑 | 仅保留 | 同 |  |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 同 |  |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 部分 | 保留 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) | 常用 | 偏差 | 正确 | 可编辑 | 部分 | 同 |  |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md) | 常用 | 偏差 | 正确 | 可编辑 | 仅保留 | 同 |  |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C04-04 继续编号与重新开始](https://quirekit.github.io/docx-bench/probes/C04-04/index.md) | 常用 | 同 |  | 部分 | 仅保留 | 同 |  |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 同 |  |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 部分 | 保留 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) | 常用 | 错误 | 正确 | 部分 | 仅保留 | 同 |  |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md) | 常用 | 偏差 | 正确 | 部分 | 仅保留 | 同 |  |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 同 |  |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md) | 一般 | 缺失 | 正确 | 同 |  | 同 |  |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) | 常用 | 同 |  | 部分 | 受损 | 同 |  |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md) | 一般 | 正确 | 缺失 | 同 |  | 同 |  |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 同 |  |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C07-02 跨页重复标题行](https://quirekit.github.io/docx-bench/probes/C07-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md) | 常用 | 缺失 | 正确 | 不可用 | 部分 | 丢失 | 保留 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 部分 | 保留 |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 部分 | 保留 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md) | 常用 | 正确 | 偏差 | 部分 | 仅保留 | 同 |  |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md) | 一般 | 错误 | 正确 | 同 |  | 部分 | 保留 |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) | 常用 | 偏差 | 正确 | 可编辑 | 部分 | 部分 | 保留 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md) | 常用 | 偏差 | 错误 | 可编辑 | 部分 | 丢失 | 保留 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) | 冷门 | 正确 | 缺失 | 同 |  | 同 |  |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 偏差 | 错误 | 可编辑 | 仅保留 | 部分 | 保留 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md) | 常用 | 错误 | 正确 | 部分 | 仅保留 | 丢失 | 保留 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md) | 常用 | 错误 | 正确 | 可编辑 | 仅保留 | 丢失 | 保留 |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 部分 | 保留 |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C10-06 计算域与 IF 域](https://quirekit.github.io/docx-bench/probes/C10-06/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) | 一般 | 正确 | 错误 | 同 |  | 同 |  |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md) | 常用 | 错误 | 正确 | 部分 | 可编辑 | 部分 | 保留 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) | 常用 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) | 一般 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md) | 常用 | 偏差 | 错误 | 可编辑 | 仅保留 | 部分 | 保留 |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md) | 常用 | 偏差 | 正确 | 可编辑 | 部分 | 同 |  |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 部分 | 保留 |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) | 常用 | 同 |  | 可编辑 | 仅保留 | 部分 | 保留 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md) | 常用 | 偏差 | 错误 | 可编辑 | 仅保留 | 部分 | 保留 |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md) | 常用 | 同 |  | 部分 | 仅保留 | 同 |  |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md) | 常用 | 同 |  | 部分 | 不可用 | 丢失 | 保留 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) | 一般 | 正确 | 缺失 | 同 |  | 同 |  |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md) | 一般 | 正确 | 缺失 | 同 |  | 部分 | 保留 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) | 一般 | 正确 | 错误 | 同 |  | 部分 | 保留 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md) | 常用 | 偏差 | 正确 | 可编辑 | 部分 | 同 |  |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) | 冷门 | 偏差 | 错误 | 同 |  | 部分 | 保留 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md) | 一般 | 偏差 | 错误 | 同 |  | 部分 | 保留 |
| [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C17-03 文档属性与自定义属性](https://quirekit.github.io/docx-bench/probes/C17-03/index.md) | 一般 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |

## 逐项截图

*C01-02 字号与中文字号名：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p02.webp)

*C01-02 字号与中文字号名：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-02-after.webp)

*C01-03 下划线类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p03.webp)

*C01-03 下划线类型：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-03-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-03-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C01/reopen/export/p03.webp)

*C01-05 上标与下标、位置提升降低：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p05.webp)

*C01-05 上标与下标、位置提升降低：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-05-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-05-after.webp)

*C01-06 字符间距与缩放：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p06.webp)

*C01-06 字符间距与缩放：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-06-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-06-after.webp)

*C01-07 突出显示与字符底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p07.webp)

*C01-07 突出显示与字符底纹：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-07-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-07-after.webp)

*C01-09 着重号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p09.webp)

*C01-09 着重号：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C01/edit/C01-09-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C01/edit/C01-09-after.webp)

*C01-12 文字效果：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p12.webp)

*C02-01 对齐方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p01.webp)

*C02-01 对齐方式：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-01-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-01-after.webp)

*C02-03 行距：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p03.webp)

*C02-03 行距：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-03-after.webp)

*C02-06 段落边框与底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p06.webp)

*C02-06 段落边框与底纹：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-06-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-06-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p06.webp)

*C02-07 分页控制：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p07.webp)

*C02-07 分页控制：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-07-after.webp)

*C02-08 首字下沉与悬挂：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p12.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p12.webp)

*C02-09 中文版式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p13.webp)

*C02-09 中文版式：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-09-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p13.webp)

*C02-10 大纲级别：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p14.webp)

*C02-10 大纲级别：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-10-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-10-after.webp)

*C03-01 样式继承链：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p01.webp)

*C03-01 样式继承链：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-01-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-01-after.webp)

*C03-02 文档默认格式与正文样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p02.webp)

*C03-02 文档默认格式与正文样式：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-02-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C03/reopen/export/p02.webp)

*C03-03 字符样式与链接样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p03.webp)

*C03-05 直接格式覆盖样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p05.webp)

*C03-05 直接格式覆盖样式：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C03/edit/C03-05-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-05-after.webp)

*C04-02 中文编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p02.webp)

*C04-02 中文编号：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-02-after.webp)

*C04-03 标题编号与标题样式关联：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p03.webp)

*C04-03 标题编号与标题样式关联：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-03-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-03-after.webp)

*C04-04 继续编号与重新开始：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p04.webp)

*C04-04 继续编号与重新开始：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-04-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-04-after.webp)

*C04-05 正规形式编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p05.webp)

*C04-05 正规形式编号：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-05-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-05-after.webp)

*C04-06 项目符号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p06.webp)

*C04-06 项目符号：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-06-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C04/edit/C04-06-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C04/reopen/export/p06.webp)

*C05-02 页边距与装订线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p04.webp)

*C05-02 页边距与装订线：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-02-after.webp)

*C05-03 分节符类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p05.webp)

*C05-03 分节符类型：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-03-after.webp)

*C05-04 分栏：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p08.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p09.webp)

*C05-04 分栏：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-after.webp)

*C05-05 文档网格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p09.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p10.webp)

*C05-05 文档网格：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-05-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-05-after.webp)

*C05-07 行号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p11.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p12.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C05/reopen/export/p12.webp)

*C05-08 页面垂直对齐：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p12.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p13.webp)

*C05-09 文字水印与图片水印：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p14.webp)
- ![docx-editor p15](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p15.webp)

*C05-09 文字水印与图片水印：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-09-after.webp)

*C05-10 页面背景色：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![LibreOffice p16](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p16.webp)
- ![docx-editor p17](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p17.webp)

*C06-01 首页不同：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p01.webp)

*C06-01 首页不同：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-01-after.webp)

*C06-03 链接到前一节与断开：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p05.webp)

*C06-03 链接到前一节与断开：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-03-after.webp)

*C06-04 页码格式与重新起始：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p07.webp)

*C06-04 页码格式与重新起始：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-04-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-04-after.webp)

*C06-07 页眉边框线与距边界距离：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C06/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p14.webp)

*C06-07 页眉边框线与距边界距离：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-07-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C06/edit/C06-07-after.webp)

*C07-02 跨页重复标题行：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p02.webp)

*C07-02 跨页重复标题行：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-after.webp)

*C07-05 斜线表头：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p08.webp)

*C07-05 斜线表头：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-05-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p08.webp)

*C07-06 单元格边距、垂直对齐与文字方向：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p09.webp)

*C07-06 单元格边距、垂直对齐与文字方向：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-06-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p09.webp)

*C07-08 浮动表格与文字环绕：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p11.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p11.webp)

*C07-10 表格对齐与缩进：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p13.webp)

*C07-10 表格对齐与缩进：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-10-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p13.webp)

*C07-11 不规则表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p14.webp)

*C07-11 不规则表格：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-after.webp)

*C08-03 定位基准：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p03.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p03.webp)

*C08-04 裁剪、旋转与翻转：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p04.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

*C08-05 预设形状与填充线条：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p05.webp)

*C08-05 预设形状与填充线条：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-05-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-05-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

*C08-06 自由曲线与箭头：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p06.webp)

*C08-08 文本框与链接文本框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p08.webp)

*C08-08 文本框与链接文本框：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-08-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-08-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p07.webp)

*C08-10 艺术字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p10.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p09.webp)

*C08-11 绘图画布：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p11.webp)

*C08-12 VML 旧式形状：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p12.webp)

*C08-12 VML 旧式形状：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-12-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C08/edit/C08-12-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p11.webp)

*C09-01 柱形图与条形图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p01.webp)

*C09-02 折线图与组合图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p02.webp)

*C09-02 折线图与组合图：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p03.webp)

*C09-03 饼图与圆环图：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C09/edit/C09-03-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C09/edit/C09-03-after.webp)

*C10-01 目录：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p01.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*C10-02 题注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p02.webp)

*C10-02 题注：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-02-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p02.webp)

*C10-03 交叉引用：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p03.webp)

*C10-03 交叉引用：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-03-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-03-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*C10-04 超链接与书签：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p04.webp)

*C10-04 超链接与书签：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-04-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C10/edit/C10-04-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p04.webp)

*C10-05 日期与文档属性域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p05.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p05.webp)

*C10-06 计算域与 IF 域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p06.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p06.webp)

*C10-07 邮件合并域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p07.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p07.webp)

*C10-08 索引：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p08.webp)

*C11-01 脚注编号格式与每页重新编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p01.webp)

*C11-01 脚注编号格式与每页重新编号：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C11/edit/C11-01-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p01.webp)

*C11-02 跨页续排的长脚注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p03.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p03.webp)

*C11-03 尾注位置：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p06.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p06.webp)

*C11-04 脚注分隔线与续接分隔线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p07.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p07.webp)

*C12-01 插入与删除修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p01.webp)

*C12-01 插入与删除修订：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-01-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-01-after.webp)

*C12-02 格式修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p02.webp)

*C12-02 格式修订：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-02-after.webp)

*C12-05 批注、回复与已解决：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p05.webp)

*C12-05 批注、回复与已解决：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C12/edit/C12-05-after.webp)

*C13-01 行内公式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p01.webp)

*C13-01 行内公式：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-01-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-01-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p01.webp)

*C13-02 显示公式与公式编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p02.webp)

*C13-02 显示公式与公式编号：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-02-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-02-after.webp)

*C13-03 分式、根式、上下标：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p03.webp)

*C13-03 分式、根式、上下标：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-03-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-03-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p03.webp)

*C13-04 矩阵与分段函数：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p04.webp)

*C13-04 矩阵与分段函数：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-04-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p04.webp)

*C13-05 积分、求和与极限：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p05.webp)

*C13-05 积分、求和与极限：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-05-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-05-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p05.webp)

*C13-06 旧式公式对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p06.webp)

*C13-06 旧式公式对象：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-06-after.webp)

*C14-01 拼音指南：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p01.webp)

*C14-01 拼音指南：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C14/edit/C14-01-after.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p01.webp)

*C14-02 带圈字符：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p02.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p02.webp)

*C14-03 纵横混排：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p03.webp)

*C14-04 双行合一：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p04.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p04.webp)

*C14-05 合并字符：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p05.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p05.webp)

*C14-06 竖排文字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p06.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p03.webp)

*C15-01 内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p01.webp)

*C15-01 内容控件：编辑后*

- ![LibreOffice 编辑后](https://quirekit.github.io/docx-bench/img/libreoffice/C15/edit/C15-01-after.webp)
- ![docx-editor 编辑后](https://quirekit.github.io/docx-bench/img/docx-editor/C15/edit/C15-01-after.webp)

*C15-02 重复节内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p02.webp)

*C16-01 从右到左段落与表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p01.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p01.webp)

*C16-02 中日韩与拉丁、阿拉伯混排：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p02.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p02.webp)

*C17-01 限制编辑与只读推荐：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p01.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p01.webp)

*C17-02 兼容模式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p02.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p02.webp)

*C17-03 文档属性与自定义属性：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p03.webp)

*往返：LibreOffice 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word 打开LibreOffice原样导出](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p03.webp)

*C17-04 主题：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p04.webp)

[LibreOffice 全部扣分项](https://quirekit.github.io/docx-bench/products/libreoffice/index.md)[docx-editor 全部扣分项](https://quirekit.github.io/docx-bench/products/docx-editor/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
