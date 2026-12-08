# LibreOffice: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/libreoffice/ · zh-CN: https://quirekit.github.io/docx-bench/products/libreoffice/index.md · en: https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md

Benchmark · ranked #5 by total score

- **Version tested**: 26.8.3 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: macOS local app
- **DOCX read/write**: Import/export filters
- **Project**: [https://www.libreoffice.org/](https://www.libreoffice.org/)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) | **78.6** | 73.9 | 86.3 | 78.7 | 75.0 | 70.9 | 83.3 | 26.8.3 |

the most complete set of editing entry points (61 of 73 common probes editable). On display, captions and cross-references show "Error: Reference source not found", footnotes do not restart numbering per page, and Asian typography (punctuation compression, line-breaking rule switches) has no effect; round trip has 9 Lost and 33 Partial items.

Results reflect only the version tested. Later updates to LibreOffice are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (46 below full marks, 72 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#libreoffice) | Common | Wrong | Punctuation compression does not take effect; the two paragraphs with "Allow punctuation to overflow the margin" off and "Control first and last characters per Chinese convention" off are still laid out by default; the paragraph with auto adjustment off still gets spaces; after the round trip these three paragraph settings are lost |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#libreoffice) | Common | Wrong | 奇数页、偶数页分节符未按奇偶页处理：第 3 节落在偶数页、第 4 节落在奇数页（界面与 Word 界面同为三页，Word 界面隐藏空白页，判定依据为节所在页的奇偶）；往返后由 Word 重新排出空白页，但段末行被分散对齐、全文带行号 |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#libreoffice) | Common | Missing | Neither diagonal header is shown; after export the diagonal lines are also lost in Word |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#libreoffice) | Common | Wrong | The caption chapter number is displayed as “Error: Reference source not found”; after the round trip Word shows “错误!文档中没有指定样式的文字” |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#libreoffice) | Common | Wrong | Cross-references to figure and table captions show Error: Reference source not found; still error text after the round trip. |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#libreoffice) | Common | Wrong | Page 2 is not renumbered and shows ④⑤; after the round trip the footnotes follow the body text in mid-page, and page 2 still shows ④⑤ |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#libreoffice) | Common | Wrong | The alignment mark "&" in the piecewise function is shown as a literal character; after the round trip the alignment is lost and becomes left-aligned |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#libreoffice) | Common | Wrong | Phonetic guides show only scattered letters (such as n, ng, è); most phonetic characters are missing; after the round trip the phonetic text is likewise incomplete |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#libreoffice) | Common | Deviation | Dot-type emphasis marks are drawn above the characters (Word: below) |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#libreoffice) | Common | Deviation | 缩进与层级正确；界面中大纲段落只有数字加粗，“大纲”“级：总体说明”等中文未加粗（Word 整行加粗）；导航窗格层级无法从界面截图核对 |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#libreoffice) | Common | Deviation | “切换属性示例”按切换属性显示为不加粗，与 Word 一致；但“标题 1＋直接格式”与“保留样式格式”中文未显示加粗；字体替换 |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#libreoffice) | Common | Deviation | Number format is correct, but an extra tab gap of about 20 pt follows level-1 “一、”, and “总则” and “职责” shift clearly to the right |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#libreoffice) | Common | Deviation | Display: the level-5 SimSun (宋体) ● bullet becomes a small dot, and the picture symbol is slightly larger; round trip: the picture bullet is enlarged about twofold and its line spacing grows |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#libreoffice) | Common | Deviation | Column width and column break are correct, but the spread line numbers overlap the text between the two columns, and an extra line between is drawn before the empty third column |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#libreoffice) | Common | Deviation | Chinese characters are laid out on the 28-characters / 22-lines grid, but Latin text and digits do not fall into the character grid ("28字" and "22行" are squeezed together); there are also spread line numbers |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#libreoffice) | Common | Deviation | “旋转 90 度”中文字符直立堆叠而非侧躺，数字“90”方向颠倒；往返后“竖排文字”变为整体旋转 |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#libreoffice) | Common | Deviation | Border conflicts are correct, and the horizontal stripe shading is shown as solid color |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#libreoffice) | Common | Deviation | The star's double-line border displays as a thick single line; after the round trip the star border likewise becomes a thick single line |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#libreoffice) | Common | Deviation | 界面中浮动、链接与无边框文本框位置和续排正确，但浮动文本框内第一段“浮动文本框”未加粗；导出后 Word 中链接断开，第二个框为空 |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#libreoffice) | Common | Deviation | The floating rounded rectangle shifts right and its shadow is missing, and body text also wraps around its right side; after the round trip the rectangular text box moves to the right and the shadow is lost |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#libreoffice) | Common | Deviation | 饼图“产品丁：14%”标签放到扇区外上方（Word 在扇区内），其余扇区标签在扇区内换行显示；字体替换 |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#libreoffice) | Common | Deviation | Continuation across pages takes effect, but the “(continued on next page)” is missing; the numbers are circled numerals and continue from the previous section (⑥⑦) instead of Arabic numerals restarting each section; after the round trip the numbering is wrong in the same way and the notice is lost |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#libreoffice) | Common | Deviation | 界面：格式修订以绿色加粗标示整段，原有红色斜体外观被覆盖 |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#libreoffice) | Common | Deviation | The inline fraction is not shrunk and enlarges the line spacing, and the skewed fraction is shown as a stacked fraction; after the round trip the skewed fraction becomes a stacked fraction |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md#libreoffice) | Common | Deviation | The fraction in equation (2) is enlarged to display size, and the row height of the number and equation changes |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#libreoffice) | Common | Deviation | In the superscript of e, the minus sign moves into the numerator (-t/τ); after the round trip it is likewise changed to -t/τ, and the spacing of x+1 changes |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#libreoffice) | Common | Deviation | The integral limits were changed to above/below placement, and the n(n+1) parentheses are displayed abnormally; after the round trip lim becomes italic and the double integral shrinks to inline size |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#libreoffice) | Common | Deviation | 五种控件内容都在，复选框 ☒/☐ 正确（字符略小）；但格式文本中的“可含加粗”在界面中未显示加粗；控件灰色底纹为编辑器字段标记，不计 |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#libreoffice) | Ordinary | Wrong | 界面中首字悬挂仍显示成正文内下沉（未伸入左页边距，首字带灰色域底纹属界面标记）；往返后首字下沉与悬挂都变成段首大字 |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#libreoffice) | Ordinary | Wrong | Line numbers in this section are correct, but they spread to every page of the document and also count the empty header line; after the round trip every section of the document has line numbers in Word |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#libreoffice) | Ordinary | Missing | The content of both pages is top-aligned and the vertical alignment does not take effect; after the round trip, centering and bottom alignment are restored in Word |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#libreoffice) | Ordinary | Wrong | The column frame is misplaced and overlaps the paragraph frame, and the text inside the character frame is not displayed; after the round trip the column frame is misplaced |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#libreoffice) | Ordinary | Missing | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#libreoffice) | Ordinary | Wrong | 界面：第一行渐变缺失为纯红；拱形字弧度很小并紧贴第一行；波形字被放大、几乎无波形；往返后拱形与波形形状改变 |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#libreoffice) | Ordinary | Missing | The enclosed characters are not shown; the enclosed characters are lost after the round trip. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#libreoffice) | Ordinary | Missing | The content of the combined characters is not shown; the content is lost after the round trip. |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#libreoffice) | Ordinary | Deviation | Shadow and outline are correct; engrave and emboss are drawn as a light gray relief, unlike Word’s dark offset effect |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md#libreoffice) | Ordinary | Deviation | “强调字符样式”与“基于强调字符再加下划线”中文未显示加粗，颜色与下划线正确；链接样式“标题 2”加粗与字号正确 |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#libreoffice) | Ordinary | Deviation | 标题行、汇总行、镶边行列、首列与末列着色和倾斜正确，但标题行、首列与汇总行中文未加粗（数字加粗正常） |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#libreoffice) | Ordinary | Deviation | Direction is correct; the row height is stretched by the rotated bounding box, so the table layout differs from Word; the same change after the round trip |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#libreoffice) | Ordinary | Deviation | The separator and continuation are correct, missing "（转下页）", and the numbering is circled ⑦–⑩; after the round trip the numbering is wrong in the same way and the notice is lost |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md#libreoffice) | Ordinary | Deviation | 重复节表格三行成员正确，但表头“姓名/职责”在界面中未显示加粗；行高略紧 |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#libreoffice) | Ordinary | Deviation | The "关闭自动加空" line still has spacing; after the round trip the line is also spaced |
| [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md#libreoffice) | Ordinary | Deviation | The keyword separator is shown as a comma; the export loses the category property, the keyword separator changes, and the custom "页数上限" changes from an integer to a floating-point number |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md#libreoffice) | Ordinary | Deviation | 主题色与 Georgia/Verdana、中文黑体/楷体主题字体正确，但强调色行中文未加粗；往返后首段字距略有变化 |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#libreoffice) | Rare | Deviation | 段落方向、阿拉伯文连写、混排顺序与 RTL 表格列序正确，但表格单元格“1 第一列”显示为“第一列 1”；往返后同样为“第一列 1” |

### Screenshots of display deductions

*C02-09 Asian typography · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p13.webp)

*C05-03 Section break types · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p05.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p06.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p07.webp)

*C07-05 Diagonal header · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p08.webp)

