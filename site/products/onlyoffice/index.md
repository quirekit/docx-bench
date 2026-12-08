# ONLYOFFICE 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/onlyoffice/ · zh-CN: https://quirekit.github.io/docx-bench/products/onlyoffice/index.md · en: https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md

标杆 · 总分第 9 名

- **测试版本**: Docs 社区版 / Desktop 10.0.0（2026-12-05 至 2026-12-06 测试）
- **测试入口**: Docs 社区版 docker
- **DOCX 读写**: 原生 OOXML
- **项目地址**: [https://github.com/ONLYOFFICE/DocumentServer](https://github.com/ONLYOFFICE/DocumentServer)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/products/onlyoffice/index.md) | **74.7** | 68.0 | 80.1 | 83.1 | 69.4 | 65.1 | 50.0 | Docs 社区版 / Desktop 10.0.0 |

两者显示几乎相同。下划线线型、分散对齐、着重号、拼音、文档网格、奇偶页分节符、图片项目符号是常用项里的主要缺口，往返时这些设置多半一起丢失。

结果只代表测试时的版本。ONLYOFFICE 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（50 项未得满分，68 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#onlyoffice) | 常用 | 错误 | 双线、粗线、点线、波浪线、虚线、点划线全部画成普通单线，仅字下划线画成连续线，下划线颜色未显示为红色；往返：双线、粗、点、波浪、虚、点划、仅字下划线都变成单线，下划线颜色丢失 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#onlyoffice) | 常用 | 错误 | 加宽与紧缩生效，缩放 200% 与 50% 未生效，按 100% 显示；往返：字符加宽、紧缩保留，200%/50% 缩放丢失 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#onlyoffice) | 常用 | 缺失 | 两种着重号均未显示；往返：着重号丢失 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#onlyoffice) | 常用 | 错误 | 分散对齐未生效：末行与单行短段落按左对齐显示；往返：分散对齐丢失 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#onlyoffice) | 常用 | 错误 | 小数点对齐制表位未生效，数字紧贴标签；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#onlyoffice) | 常用 | 错误 | 标点挤压未生效；句号未悬挂到行尾外；中西文、中文与数字之间未自动加空；往返：段落禁则、标点溢出、中西文自动间距的关闭设置丢失 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#onlyoffice) | 常用 | 错误 | “切换属性示例”显示为加粗，Word 按切换属性取消加粗；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#onlyoffice) | 常用 | 错误 | 符号字体项目符号正确，但图片项目符号显示成普通圆点•；往返：图片项目符号丢失，变成圆点 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#onlyoffice) | 常用 | 错误 | 奇数页、偶数页分节符按下一页处理：未插入空白页，第 3 节落在偶数第 6 页、第 4 节落在奇数第 7 页；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#onlyoffice) | 常用 | 缺失 | 文档网格未生效：字距与行距均按普通排版，每行远超 28 字；往返：文档网格（每行 28 字、每页 22 行）丢失 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#onlyoffice) | 常用 | 缺失 | 两条斜线表头都未显示；往返后 Word 中斜线仍在；往返：单元格斜线丢失 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#onlyoffice) | 常用 | 错误 | “竖排文字”单元格按横排显示，其余方向与对齐正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#onlyoffice) | 常用 | 错误 | 链接文本框不续排：第二个框为空，第一个框文字溢出；往返：文本框链接丢失，第二个框为空，第一个框文字被截断 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#onlyoffice) | 常用 | 错误 | 脚注编号显示为阿拉伯数字 1、2、3，未用带圈数字；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#onlyoffice) | 常用 | 缺失 | 带拼音的基础文字和拼音整体未显示（“拼音指南”“长大、银行、重复”“饕餮”均消失）；往返：拼音连同基础文字一起丢失 |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md#onlyoffice) | 常用 | 偏差 | 各类行距生效，但未按文档网格（15.6 磅）取基准，单倍与多倍行距都比 Word 小（2.5 倍约 34 磅，Word 约 39 磅）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#onlyoffice) | 常用 | 偏差 | 文字水印正确；图片水印未做冲蚀，按原图深色显示；往返：文字水印保留，图片水印的冲蚀效果丢失 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#onlyoffice) | 常用 | 偏差 | 页眉页脚距边界正确，但页眉双线下边框显示为单条细线；往返：页眉的双线下边框变成单线 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#onlyoffice) | 常用 | 偏差 | A2/A3 边框冲突显示为蓝色（Word 为红色双线）；横条纹底纹显示为纯色；往返：红色双线下边框丢失，绿线和底纹保留 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#onlyoffice) | 常用 | 偏差 | 六种环绕生效；穿越型首行中间出现大段空白；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#onlyoffice) | 常用 | 偏差 | 星形 4.5 磅双线边框显示为粗单线，其余正确；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#onlyoffice) | 常用 | 偏差 | 网页界面：VML 矩形文本框、三角形与浮动圆角矩形的环绕正确；椭圆渐变方向为上浅下深，Word 为左浅右深；虚线箭头末端箭头略大于 Word。；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#onlyoffice) | 常用 | 偏差 | 饼图丙、丁的数据标签放到扇区外侧（Word 在扇区内）；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#onlyoffice) | 常用 | 偏差 | 跨页续排生效，但缺“（转下页）”通知，续接分隔线为通栏（Word 为短线），本探针前多出一页空白；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#onlyoffice) | 常用 | 偏差 | 尾注位置正确，但本探针前多出一页空白；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#onlyoffice) | 常用 | 偏差 | 网页界面：批注范围高亮，但页面不显示批注框，内容、回复与已解决状态需打开批注侧栏查看；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#onlyoffice) | 常用 | 偏差 | 网页界面：修订按作者区分颜色；批注只显示范围高亮，内容需打开批注侧栏；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#onlyoffice) | 常用 | 偏差 | 三个公式行距压紧，立方根指数“3”位置偏高；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#onlyoffice) | 常用 | 偏差 | 公式行距压紧，积分上下限位置与 Word 略有不同；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#onlyoffice) | 一般 | 缺失 | 字符边框均未显示；往返：字符边框丢失 |
| [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md#onlyoffice) | 一般 | 错误 | 隐藏文字“这是一段隐藏文字”被显示出来；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#onlyoffice) | 一般 | 缺失 | 阴影、空心、阴文、阳文均未显示；往返：阴影、空心、阴文、阳文丢失 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#onlyoffice) | 一般 | 缺失 | 两页内容都顶端对齐，垂直对齐未生效；往返：页面垂直居中和底端对齐丢失 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#onlyoffice) | 一般 | 错误 | 相对栏居中的框错位到左侧，与段落定位框重叠；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#onlyoffice) | 一般 | 缺失 | 带圈字符整体未显示；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#onlyoffice) | 一般 | 缺失 | 纵横混排未生效，按普通文字显示；往返：纵横混排丢失 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#onlyoffice) | 一般 | 缺失 | 双行合一未生效，按单行普通文字显示；往返：双行合一丢失，变成单行 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#onlyoffice) | 一般 | 缺失 | 合并字符内容未显示；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#onlyoffice) | 一般 | 错误 | 文本框内文字纵向排列但汉字字形横躺；整节竖排（p07）按横排显示；往返：文本框竖排保留，整节竖排丢失 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#onlyoffice) | 一般 | 缺失 | 下拉型窗体域结果“乙方案”未显示，复选框正确；往返：窗体域显示正常，退出时计算和下拉默认项丢失 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#onlyoffice) | 一般 | 偏差 | 首字下沉与悬挂均生效；下沉字位置偏上，第 4 行缩进量与 Word 不同；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#onlyoffice) | 一般 | 偏差 | 边框位置与颜色正确，但显示为单线，双线样式丢失；往返：页面边框的粗细双线变成单线 |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#onlyoffice) | 一般 | 偏差 | 线端箭头明显大于 Word；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#onlyoffice) | 一般 | 偏差 | 浮动组合插入到段落第一行之后，把段落拆开；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#onlyoffice) | 一般 | 偏差 | 网页界面：渐变填充与轮廓生效（缺黑体，字形替换为细体）；拱形与波形有弯曲但明显弱于 Word；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#onlyoffice) | 一般 | 偏差 | 短分隔线正确，第 4 条脚注整条容纳在本页未续排，续接分隔线和通知未出现；按网页编辑器“下载为 DOCX”判定：导出丢失 sectPr 中的 docGrid（lines/312），整篇行距变紧；另丢失标点压缩设置（compressPunctuation）和主题字体中的 Hans 中文字体 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#onlyoffice) | 一般 | 偏差 | 中英文之间自动加空未生效（“Word测试2026年版本v1.2”）；往返：“关闭自动加空”丢失，该行中英文之间又加了空 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md#onlyoffice) | 一般 | 偏差 | 表格行高未按兼容规则对齐网格，比 Word 矮；往返：兼容模式从 11 变成 15，表格行高兼容选项丢失 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#onlyoffice) | 冷门 | 错误 | 混排行中“Word 2016”显示为“2016 Word”；RTL 表格第一列在最左侧，单元格内“第一列 1”顺序颠倒；往返：从右到左段落保留，表格的从右到左方向丢失，列顺序反了 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#onlyoffice) | 冷门 | 偏差 | 画布内对象正确，画布浅灰底色与边框未显示；往返：画布的底色和边框丢失 |

### 显示扣分项截图

*C01-03 下划线类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p03.webp)

*C01-06 字符间距与缩放 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p06.webp)

