# Euro-Office 与 MROffice 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/euro-office-vs-mroffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/euro-office-vs-mroffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-mroffice/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) | **75.1*** | 66.7 | 80.1* | 88.6 | 68.8 | 61.9 | 50.0 | 9.3.8 |
| 2 | [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) | **79.1** | 70.9 | 78.8 | 100.0 | 75.0 | 60.0 | 83.3 | 0.1.10 |

下表只列两者判定不同的探针（53 个），按维度标出各自的等级；相同的维度标“同”。加权计，Euro-Office 领先 55 分权重，MROffice 领先 109 分权重。点探针名看两者的截图与原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | Euro-Office | MROffice | Euro-Office | MROffice | Euro-Office | MROffice |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md) | 常用 | 错误 | 正确 | 同 |  | 部分 | 保留 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md) | 一般 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) | 常用 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md) | 一般 | 错误 | 正确 | 同 |  | 同 |  |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md) | 一般 | 缺失 | 偏差 | 同 |  | 丢失 | 保留 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md) | 常用 | 错误 | 正确 | 同 |  | 部分 | 保留 |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) | 常用 | 错误 | 偏差 | 同 |  | 部分 | 保留 |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) | 常用 | 错误 | 偏差 | 同 |  | 同 |  |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) | 常用 | 缺失 | 偏差 | 同 |  | 同 |  |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md) | 一般 | 正确 | 缺失 | 同 |  | 同 |  |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md) | 一般 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) | 常用 | 偏差 | 错误 | 同 |  | 部分 | 保留 |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md) | 一般 | 错误 | 正确 | 同 |  | 同 |  |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md) | 常用 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) | 常用 | 错误 | 偏差 | 同 |  | 同 |  |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) | 一般 | 正确 | 错误 | 同 |  | 同 |  |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) | 冷门 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) | 一般 | 正确 | 偏差 | 同 |  | 部分 | 保留 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) | 常用 | 偏差 | 错误 | 同 |  | 同 |  |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md) | 常用 | 偏差 | 错误 | 同 |  | 同 |  |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md) | 常用 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) | 一般 | 缺失 | 偏差 | 同 |  | 同 |  |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) | 冷门 | 错误 | 偏差 | 同 |  | 同 |  |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md) | 一般 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md) | 一般 | 偏差 | 正确 | 同 |  | 同 |  |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |

[Euro-Office 全部扣分项](https://quirekit.github.io/docx-bench/products/euro-office/index.md)[MROffice 全部扣分项](https://quirekit.github.io/docx-bench/products/mroffice/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
