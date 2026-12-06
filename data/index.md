# 数据下载与复现

> HTML: https://quirekit.github.io/docx-bench/data/ · zh-CN: https://quirekit.github.io/docx-bench/data/index.md · en: https://quirekit.github.io/docx-bench/en/data/index.md

所有判定、分数与测试文件都公开，可以按自己的口径重算，或用同一批文件复测。

- [all.csv](https://quirekit.github.io/docx-bench/data/2026-12-05/all.csv) / [all.json](https://quirekit.github.io/docx-bench/data/2026-12-05/all.json)：每个探针 × 每个产品一行，含显示、编辑、往返、导出核对的等级与说明。
- [scores.json](https://quirekit.github.io/docx-bench/data/2026-12-05/scores.json)：总分与分维度、分层级得分。
- [catalog.yaml](https://quirekit.github.io/docx-bench/data/2026-12-05/catalog.yaml)：探针清单，含权重、显示要点与编辑操作。
- 原始判定表：`verdicts/`（显示与往返）、`edit/`（编辑）、`edit-check/`（导出核对）、`kernel-check/`（内核抽样），见[仓库](https://github.com/quirekit/docx-bench/tree/main/results/2026-12-05)。
- 测试文件：[documents/probes/docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)，17 份分类文档，每个探针独占一页，均由 Word 保存。
- 脚本：[tools/](https://github.com/quirekit/docx-bench/tree/main/tools)，包括出图、编辑操作、导出核对断言、计分与本站生成。

许可：文字与数据 CC BY 4.0，引用请注明“QuireKit DOCX 兼容性测评 2026-12”并附链接；代码 MIT。

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