*C10-02 Caption · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p02.webp)

*C10-03 Cross-reference · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C10/p03.webp)

*C11-01 Footnote number format and per-page restart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p01.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p02.webp)

*C13-04 Matrix and piecewise function · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p04.webp)

*C14-01 Phonetic guide · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p01.webp)

*C01-09 Emphasis mark · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p09.webp)

*C02-10 Outline level · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p14.webp)

*C03-05 Direct formatting overriding styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p05.webp)

*C04-02 Chinese numbering · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p02.webp)

*C04-06 Bullets · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C04/p06.webp)

*C05-04 Columns · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p08.webp)

*C05-05 Document grid · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p09.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p12.webp)

*C08-05 Preset shapes with fill and line · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p05.webp)

*C08-08 Text box and linked text boxes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p08.webp)

*C08-12 VML legacy shapes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p12.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C09/p03.webp)

*C11-02 Long footnote continued across pages · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p03.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p04.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p05.webp)

*C12-02 Tracked formatting changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C12/p02.webp)

*C13-01 Inline equation · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p01.webp)

*C13-02 Display equations and equation numbers · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p02.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p03.webp)

*C13-05 Integral, summation and limit · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p05.webp)

*C15-01 Content controls · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p01.webp)

