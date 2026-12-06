# 为什么做这套测评

> HTML: https://quirekit.github.io/docx-bench/why/ · zh-CN: https://quirekit.github.io/docx-bench/why/index.md · en: https://quirekit.github.io/docx-bench/en/why/index.md

QuireKit 做文档编辑器，QuireKit Classic 是本次 13 款参评产品之一。这一页说明我们为什么把它放到公开的尺子下，和成熟办公软件、今年新出现的开源与 AI 编辑器一起衡量。

## 新编辑器难在让人放心

很多人不敢用新出现的编辑器，往往不是嫌功能少，而是没法预判它稳不稳：客户发来的 Word 打开会不会乱，改完存回去，对方还能不能正常打开。 与其由我们自己说“兼容性很好”，不如用一把公开的尺子量出来：Classic 现在做到哪一步、哪里还不行，和其他产品放在一起，逐项给出截图和原因。

## Classic 是怎么做出来的

- **不是套壳。**Classic 没有在现成的办公套件或文档转换服务外面包一层界面。2026 年 3 月写下 DOCX 转换的第一行代码，之后自研了文档语法树（LitAST）和编辑器与 DOCX 之间的双向转换。从读取、编辑到写回 DOCX，每一步都是我们自己的代码，出了问题能追到根上去修。
- **底层自研并开源。**分页与排版引擎、Canvas 渲染、输入法（IME）组合输入等底层能力都是自己写的，以 MIT 许可开源在 [github.com/quirekit/quirekit](https://github.com/quirekit/quirekit)。Classic 就构建在这套开源框架上，我们自己先用。
- **先按标准实现，再对照 Word 核对。**开发优先实现 OOXML 标准；标准留有余地的地方，以 Word 的实际表现为准。

## 我们的目标

- **AI 原生。**每个产品从设计起就让 AI 能读懂、能修改文档。
- **全部在浏览器里完成。**打开、编辑、显示、转换、下载都在浏览器端完成，文件不用离开浏览器。本次测评中，Classic 的打开、编辑和导出 DOCX 都在浏览器本地完成。
- **浏览器优先，服务端可选。**以后可能提供服务端解析，方便更快地接入，但第一目标是纯浏览器端的完整编辑器套件。

## 稳定性怎么保证

- **几千份真实文档回归。**内部回归语料有 3,923 份不同的真实 DOCX。2026-11-19 的基线中，其中 3,841 份完成了导入、导出与重新打开的全流程。
- **发现的问题近期补齐。**本次测评在 Classic 上发现的短板，我们正按常用、一般功能优先的顺序逐项补齐，进度公开在[短板补齐进度](https://quirekit.github.io/docx-bench/classic-progress/index.md)里，修好一项打一个钩，下一轮测评复测。

## 这一页和测评结果的关系

这一页讲的是我们的动机。测评本身对所有产品用同一套规则，Classic 不豁免：判定方法与盲评复核见[公正性说明](https://quirekit.github.io/docx-bench/fairness/index.md)，Classic 的每一项扣分见它的[产品页](https://quirekit.github.io/docx-bench/products/classic/index.md)。

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
