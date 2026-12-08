# DOCX 兼容性测评报告（2026-12-05 第一轮）

> HTML: https://quirekit.github.io/docx-bench/report/ · zh-CN: https://quirekit.github.io/docx-bench/report/index.md · en: https://quirekit.github.io/docx-bench/en/report/index.md

同一批 Word 文档交给 13 个编辑器，看三件事：打开后样子对不对（显示）、能不能在界面里改（编辑）、保存后用 Word 打开是否完好（往返）。 方法、计分口径和公平性约定见 [METHODOLOGY.zh-CN.md](https://github.com/quirekit/docx-bench/blob/main/METHODOLOGY.zh-CN.md)，编辑操作规程见 [tools/edit/PROTOCOL.zh-CN.md](https://github.com/quirekit/docx-bench/blob/main/tools/edit/PROTOCOL.zh-CN.md)。 所有截图、导出文件和逐项判定都在本目录下，可按同一流程复测。

## 一、结论

- **WPS 桌面版是唯一接近 Word 的产品**：显示 94.1 分，局部编辑后在 Word 中逐页一致。WPS 网页版显示 85.6，排第二，但编辑入口比桌面版少一截（67.1）。
- **成熟内核里，LibreOffice 编辑最强、ONLYOFFICE 往返偏弱**：LibreOffice 编辑 86.3，常用探针几乎都有入口；ONLYOFFICE 显示 68.0，下划线线型、分散对齐、着重号、拼音、文档网格这类中文常用格式缺得多，往返也常把它们一起丢掉。
- **新一批开源与 AI 编辑器差距很大**：QuireKit Classic、WordCraft、MROffice、GenOffice 显示在 68～84 分，常用格式大体可用，问题集中在图表、浮动对象、公式和中文版式；docx-editor 显示 76.9，但编辑多为“仅保留”；Univer、OfficeCLI、JitWord 显示低于 56 分。
- **往返普遍比显示好**：多数产品保存时不重写没改过的部分，Word 重开基本完好。例外是 JitWord、Univer 与 LibreOffice（往返 50.5、73.1、78.7）。
- **复用内核的产品与原内核基本一致**：Euro-Office 9 项编辑抽样与 ONLYOFFICE 全部一致；ElyDoc 显示与往返抽样多数与 LibreOffice 一致，编辑因自制界面入口更少。

## 二、总分

总分按 显示 : 编辑 : 往返 = 5 : 3 : 2 合成；各维度内探针按常用 3、一般 2、冷门 1 加权，正确/可编辑/保留记满分，偏差/部分记一半。 编辑只比较各产品都测过的 73 个常用探针。WPS 桌面版的编辑按方法约定记满分（作为成熟办公软件的对照线，不逐项操作）。 界面判为“可编辑”的探针，如果编辑后导出的 DOCX 里改动只带出一部分或没有（见第六节），按“部分”计分。

| 产品 | 总分 | 显示 | 编辑 | 往返 | 显示-常用 | 显示-一般 | 显示-冷门 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| WPS 桌面版 | 96.8 | 94.1 | 100.0 | 98.5 | 94.4 | 93.0 | 100.0 |
| QuireKit Classic | 84.6 | 83.8 | 76.0 | 99.7 | 88.7 | 72.1 | 66.7 |
| WPS 网页版 | 82.5 | 85.6 | 67.1 | 97.7 | 88.2 | 79.1 | 83.3 |
| MROffice | 78.8 | 70.4 | 78.8 | 100.0 | 74.6 | 59.3 | 83.3 |
| LibreOffice | 78.6 | 73.9 | 86.3 | 78.7 | 75.0 | 70.9 | 83.3 |
| WordCraft | 77.6 | 71.3 | 77.4 | 93.8 | 74.3 | 64.0 | 66.7 |
| GenOffice | 76.9 | 68.7 | 75.3 | 100.0 | 71.5 | 61.6 | 66.7 |
| Euro-Office | 75.0* | 66.4 | 80.1* | 88.6 | 68.1 | 62.8 | 50.0 |
| ONLYOFFICE | 74.7 | 68.0 | 80.1 | 83.1 | 69.4 | 65.1 | 50.0 |
| docx-editor | 72.6 | 76.9 | 47.3 | 100.0 | 81.4 | 67.4 | 33.3 |
| OfficeCLI | 68.6 | 47.0 | 83.6 | 100.0 | 47.9 | 45.3 | 33.3 |
| Univer | 53.0 | 53.7 | 38.4 | 73.1 | 57.1 | 46.5 | 16.7 |
| JitWord | 38.9 | 37.1 | 34.2 | 50.5 | 40.3 | 28.4 | 66.7 |

* Euro-Office 的编辑按内核溯源只抽样复测，9 项与 ONLYOFFICE 全部一致，编辑分沿用 ONLYOFFICE。

QuireKit Classic 由本测评作者开发，测试文件、判定标准与其他产品相同，失败同样公开（见 [classic-backlog.zh-CN.md](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/classic-backlog.zh-CN.md)）。 OfficeCLI 没有编辑界面，编辑分来自它的命令行 `set` 操作，与其他产品的界面操作不完全可比。 显示一律按编辑界面判定：Word 参考与各产品都取页面视图的界面截图，WordCraft 取编辑器画布的页面渲染，OfficeCLI 没有编辑界面、取其 HTML 预览；PDF 只用于单列的“PDF 导出”核对，不计入总分。2026-12-09 按此口径重判了显示，改动见 [rejudge/diff.csv](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/rejudge/diff.csv)。

### 原始计数（不加权）

编辑列是界面操作的判定，未按导出核对降级。

| 产品 | 显示：正确 / 偏差 / 错误 / 缺失 | 编辑：可编辑 / 部分 / 仅保留 / 受损 / 不可用 | 往返：保留 / 部分 / 丢失 / 损坏 |
| --- | --- | --- | --- |
| WPS 桌面版 | 104 / 14 / 0 / 0 | 按约定记满分 | 228 / 6 / 0 / 0 |
| WPS 网页版 | 88 / 24 / 5 / 1 | 42 / 17 / 11 / 3 / 1 | 228 / 10 / 0 / 0 |
| QuireKit Classic | 88 / 16 / 6 / 7 | 68 / 29 / 12 / 1 / 7（117 项） | 232 / 2 / 0 / 0 |
| LibreOffice | 72 / 30 / 11 / 5 | 61 / 11 / 0 / 0 / 1 | 75 / 33 / 9 / 0 |
| ONLYOFFICE | 68 / 23 / 15 / 12 | 55 / 11 / 1 / 0 / 7 | 169 / 39 / 22 / 0 |
| Euro-Office | 65 / 25 / 16 / 12 | 抽样 9 项 | 97 / 12 / 8 / 0 |
| MROffice | 65 / 32 / 16 / 4 | 50 / 19 / 1 / 4 / 0 | 214 / 0 / 0 / 0 |
| WordCraft | 65 / 36 / 12 / 5 | 50 / 15 / 6 / 1 / 1 | 103 / 14 / 1 / 0 |
| GenOffice | 66 / 28 / 20 / 4 | 44 / 26 / 3 / 1 / 0 | 242 / 0 / 0 / 0 |
| docx-editor | 79 / 16 / 10 / 11 | 33 / 24 / 47 / 2 / 11（117 项） | 234 / 0 / 0 / 0 |
| OfficeCLI | 33 / 43 / 32 / 9 | 55 / 15 / 0 / 2 / 2 | 234 / 0 / 0 / 0 |
| Univer | 49 / 23 / 27 / 17 | 17 / 26 / 16 / 1 / 14 | 142 / 52 / 39 / 0 |
| JitWord | 31 / 25 / 23 / 40 | 11 / 29 / 8 / 0 / 26 | 85 / 62 / 79 / 12 |

显示共 121 个探针，“待复核”的项不计入（各产品 2～5 项，多为探针本身待完善）。往返的原样导出与局部编辑导出各计一次；桌面软件（LibreOffice、WordCraft、Euro-Office）只做了原样导出。

## 三、典型差异

以下每张图左上为 Word，其余按总分排列，标题旁是该产品的显示判定。

**斜线表头（C07-05，常用）**：WPS、Classic、MROffice、GenOffice、docx-editor、OfficeCLI 画出两条斜线；LibreOffice、ONLYOFFICE 系、WordCraft、Univer、JitWord 都没有。

[![C07-05 斜线表头](https://quirekit.github.io/docx-bench/img/overview/zh/C07-05.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/C07-05.webp)

**拼音指南（C14-01，常用）**：ONLYOFFICE、Euro-Office、docx-editor 连同基础文字一起不显示，读者看到的是缺字的句子；LibreOffice 只剩零散字母；Univer、JitWord 把拼音和汉字排成一行。

[![C14-01 拼音指南](https://quirekit.github.io/docx-bench/img/overview/zh/C14-01.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/C14-01.webp)

**下划线类型（C01-03，常用）**：ONLYOFFICE 与 Euro-Office 把六种线型都画成单线；Univer、docx-editor、OfficeCLI、JitWord 把“仅字下划线”画成连续线；WPS 网页版的“仅字下划线”整行不画。

[![C01-03 下划线类型](https://quirekit.github.io/docx-bench/img/overview/zh/C01-03.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/C01-03.webp)

**链接文本框（C08-08）**：WPS 两端、Classic、LibreOffice、WordCraft 让文字从第一个框续排到第二个框；其余产品第二个框为空，第一个框溢出或截断。

[![C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/img/overview/zh/C08-08.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/C08-08.webp)

**组合图（C09-02）**：GenOffice、WordCraft 丢掉折线与次坐标轴，只剩柱形；JitWord 图表整体不显示，导出也不含图表。

[![C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/img/overview/zh/C09-02.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/C09-02.webp)

**分段函数（C13-04）**：Univer、GenOffice、LibreOffice、docx-editor、JitWord 把对齐符 `&` 当文字显示，分段函数退化为一行文本。

[![C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/img/overview/zh/C13-04.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/C13-04.webp)

以上只是几个代表例子。121 个探针每个都有同样的总图，并附各产品的大图与判定原因，见网站的[探针页](https://quirekit.github.io/docx-bench/probes/)；图由 `tools/report/figures.py` 生成。

## 四、各产品要点

只写本轮测到的事实，按总分排列。每个产品附一张截图：取文字里点名的问题，左为 Word，右为该产品，标题旁是显示判定。逐项说明见 `verdicts/C*.csv` 与 `edit/<产品>.csv`，每项的截图见网站的产品页与探针页。

- **WPS 桌面版**：常用探针只有 8 项偏差，没有错误或缺失。偏差集中在表格边框冲突、饼图标签外移、删除修订不在行内显示和跨页长脚注。 [![WPS 桌面版 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-wps.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-wps.webp)
- **QuireKit Classic**：显示常用 88.7 分；往返几乎全部保留。问题在逗号式着重号、不等宽分栏、图形渐变与图案填充、VML 旧式形状、修订按类型而非按作者着色；编辑方面页眉页脚页码设置、装订线、分节符类型等 10 个常用项未达“可编辑”，已记入台账并在修复中。 [![QuireKit Classic 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-classic.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-classic.webp)
- **WPS 网页版**：显示接近桌面版，但“连续”分节符当作下一页，导出把兼容模式降到 Word 2010，回开后两端对齐末行与中西文间距有变化；编辑缺分散对齐、拼音等入口。 [![WPS 网页版 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-kdocs.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-kdocs.webp)
- **LibreOffice**：编辑入口最全（73 个常用探针 61 个可编辑）。显示上题注与交叉引用显示 “Error: Reference source not found”，脚注不按页重新编号，中文版式（标点挤压、禁则开关）不生效；往返有 9 项丢失、33 项部分。 [![LibreOffice 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-libreoffice.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-libreoffice.webp)
- **MROffice**：往返已判定的项目全部保留（未改动的部分逐字节不变）；审阅类导出失败、中文特殊排版与文档级设置的编辑导出未含改动，这些项记待复核。显示上图片项目符号、链接文本框、SECTIONPAGES、尾注位置有错；编辑中改页眉页脚的“首页不同”、页码格式、插入页码后文档保存失败，判受损。 [![MROffice 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-mroffice.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-mroffice.webp)
- **WordCraft**：显示偏差多、错误少；小数点制表位、标点挤压、图片项目符号、组合图、文字水印扩散到全文是主要错误。 [![WordCraft 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-wordcraft.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-wordcraft.webp)
- **GenOffice**：往返全部保留。显示上公式（斜分式、分段函数）、组合图、预设形状填充、链接文本框有错；分页常把段首“第”字留在上一页。 [![GenOffice 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-genoffice.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-genoffice.webp)
- **ONLYOFFICE / Euro-Office**：两者显示几乎相同。下划线线型、分散对齐、着重号、拼音、文档网格、奇偶页分节符、图片项目符号是常用项里的主要缺口，往返时这些设置多半一起丢失。 [![ONLYOFFICE / Euro-Office 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-onlyoffice.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-onlyoffice.webp)
- **docx-editor**：显示常用 81.4 分，排在前列；但 117 个探针里 47 个只能保留、没有修改入口，编辑 47.3 分。拼音不显示，公式线性分式丢斜线。 [![docx-editor 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-docx-editor.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-docx-editor.webp)
- **OfficeCLI**：没有编辑界面，显示来自其 HTML 预览：分节、页码、脚注、分栏、图表标签错误多（显示 47.0）。命令行修改与导出稳定，往返全部保留。 [![OfficeCLI 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-officecli.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-officecli.webp)
- **Univer**：图表、公式、项目符号、文档网格（一行一字、1 页扩成约 24 页）问题多；往返丢失 39 项。 [![Univer 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-univer.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-univer.webp)
- **JitWord**：Word 视图是一整张不分页的连续纸，页面、分节、页眉页脚、图表、脚注都不显示；导出重新生成文件，图表与脚注全部丢失，公式文档因 `&` 未转义 Word 无法打开。 [![JitWord 的典型显示问题：左为 Word，右为该产品](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-jitword.webp)](https://quirekit.github.io/docx-bench/img/overview/zh/evidence-jitword.webp)

## 五、内核溯源

复用成熟内核的产品只抽样复测，结论写成“与某内核一致 / 不一致”。抽样明细在 `kernel-check/`。

| 产品 | 内核 | 显示 | 编辑 | 往返 |
| --- | --- | --- | --- | --- |
| Euro-Office 9.3.8 | ONLYOFFICE 分支（界面与行为同 ONLYOFFICE Desktop Editors） | 全量测评，66.4 分，与 ONLYOFFICE 68.0 分接近，常用缺口相同 | 抽样 9 项，全部与 ONLYOFFICE 一致 | 全量测评，88.6 分 |
| ElyDoc（ElyOffice 0.1.18） | LibreOfficeKit 26.2.6.3（厂商自编，经 `ely-lok-worker` 调用），界面为自制 Rust/GPUI | 抽样 10 项，8 项与 LibreOffice 26.8 一致 | 抽样 8 项，4 项一致 | 抽样 5 项，4 项一致 |

ElyDoc 与 LibreOffice 的差别：

- **显示**：逗号式着重号不显示（LibreOffice 显示）；公式 e^(−t/τ) 的负号留在分式外，比 LibreOffice 更接近 Word，但公式变量为直体。这可能来自内核版本差异（26.2 对 26.8）或字体环境。
- **编辑**：ElyDoc 用自己的格式面板代替 LibreOffice 的对话框，入口更少。下划线没有线型与颜色、对齐没有分散对齐、修订按作者筛选后不能一次全部接受、没有拼音入口，这 4 项比 LibreOffice 低；表格拆分合并、脚注、斜线表头、目录更新与 LibreOffice 相同。
- **往返**：保存的文件在 Word 中与 LibreOffice 导出的表现基本相同；不同处是公式运算符两侧空隙被压缩。

## 六、编辑导出的核对

每个产品在编辑后都导出了 `edit/export-ops.docx`，对这些导出做了两项核对。

**Word 能否打开。** 共 178 份导出，用 Word 打开 176 份；Classic 的 C11 脚注与尾注、OfficeCLI 的 C08 图片与绘图，各连续两次没打开。

**改动是否留在导出里。** `tools/edit/check` 按探针写了 73 条断言，逐份对照原文件 XML，判断编辑操作的目标状态是否出现在导出中。结果在 `edit-check/<产品>.csv`。

| 产品 | 保留 | 部分 | 未体现 | 无法判定 |
| --- | --- | --- | --- | --- |
| OfficeCLI | 65 | 3 | 3 | 2 |
| LibreOffice | 58 | 14 | 0 | 1 |
| ONLYOFFICE | 57 | 7 | 7 | 2 |
| WordCraft | 57 | 8 | 6 | 2 |
| GenOffice | 55 | 12 | 5 | 1 |
| MROffice | 54 | 10 | 1 | 8 |
| Classic | 48 | 19 | 4 | 2 |
| WPS 网页版 | 46 | 14 | 10 | 3 |
| docx-editor | 28 | 16 | 26 | 3 |
| JitWord | 20 | 17 | 34 | 2 |
| Univer | 20 | 23 | 29 | 1 |

“未体现”多数对应界面里本来就判为不可用的探针。下面这些是需要看的情况：**界面上改成了，导出里没有，或只带出一部分**。

**界面里改了，导出里完全没有：** - docx-editor：C02-01，分散对齐导出成两端对齐。 - GenOffice：C08-12，形状的新填充色。 - JitWord：C01-03 下划线、C02-02 悬挂缩进、C05-02 边距与装订线、C13-04 公式。其中公式在导出里整块消失；图表、拼音、脚注、尾注也有同类整块丢失。 - Univer：C04-06 项目符号、C08-02 图片环绕、C09-02 折线颜色与标记、C10-04 超链接目标。

**界面判“可编辑”，导出只带出一部分：** - Classic： - C01-05 提升 3 磅。 - C01-06 字符间距紧缩。 - C02-02 悬挂缩进落到了相邻段。 - C07-10 行级居中仍在，可能盖过表格的右对齐。 - LibreOffice： - C02-03 最小值行距。 - C02-07 段前分页丢失。 - C04-04 重新编号只落在第一项。 - C06-01 首页页眉改动。 - C08-01 图片尺寸。 - WPS 网页版：C02-07 与下段同页。 - GenOffice：C01-01 汉字字体、C10-02 题注序号。 - docx-editor、MROffice：C12-01 接受部分修订后，其余修订标记也消失；两家的 C15-01 复选框内容为空。 - OfficeCLI：C11-02 长脚注丢了约一半文字。 - WordCraft：C05-09 图片水印页被叠上文字水印、C11-03 尾注位置改成文末。 - Univer：C06-03 断开链接时的改动残留在偶数页页眉、C07-02 全表行都被设成标题行。

**程序判不了的：** - C06-03 操作成功后与原文件完全一样，XML 区分不出做没做。 - 位置、环绕、视觉效果只比较 XML 偏移，不代表版面。 - 复选框、拼音写成 EQ 域等无法比对的情况，以界面判定为准。

这项核对已计入编辑分：界面判“可编辑”而导出为“部分”或“未体现”的探针，按“部分”计。

## 七、未覆盖与待复核

- **永中 Office**：没有 macOS 桌面版，本轮未测。
- **SuperDoc**：其引擎许可不允许用于基准测试，不在本报告中。
- **综合文档**（公文 GW01–GW08、论文与报告 PA01–PA13）：各产品截图与导出已采集，逐项判定待下一轮。
- **待复核**：C08-09 SmartArt、C12-05 批注卡片、C13-06 旧式公式对象、C15-04 嵌入 Excel、C15-05 嵌入字体这几个探针本身还未做好，各产品均不计分。
- **Word 无法打开的导出**：ONLYOFFICE 网页版综合文档 PA10 的编辑导出、WPS 网页版 C01 原样导出、WPS 网页版综合文档 GW01 原样导出，Word 打开时报错，需要人工处理修复提示后再核对。
- **测评者信息**：导出文件里的作者、批注人姓名已统一替换为“测评者”。

## 八、环境

macOS 26.5.2；参考 Microsoft Word for Mac 16.115.2。产品版本见 [products/README.zh-CN.md](https://github.com/quirekit/docx-bench/blob/main/products/README.zh-CN.md) 与 [environment.json](https://github.com/quirekit/docx-bench/blob/main/results/2026-12-05/environment.json)。 页数不同、分页位置前后移动只记录、不判缺陷。字体缺失导致的字形替换单独注明，不算排版错误。

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