*C02-08 Drop cap and in margin · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p12.webp)

*C05-07 Line numbers · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![LibreOffice p11](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p11.webp)

*C05-08 Page vertical alignment · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p12.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p13.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p03.webp)

*C08-09 SmartArt · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p09.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p10.webp)

*C14-02 Enclosed characters · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p02.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C14/p05.webp)

*C01-12 Text effects · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C01/p12.webp)

*C03-03 Character styles and linked styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p03.webp)

*C03-04 Table styles and conditional formatting · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p04.webp)

*C08-04 Crop, rotate and flip · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C08/p04.webp)

*C11-04 Footnote separator and continuation separator · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p07.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C11/p08.webp)

*C15-02 Repeating section content control · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C15/p02.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p02.webp)

*C17-03 Document properties and custom properties · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p03.webp)

*C17-04 Theme · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C17/p04.webp)

*C16-01 Right-to-left paragraphs and tables · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C16/p01.webp)

## Editing deductions (19 below full marks, 54 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#libreoffice) | Common | Unavailable | The diagonal line of the diagonal header is not displayed, and Table Properties → Borders has no diagonal line option either; the header text can be edited (部门→单位), but the diagonal line cannot be removed; Export check: The text of the first cell was changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line |
| [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md#libreoffice) | Common | Partial | Format → Paragraph → Line Spacing: the 1.5 lines paragraph changed to Fixed 20 pt and the at least paragraph to Double; reflows immediately in the UI; Export check: The original 1.5 lines paragraph is exact 400 (expected exact 400), and the original at least paragraph is atLeast 400 (expected auto 480) |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md#libreoffice) | Common | Partial | Format → Paragraph → Text Flow: Keep with next paragraph checked, Allow to split unchecked (keep lines together), and Insert page break before; pagination changes immediately in the UI; Export check: Keep with next toggled in 1 place, keep lines together toggled in 1 place, page break before added in 0 places |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#libreoffice) | Common | Partial | Format → Paragraph → Asian Typography can adjust punctuation spacing; the document-level "compress punctuation only" is in Tools → Options → Asian Layout, which is a document setting but is reached through Options; the exported settings.xml has no characterSpacingControl, so the document-level punctuation compression is lost; Export check: Punctuation compression unchanged (characterSpacingControl compressPunctuation→None, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 1 place (off→on, counted only when the attribute is written explicitly) (2 more places went off→on but the attribute was omitted, possibly because the export dropped the attribute, so not counted) |
| [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md#libreoffice) | Common | Partial | Right-click → List → Restart Numbering: the continued numbers 4 and 5 restart from 1.; Export check: This item has numId 15 (list A has 4), start value 1; the next item has numId 4 (the next item is still attached to the original list and will continue the original numbering instead of 2) |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#libreoffice) | Common | Partial | There is no "Section break type" entry: removing a paragraph's Text Flow page break can only merge it into the previous section (this section's page setup is lost), and an odd-page section break is achieved through Insert → More Breaks → Manual Break with the Right Page page style |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#libreoffice) | Common | Partial | Format → Columns changes two columns to three and sets the line between to a solid line; cmd+shift+Enter inserts a column break, and the following text moves to the next column; Export check: Columns 2→3, line between True→True, column breaks 1→2; three columns and column break reflected |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#libreoffice) | Common | Partial | Format → Watermark does not recognize the Word watermark (the text is empty; only a new watermark can be added); instead, select the watermark shape in the header through Drawing objects in the Navigation pane, double-click and change the text to "严禁外传"; a picture watermark is likewise selected and then deleted |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#libreoffice) | Common | Partial | Click the first-page header and append text; Format → Page Style → Header: unticking Same content on first page turns off different first page, and the first page shows the ordinary header; Export check: The first-page header text was not changed; Different first page was turned off (after turning off Different first page, the first-page header is the same as the ordinary header, and the change was not kept) |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md#libreoffice) | Common | Partial | After import, each section is an independent page style; the section 2 header can be edited directly without affecting section 1; there is no "Link to Previous" switch, so the link cannot be restored.; Export check: The header of section 2 differs from section 1 (unlinked and modified, but the link was not restored) |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md#libreoffice) | Common | Partial | Table → Properties → Column: changing the width of column 1 works, dragging the column border does not take effect; Table → Size → AutoFit to contents widens columns once based on content, there is no persistent “adjust to contents” switch, and the export is still tblLayout fixed; Export check: Column widths [1200, 3000, 4826]→[3059, 2068, 3899]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#libreoffice) | Common | Partial | Table → Insert → Insert column after works, but the new cells are not aligned across rows; the table menu and right-click “Delete” offer only row, column and table, with no delete cell; Export check: Grid columns 6→8; disappeared cells: none; reflected: a column inserted, missing: a cell deleted |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md#libreoffice) | Common | Partial | Dragging a corner handle of the small inline picture enlarges it to 1.60×1.20 cm; right-click → Replace… changes it to a green picture, keeping 12×9 cm; Export check: The picture was replaced, but the size did not change. |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#libreoffice) | Common | Partial | Insert → Caption (category "Table", numbered by level-1 chapter) inserts "表 2-2: 新增表格", and later captions shift to 2-3, 2-4; but the STYLEREF chapter number of the original captions shows Error: Reference source not found, and after setting chapter numbering the original captions gain an extra "2-"; the new caption is left-aligned and uses a colon separator, inconsistent with the original caption format; Export check: "表" captions 3→4; numbers [1, 2, 3, 4]; a caption shows the wrong text 图 Error: Reference s |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#libreoffice) | Common | Partial | Insert → Footnote and Endnote → Footnote; the new footnote is numbered 2 and later ones shift to 3, 4; Tools → Footnote and Endnote settings change the number format, the interface shows 1, 2, 3, but the export is decimalFullWidth (full-width digits); restart every page had already become per section on opening (the unedited export is the same) |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#libreoffice) | Common | Partial | Right-click → Accept Change accepts the formatting change "改为加粗"; the text stays bold and the tracked-change mark disappears.; Export check: Character formatting changes remaining: 0; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'accepted'}; the other character formatting changes have also disappeared (accepted together or lost on export). |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#libreoffice) | Common | Partial | Comment right-click → Reply to Comment and resolved conversations work, and in export the replies hang under the first comment with the whole thread done=1; but the reply text is automatically given the quote "Reply to 审阅者丁 (2026/03/06, 16:30): …", and neither the author nor the content is that of the comment replied to. |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md#libreoffice) | Common | Partial | The legacy equation object can be selected, and cut and paste can move it to the end of the line (dragging changes only the vertical offset); the object has only a preview image, and the equation content cannot be changed |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#libreoffice) | Common | Partial | Format → Phonetic Guide dialog changes the phonetic text of "长" to cháng; the dialog has no font size, only the phonetic character style can be changed, and all phonetic text becomes 8 pt together; the original phonetic text consists of several segments, only the last segment remains after import, and the export loses it likewise (already present before editing); Export check: Phonetic guides 11→11; new phonetic text ['n', 'n', 'n']; new phonetic font size (half-points) ['16']; the phonetic text changes in several places at once, as if the export corrupted the original phonetic text |

### Screenshots of editing deductions

*C07-05 Diagonal header · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-05-after.webp)

*C02-03 Line spacing · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-03-after.webp)

