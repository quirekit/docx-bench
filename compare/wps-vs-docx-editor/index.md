# WPS 桌面版 与 docx-editor 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/wps-vs-docx-editor/ · zh-CN: https://quirekit.github.io/docx-bench/compare/wps-vs-docx-editor/index.md · en: https://quirekit.github.io/docx-bench/en/compare/wps-vs-docx-editor/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS 桌面版](https://quirekit.github.io/docx-bench/products/wps/index.md) | **95.4** | 91.4 | 100.0 | 98.5 | 91.0 | 92.9 | 83.3 | 12.1.29182 |
| 2 | [docx-editor](https://quirekit.github.io/docx-bench/products/docx-editor/index.md) | **72.8** | 77.2 | 47.3 | 100.0 | 81.6 | 67.5 | 33.3 | 2.43.0 |

下表只列两者判定不同的探针（95 个），按维度标出各自的等级；相同的维度标“同”。加权计，WPS 桌面版 领先 295 分权重，docx-editor 领先 29 分权重。点探针名看两者的截图与原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | WPS 桌面版 | docx-editor | WPS 桌面版 | docx-editor | WPS 桌面版 | docx-editor |
| [C01-02 字号与中文字号名](https://quirekit.github.io/docx-bench/probes/C01-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 仅保留 | 同 |  |
| [C01-04 删除线与双删除线](https://quirekit.github.io/docx-bench/probes/C01-04/index.md) | 一般 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md) | 常用 | 偏差 | 正确 | 可编辑（约定） | 部分 | 同 |  |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) | 常用 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C01-11 全部大写与小型大写字母](https://quirekit.github.io/docx-bench/probes/C01-11/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md) | 一般 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md) | 常用 | 偏差 | 正确 | 可编辑（约定） | 部分 | 同 |  |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md) | 一般 | 正确 | 偏差 | 可编辑（约定） | 仅保留 | 同 |  |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md) | 一般 | 正确 | 偏差 | 可编辑（约定） | 仅保留 | 同 |  |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C04-04 继续编号与重新开始](https://quirekit.github.io/docx-bench/probes/C04-04/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 仅保留 | 部分 | 保留 |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 仅保留 | 同 |  |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) | 常用 | 同 |  | 可编辑（约定） | 受损 | 同 |  |
| [C05-10 页面背景色](https://quirekit.github.io/docx-bench/probes/C05-10/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C07-02 跨页重复标题行](https://quirekit.github.io/docx-bench/probes/C07-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 部分 | 同 |  |
| [C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 仅保留 | 同 |  |
| [C08-01 嵌入型图片](https://quirekit.github.io/docx-bench/probes/C08-01/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) | 一般 | 正确 | 偏差 | 可编辑（约定） | 仅保留 | 同 |  |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md) | 一般 | 正确 | 偏差 | 可编辑（约定） | 仅保留 | 同 |  |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md) | 常用 | 正确 | 错误 | 可编辑（约定） | 部分 | 同 |  |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md) | 一般 | 同 |  | 可编辑（约定） | 不可用 | 同 |  |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md) | 一般 | 偏差 | 错误 | 可编辑（约定） | 部分 | 同 |  |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) | 冷门 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 正确 | 错误 | 可编辑（约定） | 仅保留 | 同 |  |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) | 常用 | 正确 | 偏差 | 可编辑（约定） | 部分 | 同 |  |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md) | 一般 | 偏差 | 正确 | 可编辑（约定） | 仅保留 | 同 |  |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C10-04 超链接与书签](https://quirekit.github.io/docx-bench/probes/C10-04/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C10-06 计算域与 IF 域](https://quirekit.github.io/docx-bench/probes/C10-06/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C10-07 邮件合并域](https://quirekit.github.io/docx-bench/probes/C10-07/index.md) | 一般 | 同 |  | 可编辑（约定） | 受损 | 同 |  |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md) | 一般 | 正确 | 错误 | 可编辑（约定） | 仅保留 | 同 |  |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md) | 一般 | 偏差 | 正确 | 可编辑（约定） | 部分 | 同 |  |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md) | 常用 | 偏差 | 错误 | 可编辑（约定） | 仅保留 | 同 |  |
| [C13-02 显示公式与公式编号](https://quirekit.github.io/docx-bench/probes/C13-02/index.md) | 常用 | 偏差 | 正确 | 可编辑（约定） | 部分 | 同 |  |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) | 常用 | 偏差 | 错误 | 可编辑（约定） | 仅保留 | 同 |  |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md) | 常用 | 偏差 | 错误 | 可编辑（约定） | 仅保留 | 同 |  |
| [C13-06 旧式公式对象](https://quirekit.github.io/docx-bench/probes/C13-06/index.md) | 常用 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md) | 常用 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md) | 一般 | 正确 | 缺失 | 可编辑（约定） | 不可用 | 同 |  |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) | 一般 | 偏差 | 错误 | 可编辑（约定） | 仅保留 | 同 |  |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md) | 常用 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) | 一般 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C15-04 嵌入 Excel 对象](https://quirekit.github.io/docx-bench/probes/C15-04/index.md) | 一般 | 同 |  | 可编辑（约定） | 仅保留 | 同 |  |
| [C15-05 嵌入字体](https://quirekit.github.io/docx-bench/probes/C15-05/index.md) | 冷门 | 同 |  | 可编辑（约定） | 部分 | 同 |  |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) | 冷门 | 正确 | 错误 | 同 |  | 同 |  |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md) | 一般 | 正确 | 错误 | 同 |  | 同 |  |
| [C16-03 复杂文字](https://quirekit.github.io/docx-bench/probes/C16-03/index.md) | 冷门 | 偏差 | 正确 | 同 |  | 同 |  |

[WPS 桌面版 全部扣分项](https://quirekit.github.io/docx-bench/products/wps/index.md)[docx-editor 全部扣分项](https://quirekit.github.io/docx-bench/products/docx-editor/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
