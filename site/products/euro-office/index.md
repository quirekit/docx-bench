# Euro-Office 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/euro-office/ · zh-CN: https://quirekit.github.io/docx-bench/products/euro-office/index.md · en: https://quirekit.github.io/docx-bench/en/products/euro-office/index.md

溯源 · 总分第 8 名

- **测试版本**: 9.3.8（2026-12-05 至 2026-12-06 测试）
- **测试入口**: Desktop Editors
- **DOCX 读写**: ONLYOFFICE 分支
- **项目地址**: [https://github.com/Euro-Office/DocumentServer](https://github.com/Euro-Office/DocumentServer)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Euro-Office](https://quirekit.github.io/docx-bench/products/euro-office/index.md) | **75.0*** | 66.4 | 80.1* | 88.6 | 68.1 | 62.8 | 50.0 | 9.3.8 |

两者显示几乎相同。下划线线型、分散对齐、着重号、拼音、文档网格、奇偶页分节符、图片项目符号是常用项里的主要缺口，往返时这些设置多半一起丢失。

结果只代表测试时的版本。Euro-Office 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（53 项未得满分，65 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#euro-office) | 常用 | 错误 | 双线、粗线、点线、波浪线、虚线、点划线全部画成普通单线，仅字下划线画成连续线，红色下划线显示为黑色；往返：下划线线型保留，红色下划线颜色丢失、变为黑色 |
| [C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#euro-office) | 常用 | 错误 | 加宽 3 磅与紧缩 1 磅生效，缩放 200% 与 50% 未生效，按 100% 显示 |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#euro-office) | 常用 | 缺失 | 点式与逗号式着重号均未显示；往返：点式与逗号式着重号丢失 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#euro-office) | 常用 | 错误 | 分散对齐未生效：多行段落末行与单行短段落按左对齐显示；往返：分散对齐被改为两端对齐，末行与单行短段落不再分散排列 |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#euro-office) | 常用 | 错误 | 小数点对齐制表位未生效，数字紧贴标签；左、居中、右对齐与前导符正确 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#euro-office) | 常用 | 错误 | 标点挤压未生效；句号未悬挂到行尾外；中西文、中文与数字之间未自动加空；往返：文档级标点压缩设置丢失；段落上关闭的行首行尾禁则、标点溢出与中西文自动加空设置丢失，按默认开启排版 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#euro-office) | 常用 | 错误 | “切换属性示例”显示为加粗，Word 按切换属性取消加粗；标题 1 行距比 Word 大 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#euro-office) | 常用 | 错误 | 符号字体项目符号正确，但图片项目符号显示成普通圆点•；往返：图片项目符号丢失，变为圆点 |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#euro-office) | 常用 | 错误 | 奇数页、偶数页分节符按下一页处理：第 3 节落在偶数第 6 页、第 4 节落在奇数第 7 页（界面中无空白页；Word 界面同样隐藏空白页，判定依据为节所在页的奇偶） |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#euro-office) | 常用 | 缺失 | 文档网格未生效：字距与行距按普通排版，字符未按每行 28 字、每页 22 行均分 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#euro-office) | 常用 | 缺失 | 左上斜线与反斜线两条斜线表头都未显示；往返：左上斜线与反斜线两条单元格斜线丢失 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#euro-office) | 常用 | 错误 | “竖排文字”单元格按横排显示；单元格边距、垂直对齐与两种旋转方向正确 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#euro-office) | 常用 | 错误 | 链接文本框不续排：第二个框为空，第一个框文字溢出被截断 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#euro-office) | 常用 | 错误 | 脚注编号显示为阿拉伯数字 1、2、3，未用带圈数字（每页重新编号正确）；往返：标点压缩设置（compressPunctuation）丢失，长段落换行位置略变（不降级） |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#euro-office) | 常用 | 缺失 | 带拼音的基础文字和拼音整体未显示（“拼音指南”“长大、银行、重复”“饕餮”均消失）；往返：拼音连同基础文字一起丢失 |
| [C02-03 行距](https://quirekit.github.io/docx-bench/probes/C02-03/index.md#euro-office) | 常用 | 偏差 | 最小值与固定值正确，但单倍与多倍行距未按文档网格（15.6 磅）取基准：单倍约 14 磅、2.5 倍约 34 磅（Word 约 15.6 磅、39 磅） |
| [C02-06 段落边框与底纹](https://quirekit.github.io/docx-bench/probes/C02-06/index.md#euro-office) | 常用 | 偏差 | 同边框合并正确；红、蓝不同边框的相邻段落之间无间隙，红框底边未画出、由蓝框顶边代替 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#euro-office) | 常用 | 偏差 | 标题编号正确，正文段不参与编号；但界面中标题 1“第1章 概述”中文为常规粗细，只有数字加粗（Word 黑体加粗）；标题 2 正常 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#euro-office) | 常用 | 偏差 | 文字水印正确；图片水印未做冲蚀，按原图深色显示；往返：文字水印保留，图片水印的冲蚀效果丢失，按原图深色显示 |
| [C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#euro-office) | 常用 | 偏差 | 页眉页脚距边界与页脚单线正确，但页眉深蓝双线下边框显示为单条细线 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#euro-office) | 常用 | 偏差 | A2/A3 边框冲突显示为蓝色线（Word 为红色双线）；横条纹底纹显示为纯色 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#euro-office) | 常用 | 偏差 | 六种环绕均生效，但穿越型首行中间出现大段空白 |
| [C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#euro-office) | 常用 | 偏差 | 五角星 4.5 磅双线边框显示为粗单线；椭圆斜线图案变为更密的深色网格；三角形内文字折成两行 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#euro-office) | 常用 | 偏差 | 矩形文本框、三角形与浮动圆角矩形环绕正确；椭圆渐变为上浅下深（Word 为左浅右深），虚线箭头末端箭头偏大；往返：浮动圆角矩形的灰色阴影丢失 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#euro-office) | 常用 | 偏差 | 饼图丙、丁的数据标签放到扇区外侧（Word 在扇区内）；圆环图标签位置正确 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#euro-office) | 常用 | 偏差 | 跨页续排生效，但缺“（转下页）”通知，续接分隔线为通栏，本探针前多出一页空白（p03）；往返：标点压缩设置（compressPunctuation）丢失，长段落换行位置略变（不降级） |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#euro-office) | 常用 | 偏差 | 节末尾注 i、ii 与文档末尾注 iii 位置正确，但本探针前多出一页空白（p07）；往返：标点压缩设置（compressPunctuation）丢失，长段落换行位置略变（不降级） |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#euro-office) | 常用 | 偏差 | 界面：批注范围高亮/括号标示，但页面不显示批注框，内容、回复与已解决状态不可见（与 OnlyOffice 一致） |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#euro-office) | 常用 | 偏差 | 界面：修订按作者区分颜色，格式修订以框标示；批注只显示范围高亮，页面无批注框（与 OnlyOffice 一致） |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#euro-office) | 常用 | 偏差 | 三个公式行距压紧，立方根次数“3”位置偏高、离根号较远 |
| [C13-05 积分、求和与极限](https://quirekit.github.io/docx-bench/probes/C13-05/index.md#euro-office) | 常用 | 偏差 | 公式行距压紧，二重积分下标 D 与被积式之间空隙明显大于 Word |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#euro-office) | 一般 | 缺失 | 字符边框与红色双线边框均未显示；往返：字符边框与红色双线边框丢失 |
| [C01-10 隐藏文字](https://quirekit.github.io/docx-bench/probes/C01-10/index.md#euro-office) | 一般 | 错误 | 隐藏文字“这是一段隐藏文字”被显示出来并占位 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#euro-office) | 一般 | 缺失 | 阴影、空心、阴文、阳文均未显示，按普通文字绘制；往返：阴影、空心、阴文、阳文丢失，变为普通文字 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#euro-office) | 一般 | 缺失 | 两页内容都顶端对齐，页面垂直居中与底端对齐未生效（按界面整页截图核对）；往返：页面垂直居中与底端对齐丢失，两页内容都顶端对齐 |
| [C07-03 行跨页断开与禁止断开](https://quirekit.github.io/docx-bench/probes/C07-03/index.md#euro-office) | 一般 | 错误 | 设为禁止跨页断开的第 2 行被拆到两页（第 01–16 行在第 4 页、其余在第 5 页），未整行移到下一页 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#euro-office) | 一般 | 错误 | 相对栏居中的文本框错位到左侧，与相对段落定位的文本框重叠；其余定位基准正确 |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#euro-office) | 一般 | 缺失 | 带圈字符整体未显示 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#euro-office) | 一般 | 缺失 | 纵横混排未生效，“12”“05”“AB”“2026”按普通横排文字显示；往返：纵横混排丢失，按普通横排文字导出 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#euro-office) | 一般 | 缺失 | 双行合一未生效，四组均按单行普通文字显示且括号消失；往返：双行合一丢失，括号消失，变成单行普通文字 |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#euro-office) | 一般 | 缺失 | 合并字符内容未显示 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#euro-office) | 一般 | 错误 | 文本框内文字纵向排列但汉字字形横躺；整节竖排（p07）按横排显示；往返：文本框竖排保留，整节竖排（textDirection tbRl）丢失，变为横排 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#euro-office) | 一般 | 缺失 | 下拉型窗体域结果“乙方案”未显示，文字型与复选框正确 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#euro-office) | 一般 | 偏差 | 首字下沉与悬挂均生效；下沉字位置偏上，下沉段第 4 行缩进量与 Word 不同 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#euro-office) | 一般 | 偏差 | 边框位置与颜色正确，但粗细双线显示为单线（新材料裁掉了页面边框，按界面整页截图 p10 核对） |
| [C08-06 自由曲线与箭头](https://quirekit.github.io/docx-bench/probes/C08-06/index.md#euro-office) | 一般 | 偏差 | 形状与线型正确，但线端箭头明显大于 Word |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#euro-office) | 一般 | 偏差 | 嵌入组合正确，但浮动组合副本插在段落第一行之后，把段落拆开 |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#euro-office) | 一般 | 偏差 | 渐变与轮廓生效但字形替换为细体（字体替换）；拱形与波形有弯曲但明显弱于 Word |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#euro-office) | 一般 | 偏差 | 短分隔线正确，但第 4 条脚注整条容纳在本页未续排，续接分隔线和“（转下页）”通知未出现；往返：标点压缩设置（compressPunctuation）丢失，长段落换行位置略变（不降级） |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#euro-office) | 一般 | 偏差 | 中英文之间自动加空未生效（“Word测试2026年版本v1.2”与关闭自动加空一行相同）；日文改用粗黑字形为字体替换；往返：“关闭自动加空”（autoSpaceDE/DN）丢失，该行中英文之间又加了空 |
| [C17-02 兼容模式](https://quirekit.github.io/docx-bench/probes/C17-02/index.md#euro-office) | 一般 | 偏差 | 表格行高未按兼容规则（adjustLineHeightInTable）调整，每行比 Word 矮约 15% |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#euro-office) | 冷门 | 错误 | 混排行中“Word 2016”显示为“2016 Word”；从右到左表格列顺序反了（第一列在最左），单元格内“第一列 1”顺序颠倒 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#euro-office) | 冷门 | 偏差 | 画布内对象正确，画布浅灰底色与灰色边框未显示；往返：画布浅灰底色与灰色边框丢失 |

### 显示扣分项截图

*C01-03 下划线类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C01/p03.webp)

*C01-06 字符间距与缩放 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C01/p06.webp)

*C01-09 着重号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C01/p09.webp)

*C02-01 对齐方式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C02/p01.webp)

*C02-05 制表位 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C02/p05.webp)

*C02-09 中文版式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C02/p13.webp)

*C03-05 直接格式覆盖样式 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C03/p05.webp)

*C04-06 项目符号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C04/p06.webp)

*C05-03 分节符类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C05/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C05/p06.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C05/p07.webp)

*C05-05 文档网格 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C05/p09.webp)

*C07-05 斜线表头 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C07/p07.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C07/p08.webp)