*C02-07 Pagination control · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-07-after.webp)

*C02-09 Asian typography · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C02/edit/C02-09-after.webp)

*C04-04 Continue numbering and restart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C04/edit/C04-04-after.webp)

*C05-03 Section break types · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-03-after.webp)

*C05-04 Columns · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-after.webp)

*C05-09 Text watermark and picture watermark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-09-after.webp)

*C06-01 Different first page · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-01-after.webp)

*C06-03 Link to previous section and unlink · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C06/edit/C06-03-after.webp)

*C07-07 Fixed column width and autofit to contents. · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-07-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-after.webp)

*C08-01 In-line pictures · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C08/edit/C08-01-after.webp)

*C10-02 Caption · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C10/edit/C10-02-after.webp)

*C11-01 Footnote number format and per-page restart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C11/edit/C11-01-after.webp)

*C12-02 Tracked formatting changes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-02-after.webp)

*C12-05 Comments, replies and resolved · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C12/edit/C12-05-after.webp)

*C13-06 Legacy equation object · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C14/edit/C14-01-after.webp)

## Round trip deductions (42 below full marks, 75 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#libreoffice) | Common | Lost | Neither diagonal header is shown; after export the diagonal lines are also lost in Word |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#libreoffice) | Common | Lost | 界面中浮动、链接与无边框文本框位置和续排正确，但浮动文本框内第一段“浮动文本框”未加粗；导出后 Word 中链接断开，第二个框为空 |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#libreoffice) | Common | Lost | The caption chapter number is displayed as “Error: Reference source not found”; after the round trip Word shows “错误!文档中没有指定样式的文字” |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#libreoffice) | Common | Lost | Cross-references to figure and table captions show Error: Reference source not found; still error text after the round trip. |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#libreoffice) | Common | Lost | Phonetic guides show only scattered letters (such as n, ng, è); most phonetic characters are missing; after the round trip the phonetic text is likewise incomplete |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#libreoffice) | Common | Partial | Display is correct; after the round trip "words only" underline becomes a continuous underline |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#libreoffice) | Common | Partial | Display is correct; after the round trip only part of the horizontal line between paragraphs remains (the line between paragraphs 1 and 2 is lost) |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#libreoffice) | Common | Partial | Punctuation compression does not take effect; the two paragraphs with "Allow punctuation to overflow the margin" off and "Control first and last characters per Chinese convention" off are still laid out by default; the paragraph with auto adjustment off still gets spaces; after the round trip these three paragraph settings are lost |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md#libreoffice) | Common | Partial | Display is correct; after the round trip the character spacing and line breaks of the "paragraph with no base style" become those of ordinary body text |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#libreoffice) | Common | Partial | Display: the level-5 SimSun (宋体) ● bullet becomes a small dot, and the picture symbol is slightly larger; round trip: the picture bullet is enlarged about twofold and its line spacing grows |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#libreoffice) | Common | Partial | “旋转 90 度”中文字符直立堆叠而非侧躺，数字“90”方向颠倒；往返后“竖排文字”变为整体旋转 |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#libreoffice) | Common | Partial | Display is correct; after the round trip the right-aligned table extends about 9 pixels past the right margin |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#libreoffice) | Common | Partial | The star's double-line border displays as a thick single line; after the round trip the star border likewise becomes a thick single line |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#libreoffice) | Common | Partial | The floating rounded rectangle shifts right and its shadow is missing, and body text also wraps around its right side; after the round trip the rectangular text box moves to the right and the shadow is lost |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#libreoffice) | Common | Partial | After the round trip, the table of contents entries lose the dot leader and right-aligned page numbers. |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md#libreoffice) | Common | Partial | After the round trip, the internal link text "返回第 1 章" becomes "返回第 1 1". |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#libreoffice) | Common | Partial | Page 2 is not renumbered and shows ④⑤; after the round trip the footnotes follow the body text in mid-page, and page 2 still shows ④⑤ |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#libreoffice) | Common | Partial | Continuation across pages takes effect, but the “(continued on next page)” is missing; the numbers are circled numerals and continue from the previous section (⑥⑦) instead of Arabic numerals restarting each section; after the round trip the numbering is wrong in the same way and the notice is lost |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#libreoffice) | Common | Partial | After the round trip, the end-of-section endnotes i and ii are moved to the end of the document. |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#libreoffice) | Common | Partial | The inline fraction is not shrunk and enlarges the line spacing, and the skewed fraction is shown as a stacked fraction; after the round trip the skewed fraction becomes a stacked fraction |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#libreoffice) | Common | Partial | In the superscript of e, the minus sign moves into the numerator (-t/τ); after the round trip it is likewise changed to -t/τ, and the spacing of x+1 changes |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#libreoffice) | Common | Partial | The alignment mark "&" in the piecewise function is shown as a literal character; after the round trip the alignment is lost and becomes left-aligned |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#libreoffice) | Common | Partial | The integral limits were changed to above/below placement, and the n(n+1) parentheses are displayed abnormally; after the round trip lim becomes italic and the double integral shrinks to inline size |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#libreoffice) | Ordinary | Lost | 界面中首字悬挂仍显示成正文内下沉（未伸入左页边距，首字带灰色域底纹属界面标记）；往返后首字下沉与悬挂都变成段首大字 |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md#libreoffice) | Ordinary | Lost | 计算结果与 IF 域正确；表头与“域代码示例：”加粗未显示（非检查点）；往返后嵌套 IF 域结果变为“3”和“FORMULA” |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#libreoffice) | Ordinary | Lost | The enclosed characters are not shown; the enclosed characters are lost after the round trip. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#libreoffice) | Ordinary | Lost | The content of the combined characters is not shown; the content is lost after the round trip. |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#libreoffice) | Ordinary | Partial | Line numbers in this section are correct, but they spread to every page of the document and also count the empty header line; after the round trip every section of the document has line numbers in Word |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md#libreoffice) | Ordinary | Partial | Display is correct; after the round trip the second table shifts right and the wrapping position changes |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#libreoffice) | Ordinary | Partial | The column frame is misplaced and overlaps the paragraph frame, and the text inside the character frame is not displayed; after the round trip the column frame is misplaced |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#libreoffice) | Ordinary | Partial | Direction is correct; the row height is stretched by the rotated bounding box, so the table layout differs from Word; the same change after the round trip |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#libreoffice) | Ordinary | Partial | 界面：第一行渐变缺失为纯红；拱形字弧度很小并紧贴第一行；波形字被放大、几乎无波形；往返后拱形与波形形状改变 |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md#libreoffice) | Ordinary | Partial | 域结果与格式正确；文件名域显示截图时打开的副本名“benchui-C10-350000.docx”（测试环境所致，不计）；关键词分隔符显示为“,”（Word 为“;”）；往返后关键词属性分隔符由“;”变为“,” |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md#libreoffice) | Ordinary | Partial | 合并域显示正确；“域代码示例：”加粗未显示（非检查点）；往返后称呼由“先生”变为“女” |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#libreoffice) | Ordinary | Partial | The separator and continuation are correct, missing "（转下页）", and the numbering is circled ⑦–⑩; after the round trip the numbering is wrong in the same way and the notice is lost |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#libreoffice) | Ordinary | Partial | Display is correct; after the round trip the brace group is split into two paragraphs (ABCD separated from "双行") |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#libreoffice) | Ordinary | Partial | Text box and whole-section vertical text are both correct; after the round trip the note paragraph below the text box becomes distributed |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#libreoffice) | Ordinary | Partial | The "关闭自动加空" line still has spacing; after the round trip the line is also spaced |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md#libreoffice) | Ordinary | Partial | Page content matches; the export loses read-only recommended (writeProtection recommended) and adds a “marked as final” custom property |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md#libreoffice) | Ordinary | Partial | Display matches Word; the export loses the spaceForUL, doNotLeaveBackslashAlone and useFELayout compatibility options, with no visible change in appearance in Word |
| [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md#libreoffice) | Ordinary | Partial | The keyword separator is shown as a comma; the export loses the category property, the keyword separator changes, and the custom "页数上限" changes from an integer to a floating-point number |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#libreoffice) | Rare | Partial | 段落方向、阿拉伯文连写、混排顺序与 RTL 表格列序正确，但表格单元格“1 第一列”显示为“第一列 1”；往返后同样为“第一列 1” |

### Screenshots of round trip deductions

*C07-05 Diagonal header · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p08.webp)

