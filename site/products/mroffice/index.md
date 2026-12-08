# MROffice 的 DOCX 兼容性测评结果

> HTML: https://quirekit.github.io/docx-bench/products/mroffice/ · zh-CN: https://quirekit.github.io/docx-bench/products/mroffice/index.md · en: https://quirekit.github.io/docx-bench/en/products/mroffice/index.md

同类 · 总分第 4 名

- **测试版本**: 0.1.10（2026-12-05 至 2026-12-06 测试）
- **测试入口**: mroffice.ai
- **DOCX 读写**: Tiptap/ProseMirror 编辑器 + 闭源 DOCX 组件
- **项目地址**: [https://github.com/XinaTian/MROffice](https://github.com/XinaTian/MROffice)

| # | 产品 | 总分 | 显示 | 编辑 | 往返 | 显示·常用 | 显示·一般 | 显示·冷门 | 版本 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [MROffice](https://quirekit.github.io/docx-bench/products/mroffice/index.md) | **78.8** | 70.4 | 78.8 | 100.0 | 74.6 | 59.3 | 83.3 | 0.1.10 |

往返已判定的项目全部保留（未改动的部分逐字节不变）；审阅类导出失败、中文特殊排版与文档级设置的编辑导出未含改动，这些项记待复核。显示上图片项目符号、链接文本框、SECTIONPAGES、尾注位置有错；编辑中改页眉页脚的“首页不同”、页码格式、插入页码后文档保存失败，判受损。

结果只代表测试时的版本。MROffice 之后的更新不在本次结果内；如认为某项判定有误，欢迎到 [GitHub Issues](https://github.com/quirekit/docx-bench/issues) 反馈。

## 显示扣分项（52 项未得满分，65 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C02-05 制表位](https://quirekit.github.io/docx-bench/probes/C02-05/index.md#mroffice) | 常用 | 错误 | 左、中、右与小数点对齐正确；点、短横线、中点三种前导符未显示，下划线前导符画在该行下方偏低位置 |
| [C04-06 项目符号](https://quirekit.github.io/docx-bench/probes/C04-06/index.md#mroffice) | 常用 | 错误 | Symbol 与 Wingdings 项目符号正确（方块偏小、偏灰）；第五级宋体●显示为小圆点；两个图片项目符号显示成普通圆点• |
| [C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#mroffice) | 常用 | 错误 | 奇数页分节符未插入空白页：第 3 节落在偶数第 6 页、第 4 节落在奇数第 7 页，整篇比 Word 少 1 页 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#mroffice) | 常用 | 错误 | 文字水印与图片水印在本节显示（文字水印偏小），但文字水印扩散到其他各节每一页，包括 C05-10 用空页眉截断的一页 |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#mroffice) | 常用 | 错误 | PAGE 与 NUMPAGES 正确（第 3/4 页 共 14 页），但 SECTIONPAGES 显示为 14，Word 为“本节共 2 页” |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#mroffice) | 常用 | 错误 | 浮动文本框位置正确，但两个链接文本框上下叠放而非左右并排，第二框文字溢出边框压住下方段落；无边框文本框跑到说明文字下方；框内首段加粗未显示 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#mroffice) | 常用 | 错误 | 每页重新编号生效，但脚注编号显示为阿拉伯数字 1、2、3，未用带圈数字，脚注文字字号大于 Word；原样导出与原文件逐字节相同，【已编辑】只出现在首行标题末尾，其余未改 |
| [C11-02 跨页续排的长脚注](https://quirekit.github.io/docx-bench/probes/C11-02/index.md#mroffice) | 常用 | 错误 | 长脚注跨页续排生效，但正文末行“长脚注的引用位于本段¹，其后强制分页”被脚注区压住、只露出上半截；缺“（转下页）”，续接分隔线为通栏长线（Word 为短线） |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#mroffice) | 常用 | 错误 | 节末尾注 i、ii 未出现在本节末尾（p06 无尾注），与 iii 一起排到全文末尾 |
| [C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#mroffice) | 常用 | 偏差 | 标点挤压、行首行尾禁则、中西文自动加空正确；关闭“允许标点溢出边界”与关闭“按中文习惯控制首尾字符”两段仍按默认排，句号留在首行行尾 |
| [C02-10 大纲级别](https://quirekit.github.io/docx-bench/probes/C02-10/index.md#mroffice) | 常用 | 偏差 | 大纲级别段落缩进正确，但段落中文未显示加粗（仅数字加粗）；导航窗格层级无法从页面核对 |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md#mroffice) | 常用 | 偏差 | 继承与覆盖基本正确（颜色、字号、1.5 倍行距、层级 3 不加粗与倾斜）；层级 2 与标题 1、派生标题的中文未显示加粗（仅数字加粗）；字体替换：楷体回退为黑体类；编辑导出“【已编辑】”只出现在本探针标题末尾 |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#mroffice) | 常用 | 偏差 | 直接格式覆盖、居中与绿色正确；“保留样式格式”与“段落样式加粗＋直接加粗”中文未显示加粗；字体替换：楷体回退为黑体类 |
| [C04-03 标题编号与标题样式关联](https://quirekit.github.io/docx-bench/probes/C04-03/index.md#mroffice) | 常用 | 偏差 | “第1章 / 1.1”随标题样式生成，正文段不参与编号；编号中“第”“章”中文未加粗 |
| [C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#mroffice) | 常用 | 偏差 | 两栏、不等宽三栏栏宽与分栏符正确，但两组分栏的栏间分隔线均未显示 |
| [C05-05 文档网格](https://quirekit.github.io/docx-bench/probes/C05-05/index.md#mroffice) | 常用 | 偏差 | 每行 28 字字符网格正确，但行网格未生效，行距约为 Word 的一半，每页远不止 22 行 |
| [C07-06 单元格边距、垂直对齐与文字方向](https://quirekit.github.io/docx-bench/probes/C07-06/index.md#mroffice) | 常用 | 偏差 | 边距、垂直对齐与旋转 90°/270° 生效，但“竖排文字”单元格按横排显示，“旋转 90 度”折成两列 |
| [C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#mroffice) | 常用 | 偏差 | 红色双线胜出、横条纹与图案底纹正确，但“四边无边框”单元格与相邻格共用的上边线和左边线被一并去掉（Word 保留相邻格的线） |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#mroffice) | 常用 | 偏差 | 四周型、上下型、衬于文字下方、浮于文字上方正确，但紧密型与穿越型按矩形外框绕排、不贴合圆形轮廓，紧密型段末行被下方圆形的绕排区挤到右侧；“【…型】”加粗未显示 |
| [C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#mroffice) | 常用 | 偏差 | VML 形状均显示，但矩形文本框被排到椭圆与三角形下方另起一行，浮动圆角矩形显示为直角 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#mroffice) | 常用 | 偏差 | 扇区、起始角与圆环内孔正确，但饼图与圆环图都缺少“类别：百分比”数据标签 |
| [C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#mroffice) | 常用 | 偏差 | 12-07 补测 pages：格式修订以紫色底纹与下划线标出，段落居中与首行缩进生效；“这几个字改为加粗”未显示加粗；导出需登录，往返待补跑 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#mroffice) | 常用 | 偏差 | 12-07 补测 pages：四位作者的修订都显示，但颜色按类型而非按作者区分；“实施日期另行通知”加粗未显示，只有格式修订标记；导出需登录，往返待补跑 |
| [C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#mroffice) | 常用 | 偏差 | 行内分式、根式、下标与基线对齐正确；斜分式 3/8 字号明显小于 Word；原样导出与原文件逐字节相同，【已编辑】只出现在首行标题末尾 |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#mroffice) | 常用 | 偏差 | 结构正确，但分子中的嵌套分式 1/2 缩成脚本字号（Word 接近正文字号） |
| [C13-04 矩阵与分段函数](https://quirekit.github.io/docx-bench/probes/C13-04/index.md#mroffice) | 常用 | 偏差 | 方括号矩阵正确；分段函数两列之间插入了明显空隙（Word 为“x,x ≥ 0”紧排） |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#mroffice) | 常用 | 偏差 | 五种控件内容都在；格式文本中的“可含加粗”未显示加粗，复选框画成带色小图标而非 ☒/☐ 字符；原样导出与原文件逐字节相同，【已编辑】只出现在首行标题末尾 |
| [C05-07 行号](https://quirekit.github.io/docx-bench/probes/C05-07/index.md#mroffice) | 一般 | 缺失 | 行号未显示 |
| [C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#mroffice) | 一般 | 错误 | 相对页面、页边距、段落定位正确，但相对栏与相对字符的两个文本框不让开正文，直接压在文字上（Word 为四周环绕） |
| [C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#mroffice) | 一般 | 错误 | 裁剪、水平与垂直翻转正确，但“旋转 90° 并水平翻转”按先旋转后翻转处理，四角颜色与 Word 不同；旋转 30° 的图片按外接框撑高单元格 |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/probes/C08-09/index.md#mroffice) | 一般 | 缺失 | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#mroffice) | 一般 | 错误 | 渐变填充未显示（第一行为深灰色），拱形与波形变形生效但叠有一层模糊的未变形重影，三行均靠左而非居中 |
| [C11-04 脚注分隔线与续接分隔线](https://quirekit.github.io/docx-bench/probes/C11-04/index.md#mroffice) | 一般 | 错误 | 第 4 条脚注跨页续排生效，但正文末行“较长脚注的引用⁴，其后强制分页”被脚注区压住只露上半截；缺“（转下页）”，续接分隔线为通栏长线（Word 为短线） |
| [C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#mroffice) | 一般 | 错误 | 带圈字符组合错误：“①②㊊”合并成一个大圈“12甲”，“③㊝”合并为“3优”，圈号尺寸与位置均与 Word 不同；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#mroffice) | 一般 | 缺失 | 纵横混排的“12”“05”“AB”“2026”按普通横排显示，未旋转；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#mroffice) | 一般 | 错误 | 双行合一的两行文字被叠印在同一行内无法辨认，括号按正文字号单行显示；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#mroffice) | 一般 | 缺失 | 合并字符内容未显示（“示例单位”“合并字符示例”消失）；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#mroffice) | 一般 | 错误 | 文本框竖排生效但文字列贴在框左侧（Word 靠右）；整节竖排（p07）按横排显示；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#mroffice) | 一般 | 偏差 | 阴影生效；空心仅西文为空心、中文为灰色实心；阴文与阳文画成与阴影相同的投影效果 |
| [C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#mroffice) | 一般 | 偏差 | 首字下沉与悬挂均生效，但下沉字与悬挂字偏大、上移压住上方说明文字 |
| [C03-03 字符样式与链接样式](https://quirekit.github.io/docx-bench/probes/C03-03/index.md#mroffice) | 一般 | 偏差 | 字符样式红色、下划线与字号正确，但“强调字符样式”“基于强调字符再加下划线”与“大号加粗”中文未显示加粗 |
| [C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#mroffice) | 一般 | 偏差 | 标题行、汇总行、镶边行列、首列条件格式生效，但标题行与首列中文未加粗，表 2 末列未显示倾斜，单元格间多出白色竖线 |
| [C04-07 编号后的制表符与空格](https://quirekit.github.io/docx-bench/probes/C04-07/index.md#mroffice) | 一般 | 偏差 | 单独设置 42 磅制表位的一组首行文字落在 63 磅（忽略自定义制表位）；默认制表符、空格与无分隔字符三组正确 |
| [C05-06 页面边框](https://quirekit.github.io/docx-bench/probes/C05-06/index.md#mroffice) | 一般 | 偏差 | 边框位置与颜色正确，但双线画成两条等粗细线，未区分外粗内细与外细内粗 |
| [C08-07 组合对象](https://quirekit.github.io/docx-bench/probes/C08-07/index.md#mroffice) | 一般 | 偏差 | 组合与嵌套组合完整，但嵌入组合未居中而靠左，浮动副本排在锚定段文字下方（Word 在上方） |
| [C10-05 日期与文档属性域](https://quirekit.github.io/docx-bench/probes/C10-05/index.md#mroffice) | 一般 | 偏差 | 日期时间格式与文档属性、DOCVARIABLE 正确，但 FILENAME 缺少扩展名（显示“C10-域与引用”，Word 为“C10-域与引用.docx”）；表头加粗未显示 |
| [C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#mroffice) | 一般 | 偏差 | 索引条目、排序、二级缩进与右对齐页码正确，但缺少点状前导符 |
| [C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#mroffice) | 一般 | 偏差 | 12-07 补测 pages：丙段新旧位置都有标记，但按普通插入/删除样式显示（青绿下划线、红色删除线），不是 Word 的绿色双线移动样式；导出需登录，往返待补跑 |
| [C15-02 重复节内容控件](https://quirekit.github.io/docx-bench/probes/C15-02/index.md#mroffice) | 一般 | 偏差 | 重复节表格内容正确，但表头“姓名/职责”加粗未显示 |
| [C15-03 旧式窗体域](https://quirekit.github.io/docx-bench/probes/C15-03/index.md#mroffice) | 一般 | 偏差 | 文字型、下拉型结果正确；复选框型窗体域 ☒/☐ 明显小于 Word |
| [C17-04 主题](https://quirekit.github.io/docx-bench/probes/C17-04/index.md#mroffice) | 一般 | 偏差 | 主题强调色、超链接色与拉丁主题字体（Georgia/Verdana）正确，但东亚主题字体未生效：标题与正文中文未用黑体/楷体，强调色行中文未加粗；12-07 补测：文件为只读强制保护，产品拒绝输入，与 Word 行为一致，编辑导出无从判定，往返-编辑改记待复核 |
| [C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#mroffice) | 冷门 | 偏差 | RTL 段落方向、句号位置、阿拉伯文中数字与英文顺序及表格列序均正确；表格单元格“1 第一列”显示为“第一列 1”（单元格段落未按 RTL 排）；原样导出与原文件逐字节相同，【已编辑】只出现在首行标题末尾 |

### 显示扣分项截图

*C02-05 制表位 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C02/p05.webp)

*C04-06 项目符号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)

*C05-03 分节符类型 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C05/p06.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C05/p07.webp)

*C05-09 文字水印与图片水印 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)
- ![MROffice p15](https://quirekit.github.io/docx-bench/img/mroffice/C05/p15.webp)

*C06-05 第 X 页共 Y 页 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C06/p12.webp)

*C08-08 文本框与链接文本框 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C08/p08.webp)

*C11-01 脚注编号格式与每页重新编号 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C11/p01.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C11/p02.webp)

*C11-02 跨页续排的长脚注 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C11/p04.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C11/p05.webp)

*C11-03 尾注位置 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C11/p09.webp)

*C02-09 中文版式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C02/p13.webp)

*C02-10 大纲级别 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)

*C03-01 样式继承链 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)

*C03-05 直接格式覆盖样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)

*C04-03 标题编号与标题样式关联 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)

*C05-04 分栏 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C05/p08.webp)

*C05-05 文档网格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)

*C07-06 单元格边距、垂直对齐与文字方向 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)

*C07-09 边框冲突与单元格底纹 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C07/p12.webp)

*C08-02 环绕方式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C08/p02.webp)

*C08-12 VML 旧式形状 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C08/p12.webp)

*C09-03 饼图与圆环图 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C09/p03.webp)

*C12-02 格式修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C12/p02.webp)

*C12-06 多作者 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C12/p06.webp)

*C13-01 行内公式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C13/p01.webp)

*C13-03 分式、根式、上下标 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)

*C13-04 矩阵与分段函数 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)

*C15-01 内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C15/p01.webp)

*C05-07 行号 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C05/p11.webp)

*C08-03 定位基准 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C08/p03.webp)

*C08-04 裁剪、旋转与翻转 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C08/p04.webp)

*C08-09 SmartArt · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C08/p09.webp)

*C08-10 艺术字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C08/p10.webp)

*C11-04 脚注分隔线与续接分隔线 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C11/p07.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C11/p08.webp)

*C14-02 带圈字符 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C14/p02.webp)

*C14-03 纵横混排 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C14/p03.webp)