*C08-08 文本框与链接文本框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C08/p08.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C11/p01.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C11/p02.webp)

*C14-01 拼音指南 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C14/p01.webp)

*C02-03 行距 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C02/p03.webp)

*C02-06 段落边框与底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C02/p06.webp)

*C04-03 标题编号与标题样式关联 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C04/p03.webp)

*C05-09 文字水印与图片水印 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C05/p14.webp)
- ![Euro-Office p15](https://quirekit.github.io/docx-bench/img/euro-office/C05/p15.webp)

*C06-07 页眉边框线与距边界距离 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C06/p14.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C07/p11.webp)

*C08-02 环绕方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C08/p02.webp)

*C08-05 预设形状与填充线条 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C08/p05.webp)

*C08-12 VML 旧式形状 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C08/p12.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C09/p03.webp)

*C11-02 跨页续排的长脚注 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C11/p04.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C11/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C11/p06.webp)

*C11-03 尾注位置 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C11/p08.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C11/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C11/p10.webp)

*C12-05 批注、回复与已解决 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C12/p05.webp)

*C12-06 多作者 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C12/p06.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C13/p03.webp)

*C13-05 积分、求和与极限 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C13/p05.webp)

*C01-08 字符边框 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C01/p08.webp)

*C01-10 隐藏文字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C01/p10.webp)