*C08-08 Text box and linked text boxes · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p07.webp)

*C10-02 Caption · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p02.webp)

*C10-03 Cross-reference · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*C14-01 Phonetic guide · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p01.webp)

*C01-03 Underline type · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C01/reopen/export/p03.webp)

*C02-06 Paragraph borders and shading · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p06.webp)

*C02-09 Asian typography · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p13.webp)

*C03-02 Document defaults and the Normal style · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C03/reopen/export/p02.webp)

*C04-06 Bullets · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C04/reopen/export/p06.webp)

*C07-06 Cell margins, vertical alignment and text direction · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p09.webp)

*C07-10 Table alignment and indent · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p13.webp)

*C08-05 Preset shapes with fill and line · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

*C08-12 VML legacy shapes · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p11.webp)

*C10-01 Table of contents · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p01.webp)

*C10-04 Hyperlinks and bookmarks · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p04.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p04.webp)

*C11-01 Footnote number format and per-page restart · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p01.webp)

*C11-02 Long footnote continued across pages · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p03.webp)

*C11-03 Endnote position · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p06.webp)

*C13-01 Inline equation · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p01.webp)

*C13-03 Fraction, radical, superscript/subscript · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p03.webp)

*C13-04 Matrix and piecewise function · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p04.webp)