*C14-04 双行合一 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C14/p04.webp)

*C14-05 合并字符 · 显示 缺失*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C14/p05.webp)

*C14-06 竖排文字 · 显示 错误*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C14/p06.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C14/p07.webp)

*C01-12 文字效果 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C01/p12.webp)

*C02-08 首字下沉与悬挂 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C02/p12.webp)

*C03-03 字符样式与链接样式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C03/p03.webp)

*C03-04 表格样式与条件格式 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C03/p04.webp)

*C04-07 编号后的制表符与空格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)

*C05-06 页面边框 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C05/p10.webp)

*C08-07 组合对象 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C08/p07.webp)

*C10-05 日期与文档属性域 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)

*C10-08 索引 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C10/p08.webp)

*C12-03 移动修订 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C12/p03.webp)

*C15-02 重复节内容控件 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C15/p02.webp)

*C15-03 旧式窗体域 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C15/p03.webp)

*C17-04 主题 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C17/p04.webp)

*C16-01 从右到左段落与表格 · 显示 偏差*

- ![Word 参考](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)

## 编辑扣分项（26 项未得满分，48 项满分）

| 探针 | 层级 | 判定 | 原因 |
| --- | --- | --- | --- |
| [C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#mroffice) | 常用 | 受损 | Ctrl+Space 无反应；开始 → 清除格式把直接格式连同“标题 1”段落样式一起清掉（导出 pStyle 消失），从样式库重新套用标题 1 得到的是内置外观的直接格式 |
| [C04-05 正规形式编号](https://quirekit.github.io/docx-bench/probes/C04-05/index.md#mroffice) | 常用 | 仅保留 | 定义新的多级列表对话框（逐级查看 1–3 级）、列表样式对话框和右键菜单里都没有“正规形式编号”选项，原样导出 isLgl；导出核对：第二级仍为正规形式（isLgl） |
| [C06-01 首页不同](https://quirekit.github.io/docx-bench/probes/C06-01/index.md#mroffice) | 常用 | 受损 | 双击页眉在行尾输入文字、页眉和页脚 → 取消“首页不同”后首页改显示非首页页眉，界面效果正确；但此后文档保存失败（sectionStoryGraph is not a valid closed section story graph），无法导出；只改页眉文字时可正常导出 |
| [C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#mroffice) | 常用 | 受损 | 在第一节页脚用页眉和页脚 → 页码 → 设置页码格式…把编号格式从 I, II, III 改为 1, 2, 3、起始编号设为 5，对话框可完成；但改完后文档保存失败（sectionStoryGraph 无效），单独做这一项也无法导出 |
| [C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#mroffice) | 常用 | 受损 | 在页脚回车输入“第 ”，页码 → 插入页码、页码 → 总页数，页面显示“第 9页 共 14页”；但随后保存报“保存冲突 / Collaboration state must be reconciled”，单独做这一项也无法导出 |
| [C01-02 字号与中文字号名](https://quirekit.github.io/docx-bench/probes/C01-02/index.md#mroffice) | 常用 | 部分 | 字号框与字体对话框的字号列表都没有“小四”等中文字号名，输入“小四”无效，只能输入 12；再输入 20 生效，导出为 20 磅 |
| [C03-01 样式继承链](https://quirekit.github.io/docx-bench/probes/C03-01/index.md#mroffice) | 常用 | 部分 | 样式窗格“在文档中”页修改“继承层级 2”：样式基准灰显且错误显示为正文，单一字体框把 CSS 字体串写进 rFonts，层级 3 看不出变化，修改后弹出“文件问题”提示 |
| [C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md#mroffice) | 常用 | 部分 | 样式窗格“全部”页修改 Normal 把字号改为 12 磅生效（导出 sz 24），但修改对话框里段前段后与“段落…”按钮灰显，提示 DOCX 样式图保真保留，无法改正文样式的段落间距；导出核对：正文样式字号 21→24，段后 无→无；示例段实际字号 24，段后 None（只改了一项） |
| [C04-01 多级列表](https://quirekit.github.io/docx-bench/probes/C04-01/index.md#mroffice) | 常用 | 部分 | 在二级条目行尾回车输入新条目、按 Tab 降为三级，页面显示 1.1.1 且后续编号顺延；但导出把新条目及其后的条目移到新的 numId 15 与单独的抽象编号，Word 中编号可能断开重排 |
| [C05-09 文字水印与图片水印](https://quirekit.github.io/docx-bench/probes/C05-09/index.md#mroffice) | 常用 | 部分 | 设计 → 水印对话框可把文字水印改为“机密文件”，但它是文档级设置，导出时所有页眉都写入了该文字水印，图片水印页也被叠加文字；图片水印在页眉模式下单击、双击、右键都选不中，无法编辑；导出核对：文字水印 ['内部资料']→['机密文件']；图片页仍有图片水印，且被叠加了文字水印 |
| [C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#mroffice) | 常用 | 部分 | 页眉表格单元格可改为“公开（已改）”并导出；页眉图片渲染为段末不可拖动的部件，单击只出现缩放手柄，拖动和剪切都不能移动 |
| [C07-05 斜线表头](https://quirekit.github.io/docx-bench/probes/C07-05/index.md#mroffice) | 常用 | 部分 | 斜线表头单元格的文字可直接修改；表格边框菜单和边框/底纹对话框里的“斜下框线”只会再画一次斜线（导出 tl2br 变为 1.5 磅），没有单独去掉斜线的入口，只能对该格先“无框线”再“外侧框线”，导出 tl2br 为 nil，但四边框线粗细随之改为 1.5 磅 |
| [C07-11 不规则表格](https://quirekit.github.io/docx-bench/probes/C07-11/index.md#mroffice) | 常用 | 部分 | 表格布局 → 插入 → 在右侧插入列可用，但不规则行的跨列被改宽（3-2、4-1 跨 3 列，5-2 跨 4 列）；删除单元格对话框提示“表格中有合并的单元格，无法移动单元格”，右侧左移和下方上移都不可选，只能删整行或整列，无法删除单个单元格；导出核对：网格列数 6→7；消失的单元格 无；已体现 插入一列，缺 删除一个单元格 |
| [C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#mroffice) | 常用 | 部分 | 选中四周型图片后图片 → 自动换行改为上下型并拖动图片，正文随之重排；但切换环绕后图片跳离原位置，导出的垂直偏移（约 3.5 厘米）与实际拖动距离不符 |
| [C08-08 文本框与链接文本框](https://quirekit.github.io/docx-bench/probes/C08-08/index.md#mroffice) | 常用 | 部分 | 选中文本框边框后形状轮廓改为红色，导出 ln 为 FF0000；单独探索时单击框内文字可进入文本框输入，但完整运行中四次单击框内文字，光标都落到了环绕的正文里（一次文字被输入到正文），框内输入不稳定，导出未得到框内新增文字；导出核对：文本框 4→4 个；文字变化 0 处，边框变化 1 处 |
| [C09-02 折线图与组合图](https://quirekit.github.io/docx-bench/probes/C09-02/index.md#mroffice) | 常用 | 部分 | 格式 → 格式窗格 → 填充与线条可把“访问量”系列线条改为红色，导出 ln 为 FF0000；同一窗格把数据标记类型从圆形改为菱形后，导出仍为 circle，标记修改未生效；导出核对：改色的折线 ['访问量']，改标记的折线 无 |
| [C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#mroffice) | 常用 | 部分 | 编辑数据把饼图第一扇区 42 改为 60，添加图表元素 → 数据标签 → 数据点外侧末端改了标签位置，导出值为 60、dLblPos outEnd；选位置后标签内容由“类别：百分比”变为数值（showVal=1）；导出核对：值变化的系列 ['占比']，数据标签变化的系列 无 |
| [C10-02 题注](https://quirekit.github.io/docx-bench/probes/C10-02/index.md#mroffice) | 常用 | 部分 | 引用 → 插入题注可在表格上方插入“表”题注，后面的题注随之顺延（原表 2-3 变为表 2-4）；但对话框里“包含章节号”不可勾选（提示先启用标题编号），新题注只能是“表 3 新增表”，导出为 SEQ 表 \* Arabic，不带章节号 |
| [C10-03 交叉引用](https://quirekit.github.io/docx-bench/probes/C10-03/index.md#mroffice) | 常用 | 部分 | 引用 → 插入交叉引用可插入“标题文字”引用，导出为 REF 书签 \h；把被引标题改为“范围调整”后，新引用在页面上随之更新，但导出时结果仍是旧文字“范围”，原有 REF 域全选后按 F9 也没有更新 |
| [C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#mroffice) | 常用 | 部分 | 拖选到“第二处引用”后用引用 → 插入脚注，页面上新脚注编号为 2、后续顺延；脚注和尾注设置把编号格式改为 a, b, c 并保持每页重新编号，导出 numFmt lowerLetter 正确；但导出里新脚注的引用指向空脚注（id 13），文字落在没有引用的 id 14，且格式列表没有原文的带圈数字；导出核对：脚注引用 5→6（有空脚注）；编号格式 decimalEnclosedCircleChinese→lowerLetter；新脚注为空 |
| [C11-03 尾注位置](https://quirekit.github.io/docx-bench/probes/C11-03/index.md#mroffice) | 常用 | 部分 | 引用 → 插入尾注能在正文插入新的尾注引用，但光标不进入尾注区，随后输入的文字落在正文里，导出的新尾注内容为空；脚注和尾注设置对话框可把尾注位置在“节的结尾/文档结尾”之间切换，改为文档结尾后导出 endnotePr pos 为 docEnd；导出核对：尾注引用 2→3（有空尾注）；位置 sectEnd→docEnd；位置不是节末；新尾注为空 |
| [C12-01 插入与删除修订](https://quirekit.github.io/docx-bench/probes/C12-01/index.md#mroffice) | 常用 | 部分 | 审阅选项卡：光标放进插入的“周四”点接受当前更改，放进删除的“两天”点拒绝当前更改，两处修订标记消失、文字按预期保留，其余修订不受影响；导出核对：已接受的插入 ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落']，已拒绝（恢复）的删除 ['两天']；剩余修订 0 处；导出里再没有任何修订标记，其余修订被一并接受或丢失 |
| [C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#mroffice) | 常用 | 部分 | 审阅 → 显示标记 → 特定审阅者可只勾选“审阅者甲”，再用“接受”下拉 → 接受所有显示的更改，甲的正文插入删除（含整段插入/删除）被接受，乙、丙的修订保留；但甲的表格整行插入未被接受，导出该行 trPr 中仍有审阅者甲的 w:ins |
| [C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#mroffice) | 常用 | 部分 | 分子 x+1 可直接改为 x+2；根式不能就地加次数，只能用 公式 → 结构 → 根式 → n 次根 模板替换后重新输入 3 和 x+y，导出 m:deg 为 3 |
| [C14-01 拼音指南](https://quirekit.github.io/docx-bench/probes/C14-01/index.md#mroffice) | 常用 | 部分 | 页面视图下该文件停在“草稿预览”无法编辑，要绕到 Web 版式；切过去后单击“长”的拼音 → 开始 → 拼音指南，把拼音改为 cháng、字号由 5 改为 8 磅，界面即时更新；导出 w:rt 为 cháng、hps=16，其余拼音不变 |
| [C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#mroffice) | 常用 | 部分 | 纯文本控件末尾输入、下拉列表选“选项三”、组合框选“北区”、日期控件改为 3 月 20 日、单击勾选未选复选框，显示均生效，导出前四项 sdt 值正确；但勾选后的复选框导出 w14:checked=1 而 sdtContent 为空，☒ 被写到控件外成为普通文字；导出核对：已体现 3/4：文字、下拉项、日期；导出缺陷：checkbox 内容为空 |

### 编辑扣分项截图

*C03-05 直接格式覆盖样式 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)

*C04-05 正规形式编号 · 编辑 仅保留：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-after.webp)

*C06-01 首页不同 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)

*C06-04 页码格式与重新起始 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-after.webp)

*C06-05 第 X 页共 Y 页 · 编辑 受损：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-after.webp)

*C01-02 字号与中文字号名 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-after.webp)

*C03-01 样式继承链 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)

*C03-02 文档默认格式与正文样式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-after.webp)

*C04-01 多级列表 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)

*C05-09 文字水印与图片水印 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-after.webp)

*C06-06 页眉中的图片、表格与浮动对象 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-06-after.webp)

*C07-05 斜线表头 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-after.webp)

*C07-11 不规则表格 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-after.webp)

*C08-02 环绕方式 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-after.webp)

*C08-08 文本框与链接文本框 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-after.webp)

*C09-02 折线图与组合图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-after.webp)

*C09-03 饼图与圆环图 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-after.webp)

*C10-02 题注 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-after.webp)

*C10-03 交叉引用 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-after.webp)

*C11-01 脚注编号格式与每页重新编号 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-after.webp)

*C11-03 尾注位置 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)

*C12-01 插入与删除修订 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)

*C12-06 多作者 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-after.webp)

*C13-03 分式、根式、上下标 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)

*C14-01 拼音指南 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-after.webp)

*C15-01 内容控件 · 编辑 部分：编辑前 / 编辑后*

- ![编辑前](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-before.webp)
- ![编辑后](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-after.webp)

## 往返扣分项（0 项未得满分，112 项满分）

没有扣分项。

## 与其他产品逐项对比

[WPS 桌面版](https://quirekit.github.io/docx-bench/compare/wps-vs-mroffice/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/compare/classic-vs-mroffice/index.md)[WPS 网页版](https://quirekit.github.io/docx-bench/compare/kdocs-vs-mroffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/compare/libreoffice-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/compare/mroffice-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/compare/mroffice-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/compare/euro-office-vs-mroffice/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/compare/onlyoffice-vs-mroffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/compare/mroffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/compare/mroffice-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/compare/mroffice-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/compare/mroffice-vs-jitword/index.md)

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
