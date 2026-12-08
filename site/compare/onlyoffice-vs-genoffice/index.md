# ONLYOFFICE 与 GenOffice 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-genoffice/ · zh-CN: https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-genoffice/index.md · en: https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-genoffice/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) | **74.7** | 68.0 | 80.1 | 83.1 | 69.4 | 65.1 | 50.0 | Docs 社区版 / Desktop 10.0.0 |
| 2 | [GenOffice](https://quirekit.github.io/docx-bench/products/genoffice/index.md) | **76.9** | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 | 0.14.96 |

下表只列两者判定不同的探针（80 个），按维度标出各自的等级；相同的维度标“同”。加权计，ONLYOFFICE 领先 142 分权重，GenOffice 领先 179 分权重。表格下方是两者的逐项截图，点探针名看原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | ONLYOFFICE | GenOffice | ONLYOFFICE | GenOffice | ONLYOFFICE | GenOffice |
| [C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md) | 常用 | 错误 | 正确 | 不可用 | 可编辑 | 丢失 | 保留 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 部分 | 保留 |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md) | 一般 | 缺失 | 偏差 | 同 |  | 丢失 | 保留 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md) | 常用 | 缺失 | 正确 | 不可用 | 可编辑 | 丢失 | 保留 |
| [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md) | 一般 | 错误 | 正确 | 同 |  | 同 |  |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md) | 一般 | 缺失 | 偏差 | 同 |  | 丢失 | 保留 |
| [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md) | 常用 | 错误 | 偏差 | 不可用 | 可编辑 | 部分 | 保留 |
| [C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md) | 常用 | 偏差 | 正确 | 同 |  | 同 |  |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) | 常用 | 正确 | 错误 | 部分 | 可编辑 | 同 |  |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md) | 常用 | 错误 | 偏差 | 不可用 | 可编辑 | 部分 | 保留 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md) | 一般 | 正确 | 错误 | 同 |  | 同 |  |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md) | 常用 | 同 |  | 仅保留 | 部分 | 同 |  |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md) | 常用 | 错误 | 偏差 | 可编辑 | 部分 | 部分 | 保留 |
| [C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) | 常用 | 缺失 | 正确 | 不可用 | 可编辑 | 丢失 | 保留 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md) | 一般 | 偏差 | 缺失 | 同 |  | 部分 | 保留 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md) | 一般 | 正确 | 错误 | 同 |  | 部分 | 保留 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md) | 一般 | 缺失 | 正确 | 同 |  | 丢失 | 保留 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md) | 常用 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C06-02 奇偶页不同](https://quirekit.github.io/docx-bench/probes/C06-02/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 部分 | 同 |  |
| [C06-03 链接到前一节与断开](https://quirekit.github.io/docx-bench/probes/C06-03/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C07-01 横向与纵向合并](https://quirekit.github.io/docx-bench/probes/C07-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md) | 常用 | 缺失 | 正确 | 不可用 | 部分 | 丢失 | 保留 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md) | 常用 | 错误 | 正确 | 同 |  | 同 |  |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 部分 | 保留 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md) | 常用 | 同 |  | 部分 | 可编辑 | 同 |  |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md) | 常用 | 偏差 | 错误 | 可编辑 | 部分 | 同 |  |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 丢失 | 保留 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md) | 一般 | 正确 | 缺失 | 同 |  | 同 |  |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md) | 一般 | 偏差 | 错误 | 同 |  | 同 |  |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md) | 冷门 | 偏差 | 错误 | 同 |  | 部分 | 保留 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 偏差 | 错误 | 可编辑 | 部分 | 同 |  |
| [C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md) | 常用 | 正确 | 偏差 | 可编辑 | 仅保留 | 同 |  |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md) | 常用 | 正确 | 错误 | 部分 | 仅保留 | 同 |  |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md) | 常用 | 同 |  | 部分 | 仅保留 | 同 |  |
| [C09-04 散点图](https://quirekit.github.io/docx-bench/probes/C09-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 同 |  |
| [C10-01 目录](https://quirekit.github.io/docx-bench/probes/C10-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md) | 常用 | 偏差 | 错误 | 同 |  | 同 |  |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md) | 常用 | 偏差 | 正确 | 部分 | 可编辑 | 同 |  |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md) | 常用 | 正确 | 错误 | 同 |  | 同 |  |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md) | 常用 | 正确 | 错误 | 可编辑 | 受损 | 同 |  |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md) | 常用 | 缺失 | 正确 | 不可用 | 可编辑 | 丢失 | 保留 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md) | 一般 | 缺失 | 偏差 | 同 |  | 同 |  |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md) | 一般 | 缺失 | 偏差 | 同 |  | 丢失 | 保留 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md) | 一般 | 同 |  | 同 |  | 丢失 | 保留 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md) | 一般 | 错误 | 正确 | 同 |  | 部分 | 保留 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md) | 常用 | 同 |  | 可编辑 | 部分 | 同 |  |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) | 冷门 | 错误 | 正确 | 同 |  | 部分 | 保留 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md) | 一般 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md) | 一般 | 偏差 | 正确 | 同 |  | 部分 | 保留 |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md) | 一般 | 正确 | 偏差 | 同 |  | 部分 | 保留 |

## 逐项截图

*C01-01 中西文分设字体：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C01/p01.webp)

*C01-01 中西文分设字体：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

*C01-03 下划线类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C01/p03.webp)

