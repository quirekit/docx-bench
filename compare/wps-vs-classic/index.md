# WPS 桌面版 与 QuireKit Classic 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/wps-vs-classic/ · zh-CN: https://quirekit.github.io/docx-bench/compare/wps-vs-classic/index.md · en: https://quirekit.github.io/docx-bench/en/compare/wps-vs-classic/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) | **95.4** | 91.4 | 100.0 | 98.5 | 91.0 | 92.9 | 83.3 | 12.1.29182 |
| 2 | [QuireKit Classic](https://quirekit.github.io/docx-bench/products/classic/index.md) | **84.9** | 84.3 | 76.0 | 99.7 | 88.7 | 73.8 | 66.7 | main 0402ffd43f |

下表只列两者判定不同的探针（74 个），按维度标出各自的等级；相同的维度标“同”。加权计，WPS 桌面版 领先 194 分权重，QuireKit Classic 领先 43 分权重。点探针名看两者的截图与原因。测试时间 2026-12-05 至 2026-12-06。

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

[WPS 桌面版 全部扣分项](https://quirekit.github.io/docx-bench/products/wps/index.md)[QuireKit Classic 全部扣分项](https://quirekit.github.io/docx-bench/products/classic/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
