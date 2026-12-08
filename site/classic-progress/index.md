# QuireKit Classic 短板补齐进度

> HTML: https://quirekit.github.io/docx-bench/classic-progress/ · zh-CN: https://quirekit.github.io/docx-bench/classic-progress/index.md · en: https://quirekit.github.io/docx-bench/en/classic-progress/index.md

本轮测评在 QuireKit Classic 上发现了 46 处短板。我们正在逐项补齐，常用与一般功能优先，每修好一项就在这里打钩。

**37 / 46** 已在 QuireKit main 修复 · 更新于 2026-12-08 · 测试版本 main 0402ffd43f

打钩表示修复已进入 QuireKit 代码，不代表测评已经确认。本站的分数仍是测试版本的分数；已修复的项在下一轮测评中复测，通过后才计入。冷门功能按需排期。

## 显示：常用与一般功能 19 / 27

- 逗号式着重号未显示[C01-09 着重号](https://quirekit.github.io/docx-bench/probes/C01-09/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 二、四级编号后文字起点比 Word 靠左[C04-02 中文编号](https://quirekit.github.io/docx-bench/probes/C04-02/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 不等宽分栏的第二栏折行宽度不对[C05-04 分栏](https://quirekit.github.io/docx-bench/probes/C05-04/index.md#classic)常用已修复，待下一轮复测 · 2026-12-09
- 冲突边框没有按 Word 规则取胜，横条纹底纹显示为纯色[C07-09 边框冲突与单元格底纹](https://quirekit.github.io/docx-bench/probes/C07-09/index.md#classic)常用已修复，待下一轮复测 · 2026-12-08
- 图表第三系列颜色、坐标轴刻度间隔与 Word 不同[C09-01 柱形图与条形图](https://quirekit.github.io/docx-bench/probes/C09-01/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 饼图数据标签位置与 Word 不同[C09-03 饼图与圆环图](https://quirekit.github.io/docx-bench/probes/C09-03/index.md#classic)常用已修复，待下一轮复测 · 2026-12-07
- 段落格式修订没有修订竖线[C12-02 格式修订](https://quirekit.github.io/docx-bench/probes/C12-02/index.md#classic)常用已修复，待下一轮复测 · 2026-12-07
- 行内公式斜分式字号偏小[C13-01 行内公式](https://quirekit.github.io/docx-bench/probes/C13-01/index.md#classic)常用已修复，待下一轮复测 · 2026-12-07
- 嵌套分式字号与公式间距偏紧[C13-03 分式、根式、上下标](https://quirekit.github.io/docx-bench/probes/C13-03/index.md#classic)常用已修复，待下一轮复测 · 2026-12-08
- 空心、阴文、阳文文字效果[C01-12 文字效果](https://quirekit.github.io/docx-bench/probes/C01-12/index.md#classic)一般已修复，待下一轮复测 · 2026-12-09
- 首字下沉避让行数[C02-08 首字下沉与悬挂](https://quirekit.github.io/docx-bench/probes/C02-08/index.md#classic)一般已修复，待下一轮复测 · 2026-12-08
- 表格样式的首列与汇总行中文未加粗，标题行底色有细缝[C03-04 表格样式与条件格式](https://quirekit.github.io/docx-bench/probes/C03-04/index.md#classic)一般已修复，待下一轮复测 · 2026-12-07
- 浮动表格的定位与环绕[C07-08 浮动表格与文字环绕](https://quirekit.github.io/docx-bench/probes/C07-08/index.md#classic)一般已修复，待下一轮复测 · 2026-12-09
- 索引首条被拆开[C10-08 索引](https://quirekit.github.io/docx-bench/probes/C10-08/index.md#classic)一般已修复，待下一轮复测 · 2026-12-08
- 移动修订的显示与导出[C12-03 移动修订](https://quirekit.github.io/docx-bench/probes/C12-03/index.md#classic)一般已修复，待下一轮复测 · 2026-12-09
- 带圈字符[C14-02 带圈字符](https://quirekit.github.io/docx-bench/probes/C14-02/index.md#classic)一般已修复，待下一轮复测 · 2026-12-09
- 纵横混排[C14-03 纵横混排](https://quirekit.github.io/docx-bench/probes/C14-03/index.md#classic)一般已修复，待下一轮复测 · 2026-12-09
- 双行合一[C14-04 双行合一](https://quirekit.github.io/docx-bench/probes/C14-04/index.md#classic)一般已修复，待下一轮复测 · 2026-12-09
- 合并字符[C14-05 合并字符](https://quirekit.github.io/docx-bench/probes/C14-05/index.md#classic)一般已修复，待下一轮复测 · 2026-12-09
- 形状的渐变与图案填充、箭头阴影、双线边框[C08-05 预设形状与填充线条](https://quirekit.github.io/docx-bench/probes/C08-05/index.md#classic)常用待修
- VML 旧式形状[C08-12 VML 旧式形状](https://quirekit.github.io/docx-bench/probes/C08-12/index.md#classic)常用待修
- 修订颜色按类型而非按作者区分[C12-06 多作者](https://quirekit.github.io/docx-bench/probes/C12-06/index.md#classic)常用待修
- 内容控件里的合成加粗看起来不像加粗[C15-01 内容控件](https://quirekit.github.io/docx-bench/probes/C15-01/index.md#classic)常用待修
- 锚定在右栏的文本框所在段落首行留在左栏[C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#classic)一般待修
- 旋转图片越出单元格[C08-04 裁剪、旋转与翻转](https://quirekit.github.io/docx-bench/probes/C08-04/index.md#classic)一般待修
- 艺术字的填充、轮廓、阴影与变形[C08-10 艺术字](https://quirekit.github.io/docx-bench/probes/C08-10/index.md#classic)一般待修
- 竖排文字[C14-06 竖排文字](https://quirekit.github.io/docx-bench/probes/C14-06/index.md#classic)一般待修

## 显示：冷门功能 1 / 1

- 从右到左文字与混排顺序[C16-01 从右到左段落与表格](https://quirekit.github.io/docx-bench/probes/C16-01/index.md#classic)冷门已修复，待下一轮复测 · 2026-12-09

## 编辑：常用功能还不能在界面里改 12 / 13

- 文档级标点挤压没有设置入口[C02-09 中文版式](https://quirekit.github.io/docx-bench/probes/C02-09/index.md#classic)常用已修复，待下一轮复测 · 2026-12-07
- 样式设置里没有段前段后[C03-02 文档默认格式与正文样式](https://quirekit.github.io/docx-bench/probes/C03-02/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 清除格式会把段落样式重置为正文[C03-05 直接格式覆盖样式](https://quirekit.github.io/docx-bench/probes/C03-05/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 没有装订线设置[C05-02 页边距与装订线](https://quirekit.github.io/docx-bench/probes/C05-02/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 已有分节符改不了类型[C05-03 分节符类型](https://quirekit.github.io/docx-bench/probes/C05-03/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 页码格式与起始页码设置不生效[C06-04 页码格式与重新起始](https://quirekit.github.io/docx-bench/probes/C06-04/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 在页脚里用功能区会退出页脚，插不了页码[C06-05 第 X 页共 Y 页](https://quirekit.github.io/docx-bench/probes/C06-05/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 点不进页眉里的表格[C06-06 页眉中的图片、表格与浮动对象](https://quirekit.github.io/docx-bench/probes/C06-06/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 改页眉边框会退出页眉[C06-07 页眉边框线与距边界距离](https://quirekit.github.io/docx-bench/probes/C06-07/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 表格没有“根据内容调整”[C07-07 固定列宽与根据内容调整](https://quirekit.github.io/docx-bench/probes/C07-07/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 四周型、上下型图片拖动后弹回[C08-02 环绕方式](https://quirekit.github.io/docx-bench/probes/C08-02/index.md#classic)常用已修复，待下一轮复测 · 2026-12-06
- 文本框改“随文字移动”后导出出错[C08-03 定位基准](https://quirekit.github.io/docx-bench/probes/C08-03/index.md#classic)一般已修复，待下一轮复测 · 2026-12-06
- 字体列表缺黑体与 Arial[C01-01 中西文分设字体](https://quirekit.github.io/docx-bench/probes/C01-01/index.md#classic)常用待修

## 导出：界面里改了，导出没带全 5 / 5

- 字符位置提升没有带进导出[C01-05 上标与下标、位置提升降低](https://quirekit.github.io/docx-bench/probes/C01-05/index.md#classic)常用已修复，待下一轮复测 · 2026-12-08
- 字符间距紧缩没有带进导出[C01-06 字符间距与缩放](https://quirekit.github.io/docx-bench/probes/C01-06/index.md#classic)常用已修复，待下一轮复测 · 2026-12-07
- 悬挂缩进写到了相邻段落[C02-02 缩进](https://quirekit.github.io/docx-bench/probes/C02-02/index.md#classic)常用已修复，待下一轮复测 · 2026-12-08
- 行级居中残留，可能盖过表格右对齐[C07-10 表格对齐与缩进](https://quirekit.github.io/docx-bench/probes/C07-10/index.md#classic)常用已修复，待下一轮复测 · 2026-12-07
- 脚注与尾注文档编辑后的导出 Word 打不开[C11-01 脚注编号格式与每页重新编号](https://quirekit.github.io/docx-bench/probes/C11-01/index.md#classic)常用已修复，待下一轮复测 · 2026-12-07

---

本测评只代表 2026 年 12 月 5–6 日测试时各产品的版本。来源：QuireKit DOCX 兼容性测评（https://quirekit.github.io/docx-bench/），文字与数据按 CC BY 4.0 许可。