*C01-03 下划线类型：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-03-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p03.webp)

*C01-06 字符间距与缩放：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*C01-06 字符间距与缩放：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-06-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p06.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p06.webp)

*C01-07 突出显示与字符底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C01/p07.webp)

*C01-07 突出显示与字符底纹：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-07-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-07-after.webp)

*C01-08 字符边框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C01/p08.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p08.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p08.webp)

*C01-09 着重号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C01/p09.webp)

*C01-09 着重号：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-09-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p09.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p09.webp)

*C01-10 隐藏文字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C01/p10.webp)

*C01-12 文字效果：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C01/p12.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p12.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p12.webp)

*C01-13 主题字体与主题颜色：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C01/p13.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p13.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p13.webp)

*C02-01 对齐方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)

*C02-01 对齐方式：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-01-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p01.webp)

*C02-02 缩进：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C02/p02.webp)

*C02-02 缩进：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)

*C02-03 行距：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C02/p03.webp)

*C02-05 制表位：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C02/p05.webp)

*C02-05 制表位：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-05-after.webp)

*C02-06 段落边框与底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*C02-06 段落边框与底纹：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-06-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-06-after.webp)

*C02-09 中文版式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)

*C02-09 中文版式：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-09-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p13.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p13.webp)

*C03-03 字符样式与链接样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C03/p03.webp)

*C03-04 表格样式与条件格式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

*C03-05 直接格式覆盖样式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C03/p05.webp)

*C04-02 中文编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C04/p02.webp)

*C04-02 中文编号：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

*C04-03 标题编号与标题样式关联：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*C04-03 标题编号与标题样式关联：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

*C04-05 正规形式编号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C04/p05.webp)

*C04-05 正规形式编号：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

*C04-06 项目符号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*C04-06 项目符号：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-06-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export/p06.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export-edited/p06.webp)

*C05-02 页边距与装订线：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C05/p04.webp)

*C05-02 页边距与装订线：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-after.webp)

*C05-03 分节符类型：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C05/p05.webp)

*C05-04 分栏：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*C05-05 文档网格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C05/p10.webp)

*C05-05 文档网格：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-05-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p10.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p10.webp)

*C05-06 页面边框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p10.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p11.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p11.webp)

*C05-07 行号：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p11.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C05/p12.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p12.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p12.webp)

*C05-08 页面垂直对齐：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p12.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C05/p13.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p13.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p13.webp)

*C05-09 文字水印与图片水印：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p14.webp)
- ![GenOffice p15](https://quirekit.github.io/docx-bench/img/genoffice/C05/p15.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p15.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p15.webp)

*C06-01 首页不同：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)

*C06-01 首页不同：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

*C06-02 奇偶页不同：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)

*C06-02 奇偶页不同：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

*C06-03 链接到前一节与断开：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C06/p05.webp)

*C06-03 链接到前一节与断开：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