*C01-09 着重号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p09.webp)

*C02-01 对齐方式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p01.webp)

*C02-05 制表位 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p05.webp)

*C02-09 中文版式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p13.webp)

*C03-05 直接格式覆盖样式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p05.webp)

*C04-06 项目符号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p06.webp)

*C05-03 分节符类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p07.webp)

*C05-05 文档网格 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p09.webp)

*C07-05 斜线表头 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p08.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p09.webp)

*C08-08 文本框与链接文本框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p08.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p01.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p02.webp)

*C14-01 拼音指南 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p01.webp)

*C02-03 行距 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p03.webp)

*C05-09 文字水印与图片水印 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p14.webp)
- ![ONLYOFFICE p15](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p15.webp)

*C06-07 页眉边框线与距边界距离 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p14.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p12.webp)

*C08-02 环绕方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p02.webp)

*C08-05 预设形状与填充线条 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p05.webp)

*C08-12 VML 旧式形状 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p12.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p03.webp)

*C11-02 跨页续排的长脚注 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p03.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p04.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p06.webp)

*C11-03 尾注位置 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p07.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p08.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p10.webp)

*C12-05 批注、回复与已解决 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p05.webp)

*C12-06 多作者 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p06.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p03.webp)

*C13-05 积分、求和与极限 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p05.webp)