*C01-12 文字效果 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C01/p12.webp)

*C05-08 页面垂直对齐 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C05/p12.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C05/p13.webp)

*C07-03 行跨页断开与禁止断开 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C07/p04.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C07/p05.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C08/p03.webp)

*C14-02 带圈字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C14/p02.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C14/p03.webp)

*C14-04 双行合一 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C14/p05.webp)

*C14-06 竖排文字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C14/p06.webp)

*C15-03 旧式窗体域 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C15/p03.webp)

*C02-08 首字下沉与悬挂 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C02/p12.webp)

*C05-06 页面边框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C05/p10.webp)

*C08-06 自由曲线与箭头 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C08/p06.webp)

*C08-07 组合对象 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C08/p07.webp)

*C08-10 艺术字 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C08/p10.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C11/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C11/p10.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C16/p02.webp)

*C17-02 兼容模式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C17/p02.webp)

*C16-01 从右到左段落与表格 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C16/p01.webp)

*C08-11 绘图画布 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C08/p11.webp)

## 编辑扣分项（0 项未得满分，0 项满分）

没有扣分项。

## 往返扣分项（20 项未得满分，97 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#euro-office) | 常用 | 丢失 | 点式与逗号式着重号均未显示；往返：点式与逗号式着重号丢失 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#euro-office) | 常用 | 丢失 | 左上斜线与反斜线两条斜线表头都未显示；往返：左上斜线与反斜线两条单元格斜线丢失 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#euro-office) | 常用 | 丢失 | 带拼音的基础文字和拼音整体未显示（“拼音指南”“长大、银行、重复”“饕餮”均消失）；往返：拼音连同基础文字一起丢失 |
| [C01-03 下划线类型](https://quirekit.github.io/docx-bench/probes/C01-03/index.md#euro-office) | 常用 | 部分 | 双线、粗线、点线、波浪线、虚线、点划线全部画成普通单线，仅字下划线画成连续线，红色下划线显示为黑色；往返：下划线线型保留，红色下划线颜色丢失、变为黑色 |
| [C02-01 对齐方式](https://quirekit.github.io/docx-bench/probes/C02-01/index.md#euro-office) | 常用 | 部分 | 分散对齐未生效：多行段落末行与单行短段落按左对齐显示；往返：分散对齐被改为两端对齐，末行与单行短段落不再分散排列 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#euro-office) | 常用 | 部分 | 标点挤压未生效；句号未悬挂到行尾外；中西文、中文与数字之间未自动加空；往返：文档级标点压缩设置丢失；段落上关闭的行首行尾禁则、标点溢出与中西文自动加空设置丢失，按默认开启排版 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#euro-office) | 常用 | 部分 | 符号字体项目符号正确，但图片项目符号显示成普通圆点•；往返：图片项目符号丢失，变为圆点 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#euro-office) | 常用 | 部分 | 文字水印正确；图片水印未做冲蚀，按原图深色显示；往返：文字水印保留，图片水印的冲蚀效果丢失，按原图深色显示 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#euro-office) | 常用 | 部分 | 矩形文本框、三角形与浮动圆角矩形环绕正确；椭圆渐变为上浅下深（Word 为左浅右深），虚线箭头末端箭头偏大；往返：浮动圆角矩形的灰色阴影丢失 |
| [C12-05 批注、回复与已解决](https://quirekit.github.io/docx-bench/probes/C12-05/index.md#euro-office) | 常用 | 部分 | 界面：批注范围高亮/括号标示，但页面不显示批注框，内容、回复与已解决状态不可见（与 OnlyOffice 一致） |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#euro-office) | 常用 | 部分 | 界面：修订按作者区分颜色，格式修订以框标示；批注只显示范围高亮，页面无批注框（与 OnlyOffice 一致） |
| [C01-08 字符边框](https://quirekit.github.io/docx-bench/probes/C01-08/index.md#euro-office) | 一般 | 丢失 | 字符边框与红色双线边框均未显示；往返：字符边框与红色双线边框丢失 |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#euro-office) | 一般 | 丢失 | 阴影、空心、阴文、阳文均未显示，按普通文字绘制；往返：阴影、空心、阴文、阳文丢失，变为普通文字 |
| [C05-08 页面垂直对齐](https://quirekit.github.io/docx-bench/probes/C05-08/index.md#euro-office) | 一般 | 丢失 | 两页内容都顶端对齐，页面垂直居中与底端对齐未生效（按界面整页截图核对）；往返：页面垂直居中与底端对齐丢失，两页内容都顶端对齐 |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#euro-office) | 一般 | 丢失 | 纵横混排未生效，“12”“05”“AB”“2026”按普通横排文字显示；往返：纵横混排丢失，按普通横排文字导出 |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#euro-office) | 一般 | 丢失 | 双行合一未生效，四组均按单行普通文字显示且括号消失；往返：双行合一丢失，括号消失，变成单行普通文字 |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md#euro-office) | 一般 | 部分 | 域代码列字体替换；往返：文档变量丢失，DOCVARIABLE 只剩缓存结果 |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#euro-office) | 一般 | 部分 | 文本框内文字纵向排列但汉字字形横躺；整节竖排（p07）按横排显示；往返：文本框竖排保留，整节竖排（textDirection tbRl）丢失，变为横排 |
| [C16-02 中日韩与拉丁、阿拉伯混排](https://quirekit.github.io/docx-bench/probes/C16-02/index.md#euro-office) | 一般 | 部分 | 中英文之间自动加空未生效（“Word测试2026年版本v1.2”与关闭自动加空一行相同）；日文改用粗黑字形为字体替换；往返：“关闭自动加空”（autoSpaceDE/DN）丢失，该行中英文之间又加了空 |
| [C08-11 绘图画布](https://quirekit.github.io/docx-bench/probes/C08-11/index.md#euro-office) | 冷门 | 部分 | 画布内对象正确，画布浅灰底色与灰色边框未显示；往返：画布浅灰底色与灰色边框丢失 |

### 往返扣分项截图

*C01-09 着重号 · 往返 丢失 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p09.webp)

*C07-05 斜线表头 · 往返 丢失 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C07/reopen/export/p08.webp)

*C14-01 拼音指南 · 往返 丢失 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p01.webp)

*C01-03 下划线类型 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p03.webp)

*C02-01 对齐方式 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p01.webp)

*C02-09 中文版式 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p13.webp)

*C04-06 项目符号 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C04/reopen/export/p06.webp)