*C13-05 Integral, summation and limit · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p05.webp)

*C02-08 Drop cap and in margin · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p12.webp)

*C10-06 Calculation fields and IF fields · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p06.webp)

*C14-02 Enclosed characters · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p02.webp)

*C14-05 Combine characters (merged characters) · Round trip Lost · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p05.webp)

*C05-07 Line numbers · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C05/reopen/export/p12.webp)

*C07-08 Floating tables and text wrapping · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p11.webp)

*C08-03 Positioning base · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p03.webp)

*C08-04 Crop, rotate and flip · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p04.webp)

*C08-10 WordArt · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C08/reopen/export/p09.webp)

*C10-05 Date and document property fields · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p05.webp)

*C10-07 Mail merge field · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C10/reopen/export/p07.webp)

*C11-04 Footnote separator and continuation separator · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C11/reopen/export/p07.webp)

*C14-04 Combine characters (two lines in one) · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p04.webp)

*C14-06 Vertical text · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C14/reopen/export/p03.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p02.webp)

*C17-01 Restrict editing and read-only recommended · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p01.webp)

*C17-02 Compatibility mode · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p02.webp)

*C17-03 Document properties and custom properties · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C17/reopen/export/p03.webp)

*C16-01 Right-to-left paragraphs and tables · Round trip Partial · Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C16/reopen/export/p01.webp)

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-libreoffice/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-libreoffice/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-libreoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-euro-office/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-onlyoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