*C01-08 字符边框 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p08.webp)

*C01-10 隐藏文字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p10.webp)

*C01-12 文字效果 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p12.webp)

*C05-08 页面垂直对齐 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p12.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p13.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p03.webp)

*C14-02 带圈字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p02.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p03.webp)

*C14-04 双行合一 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p05.webp)

*C14-06 竖排文字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p06.webp)

*C15-03 旧式窗体域 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p03.webp)

*C02-08 首字下沉与悬挂 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p12.webp)

*C05-06 页面边框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p10.webp)

*C08-06 自由曲线与箭头 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p06.webp)

*C08-07 组合对象 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p07.webp)

*C08-10 艺术字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p10.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p10.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p02.webp)

*C17-02 兼容模式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p02.webp)

*C16-01 从右到左段落与表格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p01.webp)

*C08-11 绘图画布 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p11.webp)

## 编辑扣分项（21 项未得满分，53 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#onlyoffice) | 常用 | 不可用 | 各种下划线都显示成黑色单线，下划线颜色也不显示；开始选项卡只有单下划线开关，段落高级设置 → 字体也没有下划线线型与颜色，无法改为波浪线；导出核对：仍为 single，无颜色 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#onlyoffice) | 常用 | 不可用 | 着重号未显示；开始选项卡与 段落高级设置 → 字体 中都没有着重号设置，无从修改；导出核对：没有新增或改类型的着重号 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#onlyoffice) | 常用 | 不可用 | 开始选项卡与段落高级设置 → 对齐只有左、中心、右、两端对齐，没有分散对齐，无法把居中段落改为分散对齐；原有分散对齐段落按两端对齐显示，单行短段落没有撑满；导出核对：居中段的对齐为 center，不是分散对齐 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#onlyoffice) | 常用 | 不可用 | 连续标点未压缩、中西文之间没有自动加空，特性本身未显示；段落高级设置、布局选项卡与文件 → 高级设置也都没有标点挤压与中西文自动加空的开关；导出核对：标点挤压已变（characterSpacingControl compressPunctuation→doNotCompress，段落 topLinePunct 新增 0）；中西文自动加空有切换 0 处（关→开仅在显式写出属性时计）（另有 2 处关→开但属性被省略，可能是导出丢了属性，不计） |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#onlyoffice) | 常用 | 仅保留 | 正规形式编号照常显示；开始 → 多级列表下拉 → 列表设置中只有类型、数字格式与级别，没有“正规形式编号”选项，无法开启或关闭；导出核对：第二级仍为正规形式（isLgl） |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#onlyoffice) | 常用 | 不可用 | 文档网格未显示；布局 → 边距 → 自定义边距等页面设置中没有文档网格（每行字数、每页行数）设置，无从修改；导出核对：导出的节没有 docGrid |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#onlyoffice) | 常用 | 不可用 | 斜线表头的斜线未显示；表格右键菜单、表格高级设置的边框与背景中都没有斜线边框，无从修改；导出核对：首格文字未改；两条斜线都不在导出里，更像是导入时丢失而不是删除了一条 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#onlyoffice) | 常用 | 不可用 | 拼音指南的拼音不显示；开始、插入选项卡中都没有拼音指南入口，无从修改；导出核对：导出里没有任何拼音（原 11 处），拼音丢失 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#onlyoffice) | 常用 | 部分 | 选中“加宽 3 磅”示例，右键 → 段落高级设置 → 字体 → 字符间距改为 -1 磅，文字收紧；对话框没有字符缩放项，原 200%、50% 缩放也未显示，无法修改缩放；导出核对：加宽行间距 ['-20']（要 -20），缩放行 ['None']（要 150） |
| [C01-07 突出显示与字符底纹](https://quirekit.github.io/docx-bench/probes/C01-07/index.md#onlyoffice) | 常用 | 部分 | 开始 → 突出显示把黄色改为绿色成功；没有字符底纹入口（只有段落底纹与突出显示），无法给文字加字符底纹；导出核对：黄色行示例已变绿色；新增字符底纹的文字：无 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#onlyoffice) | 常用 | 部分 | 右键 → 段落高级设置 → 标签：新增 300 磅右对齐带点状前导符的制表位并删除原 225.638 磅制表位，生效；但对齐只有左、中心、右三种，没有小数点对齐，原小数点对齐制表位也无法设回；导出核对：新增制表位 [('right', 6000, 'dot')]；删除制表位 [('decimal', 4513, 'none')]（新增的不是带前导符的小数点制表位） |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#onlyoffice) | 常用 | 部分 | 右键 → 段落高级设置 → 边框和填充：把红色边框改为 1.5 磅蓝色外框、底纹改为黄色，生效；但只能选粗细和颜色，没有线型（虚线、双线等）选项；导出核对：边框线型未改，颜色已改，底纹色已改 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#onlyoffice) | 常用 | 部分 | 布局 → 换行符 → 插入分节符 → 奇数页可新插入奇数页分节符；已有分节符没有修改类型的入口（没有“节的起始位置”设置），下一页改连续只能删掉分节符后重插 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#onlyoffice) | 常用 | 部分 | 双击页眉进入编辑，选中页面中央的“内部资料”艺术字水印改为“绝密资料”，只影响本节；再进入图片水印页的页眉选中图片水印按 Delete 删除。布局 → 水印 → 自定义水印能识别文字水印，但改字会套用到全文所有节，且不识别图片水印，只能进页眉直接改 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#onlyoffice) | 常用 | 部分 | 双击页眉，页眉和页脚 → 页眉顶端距离由 28.35 改为 45 磅，页眉下移；右键页眉段落 → 段落高级设置 → 边框和填充把下框线改为 1.5 磅红色。边框只有粗细和颜色，没有双线等线型，原双线下框线显示为单线 |
| [C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#onlyoffice) | 常用 | 部分 | 右键居中表格 → 表格高级设置 → 文本环绕 → 对齐选右，表格移到右侧；左缩进表格在同一处把“从左缩进”由 1.48 cm 改为 70 磅，表格随之右移；导出核对：居中表格 jc center→right（行级 ['center']）；左缩进 840→1400；行级 jc 仍与表格级冲突 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#onlyoffice) | 常用 | 部分 | 右键“1-3” → 插入 → 右栏，各行增加一列；右键“2-3” → 删除 → 单元格（向左移动）删掉该格。插入列时第 3、5 行在跨列单元格前多出空格，3-2、5-2 的跨列位置右移一格，与上方各列错位 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#onlyoffice) | 常用 | 部分 | 选中折线图后单击“访问量”折线，右侧形状设置把线条改为绿色；再单击该系列的数据标记，把标记填充和边框也改为绿色。图表高级设置只有显示/隐藏标记，没有标记形状和大小选项；导出核对：改色的折线 ['访问量']，改标记的折线 无 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#onlyoffice) | 常用 | 部分 | 选中饼图，图表设计 → 编辑数据把产品丁由 14 改为 30，各扇区比例正确重算；图表元素 → 数据标签 → 居中 可移动标签，但标签随即多出“3000%”式的值，图表高级设置的数据标签只有系列名称、分类名称、值，没有百分比选项，无法保持原“类别：百分比”标签 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#onlyoffice) | 常用 | 部分 | 引用 → 脚注 → 插入脚注可新增脚注，后续编号顺延；笔记设置把数字格式改为 i, ii, iii、每页重新编号后生效（“应用更改于”选“当前章节”时实际改到了文档最后一节，需选“整个文件”）。但原有带圈数字格式未显示（显示为 1、2、3），设置框格式栏显示为“15”、编号栏为“每节重编行号”，格式列表没有带圈数字，无法设回原格式 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#onlyoffice) | 常用 | 部分 | 协作选项卡的同意只有“当前更改/所有更改”，显示模式也没有按审阅者筛选；只能用下一个逐条查看气球中的作者，手动同意审阅者甲的“第一阶段”插入，无法一次只接受某一位作者的修订 |

### 编辑扣分项截图

*C01-03 下划线类型 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-after.webp)

*C01-09 着重号 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-after.webp)

