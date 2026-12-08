# Euro-Office 与 docx-editor 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/euro-office-vs-docx-editor/ · zh-CN: https://quirekit.github.io/docx-bench/compare/euro-office-vs-docx-editor/index.md · en: https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-docx-editor/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) | **75.0*** | 66.4 | 80.1* | 88.6 | 68.1 | 62.8 | 50.0 | 9.3.8 |
| 2 | [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) | **72.6** | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 | 2.43.0 |

下表只列两者判定不同的探针（56 个），按维度标出各自的等级；相同的维度标“同”。加权计，Euro-Office 领先 41 分权重，docx-editor 领先 130 分权重。表格下方是两者的逐项截图，点探针名看原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | Euro-Office | docx-editor | Euro-Office | docx-editor | Euro-Office | docx-editor |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md) | 常用 | 错误 | 偏差 | 同 |  | 部分 | 保留 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md) | 一般 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) | 常用 | 同 |  | 同 |  | 丢失 | 保留 |
| [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md) | 一般 | 错误 | 正确 | 同 |  | 同 |  |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md) | 常用 | 错误 | 正确 | 同 |  | 部分 | 保留 |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) | 常用 | 错误 | 正确 | 同 |  | 部分 | 保留 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) | 常用 | 错误 | 偏差 | 同 |  | 部分 | 保留 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) | 常用 | 缺失 | 偏差 | 同 |  | 同 |  |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md) | 一般 | 正确 | 缺失 | 同 |  | 同 |  |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md) | 一般 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) | 常用 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md) | 一般 | 正确 | 缺失 | 同 |  | 同 |  |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md) | 一般 | 错误 | 正确 | 同 |  | 同 |  |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md) | 常用 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) | 常用 | 错误 | 偏差 | 同 |  | 同 |  |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md) | 一般 | 错误 | 正确 | 同 |  | 同 |  |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md) | 一般 | 正确 | 缺失 | 同 |  | 同 |  |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) | 冷门 | 偏差 | 缺失 | 同 |  | 部分 | 保留 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 偏差 | 错误 | 同 |  | 部分 | 保留 |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) | 一般 | 正确 | 错误 | 同 |  | 同 |  |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md) | 常用 | 偏差 | 错误 | 同 |  | 同 |  |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md) | 常用 | 同 |  | 同 |  | 丢失 | 保留 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) | 一般 | 缺失 | 正确 | 同 |  | 同 |  |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md) | 一般 | 偏差 | 错误 | 同 |  | 部分 | 保留 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |

## 逐项截图

*C01-03 下划线类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C01/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p03.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p03.webp)

*C01-06 字符间距与缩放：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C01/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p06.webp)

*C01-08 字符边框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C01/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p08.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p08.webp)

*C01-09 着重号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C01/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p09.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p09.webp)

*C01-10 隐藏文字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C01/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p10.webp)

*C01-12 文字效果：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C01/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C01/p12.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p12.webp)

*C02-01 对齐方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C02/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p01.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p01.webp)

*C02-03 行距：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C02/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p03.webp)

*C02-05 制表位：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C02/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p05.webp)

*C02-06 段落边框与底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C02/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p06.webp)

*C02-09 中文版式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C02/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p13.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p13.webp)

*C03-04 表格样式与条件格式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C03/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p04.webp)

*C03-05 直接格式覆盖样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C03/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p05.webp)

*C04-06 项目符号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C04/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C04/p06.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C04/reopen/export/p06.webp)

*C05-03 分节符类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C05/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p05.webp)

*C05-05 文档网格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C05/p09.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p10.webp)

*C05-06 页面边框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C05/p10.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p11.webp)

*C05-07 行号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C05/p11.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p12.webp)

*C05-08 页面垂直对齐：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C05/p12.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p13.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p13.webp)

*C05-09 文字水印与图片水印：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C05/p14.webp)
- ![docx-editor p15](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p15.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p15.webp)

*C05-10 页面背景色：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![Euro-Office p16](https://quirekit.github.io/docx-bench/img/euro-office/C05/p16.webp)
- ![docx-editor p17](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p17.webp)

*C06-07 页眉边框线与距边界距离：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C06/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C06/p14.webp)

*C07-03 行跨页断开与禁止断开：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C07/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p04.webp)

*C07-05 斜线表头：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C07/p07.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p08.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C07/reopen/export/p08.webp)

*C07-06 单元格边距、垂直对齐与文字方向：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C07/p08.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p09.webp)

*C07-11 不规则表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C07/p13.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p14.webp)

*C08-02 环绕方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C08/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p02.webp)

*C08-03 定位基准：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C08/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p03.webp)

*C08-04 裁剪、旋转与翻转：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C08/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p04.webp)

*C08-05 预设形状与填充线条：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C08/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p05.webp)

*C08-07 组合对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C08/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p07.webp)

*C08-09 SmartArt：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C08/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p09.webp)

*C08-10 艺术字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C08/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p10.webp)

*C08-11 绘图画布：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C08/p11.webp)
- ![docx-editor p11](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p11.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p11.webp)

*C08-12 VML 旧式形状：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C08/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C08/p12.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p12.webp)

*C09-01 柱形图与条形图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C09/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p01.webp)

*C09-02 折线图与组合图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C09/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C09/p02.webp)

*C10-05 日期与文档属性域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C10/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p05.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C10/reopen/export/p05.webp)

*C10-08 索引：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C10/p08.webp)
- ![docx-editor p08](https://quirekit.github.io/docx-bench/img/docx-editor/C10/p08.webp)

*C11-01 脚注编号格式与每页重新编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C11/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p01.webp)

*C11-02 跨页续排的长脚注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C11/p04.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p03.webp)

*C11-03 尾注位置：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C11/p08.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p06.webp)

*C11-04 脚注分隔线与续接分隔线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C11/p09.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C11/p07.webp)

*C12-02 格式修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C12/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p02.webp)

*C12-05 批注、回复与已解决：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C12/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p05.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p05.webp)

*C12-06 多作者：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C12/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C12/p06.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p06.webp)

*C13-01 行内公式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C13/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p01.webp)

*C13-04 矩阵与分段函数：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C13/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p04.webp)

*C13-05 积分、求和与极限：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C13/p05.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p05.webp)

*C14-01 拼音指南：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C14/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p01.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p01.webp)

*C14-03 纵横混排：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C14/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p03.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p03.webp)

*C14-04 双行合一：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C14/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p04.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p04.webp)

*C14-06 竖排文字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C14/p06.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C14/p06.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p03.webp)

*C15-03 旧式窗体域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C15/p03.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C15/p03.webp)

*C16-02 中日韩与拉丁、阿拉伯混排：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C16/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C16/p02.webp)

*往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C16/reopen/export/p02.webp)

*C17-02 兼容模式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C17/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C17/p02.webp)

[Euro-Office 全部扣分项](https://quirekit.github.io/docx-bench/products/euro-office/index.md)[docx-editor 全部扣分项](https://quirekit.github.io/docx-bench/products/docx-editor/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