*C06-04 页码格式与重新起始：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)

*C06-05 第 X 页共 Y 页：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)

*C06-06 页眉中的图片、表格与浮动对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C06/p13.webp)

*C06-06 页眉中的图片、表格与浮动对象：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-06-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-after.webp)

*C06-07 页眉边框线与距边界距离：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export/p14.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export-edited/p14.webp)

*C07-01 横向与纵向合并：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)

*C07-01 横向与纵向合并：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

*C07-03 行跨页断开与禁止断开：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)

*C07-05 斜线表头：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C07/p08.webp)

*C07-05 斜线表头：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p08.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p08.webp)

*C07-06 单元格边距、垂直对齐与文字方向：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C07/p09.webp)

*C07-09 边框冲突与单元格底纹：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*C07-09 边框冲突与单元格底纹：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-09-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p12.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p12.webp)

*C07-11 不规则表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)

*C07-11 不规则表格：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)

*C08-02 环绕方式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)

*C08-02 环绕方式：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-after.webp)

*C08-04 裁剪、旋转与翻转：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C08/p04.webp)

*C08-05 预设形状与填充线条：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*C08-05 预设形状与填充线条：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-05-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

*C08-06 自由曲线与箭头：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

*C08-07 组合对象：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)

*C08-08 文本框与链接文本框：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C08/p08.webp)

*C08-08 文本框与链接文本框：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-08-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p08.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p08.webp)

*C08-09 SmartArt：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C08/p09.webp)

*C08-10 艺术字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C08/p10.webp)

*C08-11 绘图画布：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p11.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p11.webp)

*C08-12 VML 旧式形状：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*C08-12 VML 旧式形状：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/edit/C08-12-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

*C09-01 柱形图与条形图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*C09-01 柱形图与条形图：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)

*C09-02 折线图与组合图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*C09-02 折线图与组合图：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)

*C09-03 饼图与圆环图：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)

*C09-04 散点图：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C09/p04.webp)

*C10-01 目录：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C10/p01.webp)

*C10-01 目录：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

*C10-02 题注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C10/p02.webp)

*C10-02 题注：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-after.webp)

*C10-03 交叉引用：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C10/p03.webp)

*C10-03 交叉引用：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/edit/C10-03-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-after.webp)

*C10-05 日期与文档属性域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C10/p05.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export/p05.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export-edited/p05.webp)

*C11-02 跨页续排的长脚注：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)

*C11-02 跨页续排的长脚注：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-02-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

*C11-03 尾注位置：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p07.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)

*C12-02 格式修订：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C12/p02.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export/p02.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export-edited/p02.webp)

*C12-06 多作者：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C12/p06.webp)

*C12-06 多作者：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C12/edit/C12-06-after.webp)

*C13-01 行内公式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*C13-04 矩阵与分段函数：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*C13-04 矩阵与分段函数：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-04-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

*C14-01 拼音指南：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C14/p01.webp)

*C14-01 拼音指南：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C14/edit/C14-01-after.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p01.webp)

*C14-02 带圈字符：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

*C14-03 纵横混排：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

*C14-04 双行合一：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C14/p04.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p04.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p04.webp)

*C14-06 竖排文字：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C14/p06.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

*C15-01 内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C15/p01.webp)

*C15-01 内容控件：编辑后*

- ![ONLYOFFICE 编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/edit/C15-01-after.webp)
- ![GenOffice 编辑后](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-after.webp)

*C15-02 重复节内容控件：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C15/p02.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p02.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p02.webp)

*C15-03 旧式窗体域：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C15/p03.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p03.webp)

*C16-01 从右到左段落与表格：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C16/p01.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p01.webp)

*C16-02 中日韩与拉丁、阿拉伯混排：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C16/p02.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p02.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p02.webp)

*C17-01 限制编辑与只读推荐：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C17/p01.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p01.webp)

*C17-02 兼容模式：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C17/p02.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p02.webp)

*C17-04 主题：显示*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C17/p04.webp)

*往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p04.webp)

[ONLYOFFICE 全部扣分项](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md)[GenOffice 全部扣分项](https://quirekit.github.io/docx-bench/products/genoffice/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