*C02-01 对齐方式 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-after.webp)

*C02-09 中文版式 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-after.webp)

*C04-05 正规形式编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-after.webp)

*C05-05 文档网格 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-after.webp)

*C07-05 斜线表头 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-after.webp)

*C14-01 拼音指南 · 编辑 不可用：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-after.webp)

*C01-06 字符间距与缩放 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-after.webp)

*C01-07 突出显示与字符底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-07-after.webp)

*C02-05 制表位 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-after.webp)

*C02-06 段落边框与底纹 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-06-after.webp)

*C05-03 分节符类型 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-after.webp)

*C05-09 文字水印与图片水印 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-09-after.webp)

*C06-07 页眉边框线与距边界距离 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-after.webp)

*C07-10 表格对齐与缩进 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-after.webp)

*C09-02 折线图与组合图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-after.webp)

*C11-01 脚注编号格式与每页重新编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-01-after.webp)

*C12-06 多作者 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-after.webp)

## 往返扣分项（32 项未得满分，85 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#onlyoffice) | 常用 | 丢失 | 双线、粗线、点线、波浪线、虚线、点划线全部画成普通单线，仅字下划线画成连续线，下划线颜色未显示为红色；往返：双线、粗、点、波浪、虚、点划、仅字下划线都变成单线，下划线颜色丢失 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#onlyoffice) | 常用 | 丢失 | 两种着重号均未显示；往返：着重号丢失 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#onlyoffice) | 常用 | 丢失 | 文档网格未生效：字距与行距均按普通排版，每行远超 28 字；往返：文档网格（每行 28 字、每页 22 行）丢失 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#onlyoffice) | 常用 | 丢失 | 两条斜线表头都未显示；往返后 Word 中斜线仍在；往返：单元格斜线丢失 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#onlyoffice) | 常用 | 丢失 | 链接文本框不续排：第二个框为空，第一个框文字溢出；往返：文本框链接丢失，第二个框为空，第一个框文字被截断 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#onlyoffice) | 常用 | 丢失 | 带拼音的基础文字和拼音整体未显示（“拼音指南”“长大、银行、重复”“饕餮”均消失）；往返：拼音连同基础文字一起丢失 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#onlyoffice) | 常用 | 部分 | 加宽与紧缩生效，缩放 200% 与 50% 未生效，按 100% 显示；往返：字符加宽、紧缩保留，200%/50% 缩放丢失 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#onlyoffice) | 常用 | 部分 | 分散对齐未生效：末行与单行短段落按左对齐显示；往返：分散对齐丢失 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#onlyoffice) | 常用 | 部分 | 标点挤压未生效；句号未悬挂到行尾外；中西文、中文与数字之间未自动加空；往返：段落禁则、标点溢出、中西文自动间距的关闭设置丢失 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#onlyoffice) | 常用 | 部分 | 符号字体项目符号正确，但图片项目符号显示成普通圆点•；往返：图片项目符号丢失，变成圆点 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#onlyoffice) | 常用 | 部分 | 文字水印正确；图片水印未做冲蚀，按原图深色显示；往返：文字水印保留，图片水印的冲蚀效果丢失 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#onlyoffice) | 常用 | 部分 | 页眉页脚距边界正确，但页眉双线下边框显示为单条细线；往返：页眉的双线下边框变成单线 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#onlyoffice) | 常用 | 部分 | A2/A3 边框冲突显示为蓝色（Word 为红色双线）；横条纹底纹显示为纯色；往返：红色双线下边框丢失，绿线和底纹保留 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#onlyoffice) | 常用 | 部分 | 网页界面：格式修订以彩色框标示并带修订竖线，新格式（加粗、红色斜体、取消下划线）正确显示；往返：段落格式修订丢失 |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#onlyoffice) | 一般 | 丢失 | 字符边框均未显示；往返：字符边框丢失 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#onlyoffice) | 一般 | 丢失 | 阴影、空心、阴文、阳文均未显示；往返：阴影、空心、阴文、阳文丢失 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#onlyoffice) | 一般 | 丢失 | 两页内容都顶端对齐，垂直对齐未生效；往返：页面垂直居中和底端对齐丢失 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#onlyoffice) | 一般 | 丢失 | 纵横混排未生效，按普通文字显示；往返：纵横混排丢失 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#onlyoffice) | 一般 | 丢失 | 双行合一未生效，按单行普通文字显示；往返：双行合一丢失，变成单行 |
| [C01-13 主题字体与主题颜色](https://quirekit.github.io/docx-bench/probes/C01-13/index.md#onlyoffice) | 一般 | 部分 | 主题颜色正确；字体替换：中文回退为宋体类；往返：主题颜色保留，主题中文字体丢失，标题中文字形改变 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#onlyoffice) | 一般 | 部分 | 边框位置与颜色正确，但显示为单线，双线样式丢失；往返：页面边框的粗细双线变成单线 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#onlyoffice) | 一般 | 部分 | 行号与取消行号段处理正确（折行因字宽不同）；往返：“取消行号”丢失，被排除的段落也有行号 |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md#onlyoffice) | 一般 | 部分 | 往返仅时间域刷新；往返：文档变量丢失，DOCVARIABLE 只剩缓存结果 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#onlyoffice) | 一般 | 部分 | 文本框内文字纵向排列但汉字字形横躺；整节竖排（p07）按横排显示；往返：文本框竖排保留，整节竖排丢失 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md#onlyoffice) | 一般 | 部分 | 与 Word 一致；往返：表格内容在，重复节控件丢失 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#onlyoffice) | 一般 | 部分 | 下拉型窗体域结果“乙方案”未显示，复选框正确；往返：窗体域显示正常，退出时计算和下拉默认项丢失 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#onlyoffice) | 一般 | 部分 | 中英文之间自动加空未生效（“Word测试2026年版本v1.2”）；往返：“关闭自动加空”丢失，该行中英文之间又加了空 |
| [C17-01 限制编辑与只读推荐](https://quirekit.github.io/docx-bench/probes/C17-01/index.md#onlyoffice) | 一般 | 部分 | 页面内容一致；保护与只读推荐设置均保留；往返：限制编辑和例外区域保留，“建议只读打开”丢失 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md#onlyoffice) | 一般 | 部分 | 表格行高未按兼容规则对齐网格，比 Word 矮；往返：兼容模式从 11 变成 15，表格行高兼容选项丢失 |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md#onlyoffice) | 一般 | 部分 | 主题色与 Georgia/Verdana 正确，中文楷体为字体替换；往返：主题中的黑体、楷体丢失，中文不再用楷体 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#onlyoffice) | 冷门 | 部分 | 画布内对象正确，画布浅灰底色与边框未显示；往返：画布的底色和边框丢失 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#onlyoffice) | 冷门 | 部分 | 混排行中“Word 2016”显示为“2016 Word”；RTL 表格第一列在最左侧，单元格内“第一列 1”顺序颠倒；往返：从右到左段落保留，表格的从右到左方向丢失，列顺序反了 |

### 往返扣分项截图

*C01-03 下划线类型 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p03.webp)

*C01-09 着重号 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p09.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p09.webp)

