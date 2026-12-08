# 公正性说明

> HTML: https://quirekit.github.io/docx-bench/fairness/ · zh-CN: https://quirekit.github.io/docx-bench/fairness/index.md · en: https://quirekit.github.io/docx-bench/en/fairness/index.md

## 测试时间点

全部测试在 **2026 年 12 月 5 日至 6 日**完成，每个产品的版本写在[产品页](https://quirekit.github.io/docx-bench/products/index.md)和各探针页上。 各产品都在持续更新，本测评只说明这一时间点的表现，不代表它们之后的版本。我们会按轮次重测，每一轮单独发布，旧轮次保留可查。

## 为什么做这套测评

QuireKit 自己做文档编辑器（参评产品之一 QuireKit Classic 就是我们开发的），所以需要一把客观的尺子，衡量自己和同行离 Word 还有多远。 我们把这把尺子整套公开：测试文件、判定标准、每一格的截图和原因、全部脚本，任何人都可以复测，也可以用它衡量自己的产品。完整缘由见[为什么做这套测评](https://quirekit.github.io/docx-bench/why/index.md)。

测评方开发参评产品，判定难免受质疑，所以下面这些做法让结果经得起核对。

## 我们怎样保证客观

1. **参照是 Word，不是我们。**“正确”指与 Microsoft Word 打开后的样子一致。即便某个产品更贴合 OOXML 规范，只要与 Word 不同也记为差异，Classic 同样适用。
2. **同一批文件、同一套操作。**所有产品打开同样的 17 份探针文档，编辑按同一份[操作规程](https://github.com/quirekit/docx-bench/blob/main/tools/edit/PROTOCOL.zh-CN.md)执行，导出后都用同一版 Word 打开核对。
3. **每一格判定都有证据。**每个探针页都放了 Word 参考截图、各产品的截图、编辑前后截图和文字原因。逐项数据、测试文件和全部脚本都在 [GitHub](https://github.com/quirekit/docx-bench) 上，任何人都能复测。
4. **盲评复核。**显示判定做过一轮盲评：截图打乱、产品名换成字母，由两名独立判卷人重判，分歧再交第三方裁定。结果是没有发现偏袒 Classic，Classic 原判比盲评还低 0.3 分；原判对多数竞品偏严而不是偏宽，按盲评重算后排名不变。完整过程见[盲评试判记录](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/blind-pilot.zh-CN.md)。
5. **编辑导出由程序核对。**界面里改成了还不够，我们用 73 条 XML 断言检查导出的 DOCX 里改动是否真的存在。这一步对所有产品一视同仁，Classic 因此被扣的分（编辑 79.5 → 76.0）是各产品里最多的之一。
6. **Classic 不豁免。**Classic 的每个扣分项与其他产品一样公开在[产品页](https://quirekit.github.io/docx-bench/products/classic/index.md)，问题另记入[待改进清单](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/classic-backlog.zh-CN.md)。Classic 总分 84.6，排在 WPS 桌面版（96.8）之后，显示分低于 WPS 网页版。
7. **不因格式差异扣分。**页数不同、分页前后移动、字体缺失造成的字形替换只记录不扣分，避免因测试机字体环境吃亏。
8. **复用内核的产品单独处理。**Euro-Office、ElyDoc 这类复用成熟内核的产品，只抽样核对是否与原内核一致，结论写成“与某内核一致 / 不一致”，不重复计分。
9. **口径可替换。**权重和 5:3:2 是我们自定的口径，所以同时公开不加权的原始计数和逐项数据，读者可以用自己的口径重算。

## 探针范围与局限

探针范围有限：121 个探针由 AI 按我们给定的范围设计和执行，选的是市面上最常用的功能，以及多数人碰到过的冷门操作；无法还原 Word 的全部边缘情况，探针也可能不完整。得分只代表产品在这些探针上的表现，不等于完整的 DOCX 兼容性。

往返只在第一段末尾做一处小改，测的是“小改之后其余内容会不会丢”；保留原始文件包、只重写被改部分的产品在这一维容易拿满分。大范围编辑后改动是否写进文件，由编辑维度的 73 条 XML 断言核对。

## 判定是怎么做的

显示与往返的逐项判定由 AI 判卷人（Claude）对照 Word 参考截图完成；编辑操作在各产品界面里逐项执行并截图，往返用 Word 打开导出文件核对。 盲评就是为了检验这种方式会不会偏向测评方。判定标准见[方法与计分](https://quirekit.github.io/docx-bench/method/index.md)。

## 纠错

如果你是某个产品的开发者或用户，认为某项判定有误，请到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 提出，附上截图或版本信息。 核实后我们会更正数据并重新生成本站，修改记录保留在仓库历史里。产品更新后希望复测，也可以在 Issues 里告诉我们。

更正记录：

- 2026-12-07，MROffice：审阅类 6 个探针的显示原先缺截图未计分，补测后按新截图判定（2 正确、3 偏差、1 待复核）。中文特殊排版与文档级设置两份文件的编辑导出没有包含改动（前者页面视图下无法输入，后者文件本身为只读保护），往返的编辑一半由“保留”改为“待复核”。审阅类导出在已登录状态下仍跳转到登录页，无法判断原因，往返暂记待复核；若按无法导出计，MROffice 总分约 78.0，排名不变。更正后总分 79.1 → 79.0。
- 2026-12-09，WPS 桌面版：C13 公式 5 项探针（C13-01 至 C13-05）原因测试机缺数学字体回退被判“偏差”，且网站与总图误取了存在导出乱码的 PDF 渲染图而非编辑界面截图。按“字体缺失造成的字形替换只记录不扣分”规则并与 WPS 网页版保持一致，这 5 项改判为“正确”，网站与总图切换为对应的界面截图。更正后显示分 91.4 → 93.9，总分 95.4 → 96.7，排名不变。
- 2026-12-09，全部产品的显示：显示改为一律按编辑界面判定。Word 参考由导出 PDF 改为页面视图的界面截图；LibreOffice、Euro-Office 由各自导出 PDF 的渲染改为界面截图，WordCraft 改为编辑器画布的页面渲染；OfficeCLI 没有编辑界面，仍用 HTML 预览。PDF 只用于单列的“PDF 导出”核对，不计入总分。按新口径对全部产品逐项重判显示，55 项改判，主要原因是 LibreOffice 界面不显示中文加粗（其 PDF 中有）、原先 Word PDF 参考缺失的 SmartArt 与审阅类探针得以判定。显示分与总分变化：WPS 桌面版 93.9 → 94.1、96.7 → 96.8；QuireKit Classic 84.3 → 83.8、84.9 → 84.6；WPS 网页版 85.0 → 85.6、82.2 → 82.5；MROffice 70.8 → 70.4、79.0 → 78.8；LibreOffice 76.9 → 73.9、80.1 → 78.6；WordCraft 72.9 → 71.3、78.4 → 77.6；GenOffice 69.1 → 68.7、77.2 → 76.9；Euro-Office 66.7 → 66.4、75.1 → 75.0；ONLYOFFICE 67.8 → 68.0、74.6 → 74.7；docx-editor 77.2 → 76.9、72.8 → 72.6；OfficeCLI 47.3 → 47.0、68.7 → 68.6；Univer 55.7 → 53.7、54.0 → 53.0；JitWord 36.3 → 37.1、38.5 → 38.9。MROffice 升至第四，LibreOffice 降至第五，其余排名不变。逐项改动见 [rejudge/diff.csv](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/rejudge/diff.csv)。

## 未覆盖的产品

永中 Office 没有 macOS 桌面版，本轮未测。有的产品许可禁止用于基准测试，本测评不包含这类产品。

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
