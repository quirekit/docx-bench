# ONLYOFFICE 与 Euro-Office 的 DOCX 兼容性对比

> HTML: https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-euro-office/ · zh-CN: https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-euro-office/index.md · en: https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-euro-office/index.md

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) | **74.6** | 67.8 | 80.1 | 83.1 | 69.4 | 64.3 | 50.0 | Docs 社区版 / Desktop 10.0.0 |
| 2 | [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) | **75.1*** | 66.7 | 80.1* | 88.6 | 68.8 | 61.9 | 50.0 | 9.3.8 |

下表只列两者判定不同的探针（21 个），按维度标出各自的等级；相同的维度标“同”。加权计，ONLYOFFICE 领先 14 分权重，Euro-Office 领先 38 分权重。点探针名看两者的截图与原因。测试时间 2026-12-05 至 2026-12-06。

| 探针 | 层级 | 显示 | 显示 | 编辑 | 编辑 | 往返 | 往返 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 探针 | 层级 | ONLYOFFICE | Euro-Office | ONLYOFFICE | Euro-Office | ONLYOFFICE | Euro-Office |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md) | 常用 | 同 |  | 同 |  | 丢失 | 部分 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md) | 常用 | 正确 | 偏差 | 同 |  | 同 |  |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md) | 常用 | 同 |  | 同 |  | 丢失 | 保留 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md) | 一般 | 正确 | 错误 | 同 |  | 同 |  |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md) | 常用 | 同 |  | 同 |  | 丢失 | 保留 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md) | 常用 | 同 |  | 同 |  | 保留 | 部分 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md) | 常用 | 同 |  | 同 |  | 部分 | 保留 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md) | 常用 | 同 |  | 同 |  | 保留 | 部分 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md) | 常用 | 同 |  | 同 |  | 保留 | 部分 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md) | 冷门 | 同 |  | 同 |  | 部分 | 保留 |
| [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md) | 一般 | 同 |  | 同 |  | 部分 | 保留 |

[ONLYOFFICE 全部扣分项](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md)[Euro-Office 全部扣分项](https://quirekit.github.io/docx-bench/products/euro-office/index.md)[换一组对比](https://quirekit.github.io/docx-bench/compare/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