*C05-05 文档网格 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p10.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p10.webp)

*C07-05 斜线表头 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p08.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p08.webp)

*C08-08 文本框与链接文本框 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p08.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p08.webp)

*C14-01 拼音指南 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p01.webp)

*C01-06 字符间距与缩放 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p06.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p06.webp)

*C02-01 对齐方式 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p01.webp)

*C02-09 中文版式 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p13.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p13.webp)

*C04-06 项目符号 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export/p06.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export-edited/p06.webp)

*C05-09 文字水印与图片水印 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p15.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p15.webp)

*C06-07 页眉边框线与距边界距离 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export/p14.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export-edited/p14.webp)

*C07-09 边框冲突与单元格底纹 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p12.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p12.webp)

*C12-02 格式修订 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export/p02.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export-edited/p02.webp)

*C01-08 字符边框 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p08.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p08.webp)

*C01-12 文字效果 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p12.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p12.webp)

*C05-08 页面垂直对齐 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p13.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p13.webp)

*C14-03 纵横混排 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

*C14-04 双行合一 · 往返 丢失 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p04.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p04.webp)

*C01-13 主题字体与主题颜色 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p13.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p13.webp)

*C05-06 页面边框 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p11.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p11.webp)

*C05-07 行号 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p12.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p12.webp)

*C10-05 日期与文档属性域 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export/p05.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export-edited/p05.webp)

*C14-06 竖排文字 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

*C15-02 重复节内容控件 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p02.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p02.webp)

*C15-03 旧式窗体域 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p03.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p03.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p02.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p02.webp)

*C17-01 限制编辑与只读推荐 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p01.webp)

*C17-02 兼容模式 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p02.webp)

*C17-04 主题 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p04.webp)

*C08-11 绘图画布 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p11.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p11.webp)

*C16-01 从右到左段落与表格 · 往返 部分 · 往返：ONLYOFFICE 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word 打开ONLYOFFICE原样导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p01.webp)
- ![Word 打开ONLYOFFICE编辑后导出](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p01.webp)

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-onlyoffice/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-onlyoffice/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-onlyoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-mroffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-onlyoffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-euro-office/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