*C05-09 文字水印与图片水印 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p15.webp)

*C08-12 VML 旧式形状 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p12.webp)

*C12-05 批注、回复与已解决 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p05.webp)

*C12-06 多作者 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p06.webp)

*C01-08 字符边框 · 往返 丢失 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p08.webp)

*C01-12 文字效果 · 往返 丢失 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p12.webp)

*C05-08 页面垂直对齐 · 往返 丢失 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p13.webp)

*C14-03 纵横混排 · 往返 丢失 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p03.webp)

*C14-04 双行合一 · 往返 丢失 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p04.webp)

*C10-05 日期与文档属性域 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C10/reopen/export/p05.webp)

*C14-06 竖排文字 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p03.webp)

*C16-02 中日韩与拉丁、阿拉伯混排 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C16/reopen/export/p02.webp)

*C08-11 绘图画布 · 往返 部分 · 往返：Euro-Office 保存的文件在 Word 里重新打开，左为原文件*

- ![Word 原文件](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word 打开Euro-Office原样导出](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p11.webp)

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-euro-office/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-euro-office/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-euro-office/index.md)[MROffice](https://quirekit.github.io/docx-bench/compare/euro-office-vs-mroffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-euro-office/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/euro-office-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/euro-office-vs-genoffice/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-euro-office/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/euro-office-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/euro-office-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/euro-office-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/euro-office-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
