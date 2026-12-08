# Univer: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/univer/ · zh-CN: https://quirekit.github.io/docx-bench/products/univer/index.md · en: https://quirekit.github.io/docx-bench/en/products/univer/index.md

Peer · ranked #12 by total score

- **Version tested**: 1.6.3 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: office.univer.ai
- **DOCX read/write**: Pro packages + conversion backend
- **Project**: [https://docs.univer.ai/guides/docs/features/import-export](https://docs.univer.ai/guides/docs/features/import-export)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) | **53.0** | 53.7 | 38.4 | 73.1 | 57.1 | 46.5 | 16.7 | 1.6.3 |

many problems with charts, equations, bullets and the document grid (one character per line, one page expanding to about 24); round trip loses 39 items.

Results reflect only the version tested. Later updates to Univer are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (67 below full marks, 49 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#univer) | Common | Wrong | The words-only underline is drawn as a continuous line, and the red underline is shown in black; after the round trip the underline color is lost and becomes black |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#univer) | Common | Wrong | Superscript and subscript are correct, but raising 3 pt and lowering 3 pt do not take effect and are shown on the baseline; after the round trip the raised and lowered positions are lost |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#univer) | Common | Wrong | Highlight and gray shading are correct; pattern shading is not shown (still preserved in the round trip) |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#univer) | Common | Missing | Neither kind of emphasis mark is shown; the emphasis marks are lost after the round trip |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#univer) | Common | Wrong | Distributed alignment does not take effect: the last line and the single-line short paragraph are shown left-aligned; after the round trip distributed alignment is lost and becomes left-aligned; in the edited export, "【已编辑】" appears only at the end of this probe's heading |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#univer) | Common | Wrong | Left/center/right alignment and the leaders are correct; the decimal-aligned tab stop does not take effect and the numbers are laid out left-aligned; after the round trip, decimal alignment becomes left alignment. |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#univer) | Common | Wrong | The gray and light blue shadings are not displayed; the group with a line between paragraphs is correct; two paragraphs with different indents are merged into one irregular frame (correct in the round trip) |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#univer) | Common | Wrong | Punctuation compression and full-stop hanging are correct; the paragraphs with punctuation overflow off and kinsoku off are still laid out by default, with the opening bracket left at the end of the line, and the paragraph with auto adjustment off still gets spaces; after the round trip the three settings of punctuation compression, kinsoku off and auto space off are lost |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#univer) | Common | Wrong | "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the Chinese in "保留样式格式" and "标题 1 + 直接格式" is not shown as bold; after the round trip it also becomes bold in Word |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#univer) | Common | Wrong | Level-5 ①② are shown as ordinary numerals 1, 2; an extra tab gap follows level-1 “一、” |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#univer) | Common | Wrong | The Symbol font dot and the two picture bullets are shown as boxes; the level 5 宋体 ● becomes a small dot; Wingdings arrow, square and check mark are correct |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#univer) | Common | Wrong | The document grid lays out one character per line; the title and body become a single column, and the grid page grows from 1 page to about 24 pages |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#univer) | Common | Wrong | 文字水印“内部资料”变成标题旁不旋转的大字压住标题，图片水印移到页面左上角、未冲蚀并压住正文 |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#univer) | Common | Missing | Neither the top-left diagonal line nor the backslash diagonal line in the last row is shown; the diagonal lines are lost after export. |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#univer) | Common | Wrong | The diagonal-hatch pattern fill displays as solid dark teal, the triangle's dashed line displays as solid, the star's double line displays as a thick single line, and the arrow shadow is missing; after export the pattern, dashes and shadow are lost |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#univer) | Common | Wrong | The floating text box extends past the text area to the right edge of the page, linked text boxes do not flow on and the text overflows the left box, and the borderless text box sits on top of the body text; after export the floating text box extends past the text area |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#univer) | Common | Wrong | Only the ellipse is shown; the rectangular text box and triangle are missing, the rectangle's text overlaps the title, the rounded rectangle has no fill or border, and the dashed arrow is missing. These shapes are lost after export. |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#univer) | Common | Wrong | Footnote numbers are shown as Arabic numerals 1, 2, 3 (should be circled numerals ①②③), and per-page restart is correct; 7 pages in total (Word: 9 pages); round trip matches the original file, and 【已编辑】 appears only in the first paragraph |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md#univer) | Common | Missing | 界面不显示任何修订标记：删除内容消失、插入内容成为普通文字，整段删除段落不见，相当于修订被直接接受 |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#univer) | Common | Missing | 界面：多作者修订全部不标示（删除内容消失、插入成普通文字），只剩批注范围下划线 |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#univer) | Common | Wrong | Matrix correct; the piecewise function degrades to plain text “fx=x, &x≥0−x, &x<0” with the alignment marker & shown as a literal character; after the round trip the piecewise function is likewise plain text |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#univer) | Common | Wrong | The definite integral and double integral degrade to plain text "01x2dx=13" and "Dfx, ydxdy", and the lower limit of lim is placed at the lower right; after the round trip the integrals likewise become plain text. |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#univer) | Common | Wrong | The phonetic text is not placed above the characters but shrunk to small text together with the base text on one line (such as "pīn 拼 yīn 音"); after the round trip it is likewise expanded into small inline text and the phonetic guide is lost; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md#univer) | Common | Deviation | Paragraph spacing in points and its merging are correct; spacing in lines, 1 line before and 0.5 line after, is about 3 to 4 pt smaller than in Word |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#univer) | Common | Deviation | Indents of the outline-level paragraphs are correct, but the Chinese in the paragraphs is not shown bold (only the digits are bold); the Navigation pane levels cannot be checked from the page. |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md#univer) | Common | Deviation | Inheritance and overrides are basically correct (level 2 KaiTi bold is correct); but the Chinese in “一级标题（标题 1）” and the derived heading is not shown bold (same weight as regular text of the same size on the same page, only the digits are bold); font substitution: KaiTi falls back to a sans-serif (Hei) face; derived heading line spacing is larger than in Word; in the edited export, “【已编辑】” appears only at the end of this probe’s heading |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#univer) | Common | Deviation | 两栏、不等宽三栏栏宽与栏中分栏符正确，但两组分栏的栏间分隔线均未显示 |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#univer) | Common | Deviation | Margins and vertical alignment are correct and vertical text is correct, but the rotate 90° and 270° cells are displayed horizontally |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#univer) | Common | Deviation | The red double line at the A2/A3 conflict is shown as a thin single line, the 25% pattern shading is not shown, and horizontal stripes are shown as solid; after export the conflict becomes a blue line, and the pattern shading and stripes are lost |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#univer) | Common | Deviation | Data, colors and axes of the column and bar charts are all correct, but neither chart has a chart frame and the legend font size is larger; the round trip matches the original file, and "【已编辑】" appears only in the first paragraph |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#univer) | Common | Deviation | The dashed registrations line displays as solid, the combo chart's left axis interval becomes 10 and its labels crowd together, and there is no chart frame; after the round trip the dashed registrations line becomes solid and the combo chart's axis titles overlap the ticks |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#univer) | Common | Deviation | Data labels become "产品甲：(42%)" as colored text in parentheses and are all placed outside the slices, with no chart frame; after the round trip the labels become two lines "category/percentage", move outside the slices, and the font size increases |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#univer) | Common | Deviation | 界面：红色斜体、居中缩进显示，但“这几个字改为加粗”未加粗，且没有任何格式修订标示与修订竖线 |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#univer) | Common | Deviation | The inline fraction is not shrunk and enlarges the line spacing, and the linear fraction 1/4 and skewed fraction 3/8 are both shown as stacked fractions; after the round trip both become stacked fractions as well; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading |
| [C13-02 Display equations and equation numbers](https://quirekit.github.io/docx-bench/en/probes/C13-02/index.md#univer) | Common | Deviation | The fraction in equation (2) is enlarged to display size and is taller than in Word |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#univer) | Common | Deviation | The nested fraction 1/2 in the numerator shrinks to script size, and the line spacing of the three equations is compressed |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#univer) | Common | Deviation | The content of all five controls is there; "可含加粗" in the rich text is not shown as bold, and the check box character is small; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#univer) | Ordinary | Wrong | The character border is drawn as a separate small box per character and misplaced, and the red double-line border is mostly drawn as a black single line; after the round trip both character borders are lost. |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#univer) | Ordinary | Missing | Shadow, outline, engrave and emboss are all not displayed; after the round trip all four effects are lost |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#univer) | Ordinary | Wrong | Drop cap and in margin are both shown as a large letter on a line of its own with the body below it; after the round trip the dropped letter is slightly smaller and sits higher |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#univer) | Ordinary | Missing | 行号未显示；导出后 Word 中行号丢失 |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#univer) | Ordinary | Missing | 垂直居中页与底端对齐页的内容都停在页面顶部；导出后 Word 中两页都变成顶端对齐 |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md#univer) | Ordinary | Missing | The visible page area is all white and the light yellow background is not shown; export keeps w:background FFF2CC. |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#univer) | Ordinary | Wrong | The box relative to the margin moves to the upper-right corner of the page, the boxes positioned by column and character are not placed at their anchor positions, the character box drops to after the paragraph, and the two-column layout does not place boxes by column either; after export the position of each box is offset |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#univer) | Ordinary | Wrong | All arrowheads are missing, and the green dashed curve is shown as a solid line with a different direction; after export, the arrowheads and dashes are lost. |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#univer) | Ordinary | Missing | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#univer) | Ordinary | Wrong | Gradient, outline and shadow are all not displayed, and the arch and wave warps do not take effect, so it displays as ordinary colored bold text; the WordArt effects are lost after export |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#univer) | Ordinary | Missing | 界面：丙段只在新位置以普通文字出现，原位置与移动标记都不显示，修订被直接接受 |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md#univer) | Ordinary | Wrong | 界面：插入行按普通文字显示，删除行内容消失只剩一条空行，修订标记全无 |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#univer) | Ordinary | Missing | The enclosed characters are not shown at all; after the round trip the enclosures are still there, but the position of "优", "急" and "秘" relative to the enclosures shifts slightly down. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#univer) | Ordinary | Missing | The horizontal-in-vertical “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; horizontal in vertical is lost after the round trip |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#univer) | Ordinary | Missing | Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown either. After the round trip, combine characters is lost and becomes ordinary text. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#univer) | Ordinary | Missing | The content of the combined characters is not shown ("示例单位" and "合并字符示例" disappear); after export it is still correct in Word. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#univer) | Ordinary | Missing | Text box vertical text and whole-section vertical text (p07) are both displayed as horizontal; after the round trip both vertical texts become horizontal |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#univer) | Ordinary | Missing | The check box form field (☒/☐) and the drop-down form field result "乙方案" are both not shown. |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md#univer) | Ordinary | Missing | Page content matches, and the exception regions are marked with a blue underline (treated as an interface marker), but the interface does not treat it as read-only; the export keeps the protection, read-only recommended and exception regions; editing was not blocked by read-only protection, and “【已编辑】” was written and appears only at the end of the first paragraph heading |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md#univer) | Ordinary | Deviation | The red, underline and font size of the character style are correct, but the Chinese in "emphasis character style", "underline added on top of emphasis" and "large bold" is not shown bold. |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#univer) | Ordinary | Deviation | Conditional formatting mostly takes effect, but the Chinese text in the header row and first column is not bold and the first column has no shading on banded rows; after the round trip the first column's banded shading is lost |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#univer) | Ordinary | Deviation | Crop, rotation and flip directions are correct, but the picture rotated 30° stretches its cell to the bounding box; in the edited export the font of “°” in “90°” changes |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#univer) | Ordinary | Deviation | Maximum of the vertical axis is 10 (Word: 12), horizontal axis interval is 2, and the legend’s trendline has a dot marker; after the round trip the observed-value dots gain a dark outline |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md#univer) | Ordinary | Deviation | The repeating-section table content is correct, but bold in the header “姓名/职责” is not shown |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#univer) | Ordinary | Deviation | The "关闭自动加空" line still has spacing between Chinese and English; after the round trip the line is also spaced |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md#univer) | Ordinary | Deviation | The line before the manual line break is stretched to both edges (doNotExpandShiftReturn does not take effect); the underlined trailing spaces and the table row height are correct; the exported compatibility settings are fully kept. |
| [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md#univer) | Ordinary | Deviation | In the "已审核" row, the value "是" sinks and is cut off by the cell's bottom border; the export loses the author (dc:creator emptied) and Manager properties, while custom properties and Company are kept, and the values on the page are only cached results |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#univer) | Rare | Wrong | The RTL paragraph is shown left-aligned, and the word order of the Hebrew and the mixed line is scrambled; the first column of the RTL table is at the far left; after the round trip the paragraphs are correct, but the right-to-left table setting is lost and the first column moves to the far left; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md#univer) | Rare | Wrong | Devanagari and Thai glyphs are correct, but the long Thai sentence does not wrap and is cut off at the right page margin. |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#univer) | Rare | Deviation | The canvas, background color, shapes and pictures are correct, but the two connectors lack arrowheads; the arrowheads are lost after export |

### Screenshots of display deductions

*C01-03 Underline type · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C01/p03.webp)

*C01-05 Superscript and subscript, raised and lowered position · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C01/p05.webp)

*C01-07 Highlight and character shading · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C01/p07.webp)

*C01-09 Emphasis mark · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C01/p09.webp)

*C02-01 Alignment · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C02/p01.webp)

*C02-05 Tab stops · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C02/p05.webp)

*C02-06 Paragraph borders and shading · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C02/p06.webp)

*C02-09 Asian typography · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C02/p13.webp)

*C03-05 Direct formatting overriding styles · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C03/p05.webp)

*C04-02 Chinese numbering · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C04/p02.webp)

*C04-06 Bullets · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C04/p06.webp)

*C05-05 Document grid · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C05/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C05/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C05/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C05/p13.webp)

*C05-09 Text watermark and picture watermark · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)
- ![Univer p38](https://quirekit.github.io/docx-bench/img/univer/C05/p38.webp)

*C07-05 Diagonal header · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C07/p08.webp)

*C08-05 Preset shapes with fill and line · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C08/p06.webp)

*C08-08 Text box and linked text boxes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C08/p09.webp)

*C08-12 VML legacy shapes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C08/p13.webp)

*C11-01 Footnote number format and per-page restart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C11/p01.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C11/p02.webp)

*C12-01 Insertion and deletion tracked changes · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C12/p01.webp)

*C12-06 Multiple authors · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C12/p06.webp)

*C13-04 Matrix and piecewise function · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C13/p04.webp)

*C13-05 Integral, summation and limit · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C13/p05.webp)

*C14-01 Phonetic guide · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C14/p01.webp)

*C02-04 Spacing before and after · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C02/p04.webp)

*C02-10 Outline level · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C02/p14.webp)

*C03-01 Style inheritance chain · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C03/p01.webp)

*C05-04 Columns · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C05/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C07/p09.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C07/p12.webp)

*C09-01 Column chart and bar chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C09/p01.webp)

*C09-02 Line chart and combo chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C09/p02.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C09/p03.webp)

*C12-02 Tracked formatting changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C12/p02.webp)

*C13-01 Inline equation · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C13/p01.webp)

*C13-02 Display equations and equation numbers · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C13/p02.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C13/p03.webp)

*C15-01 Content controls · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C15/p01.webp)

*C01-08 Character border · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Univer p08](https://quirekit.github.io/docx-bench/img/univer/C01/p08.webp)

*C01-12 Text effects · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C01/p12.webp)

*C02-08 Drop cap and in margin · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C02/p12.webp)

*C05-07 Line numbers · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)

*C05-08 Page vertical alignment · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)

*C05-10 Page background color · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![Univer p35](https://quirekit.github.io/docx-bench/img/univer/C05/p35.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)
- ![Univer p38](https://quirekit.github.io/docx-bench/img/univer/C05/p38.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C08/p03.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C08/p04.webp)

*C08-06 Freeform curve and arrow · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C08/p07.webp)

*C08-09 SmartArt · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C08/p10.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Univer p11](https://quirekit.github.io/docx-bench/img/univer/C08/p11.webp)

*C12-03 Moved tracked change · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C12/p03.webp)

*C12-04 Table row insert and delete tracked changes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C12/p04.webp)

*C14-02 Enclosed characters · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C14/p02.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C14/p03.webp)

*C14-04 Combine characters (two lines in one) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C14/p05.webp)

*C14-06 Vertical text · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C14/p06.webp)

*C15-03 Legacy form fields · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C15/p03.webp)

*C17-01 Restrict editing and read-only recommended · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C17/p01.webp)

*C03-03 Character styles and linked styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C03/p03.webp)

*C03-04 Table styles and conditional formatting · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C03/p04.webp)

*C08-04 Crop, rotate and flip · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C08/p05.webp)

*C09-04 Scatter chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C09/p04.webp)

*C15-02 Repeating section content control · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C15/p02.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C16/p02.webp)

*C17-02 Compatibility mode · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C17/p02.webp)

*C17-03 Document properties and custom properties · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C17/p03.webp)

*C16-01 Right-to-left paragraphs and tables · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C16/p01.webp)

*C16-03 Complex scripts · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C16/p03.webp)

*C08-11 Drawing canvas · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C08/p12.webp)

## Editing deductions (60 below full marks, 14 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#univer) | Common | Preserved only | Underline types such as wavy can be displayed and are preserved after typing next to them, but the Home tab has only an underline toggle, and neither the menu, right-click menu nor panel has an underline style entry, so the style cannot be changed; Export check: Still single, no color |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#univer) | Common | Preserved only | Character spacing and scale are displayed and exported unchanged, but neither the Home tab, the right-click menu nor paragraph settings has an entry for character spacing, scale or position, so they cannot be changed.; Export check: Expanded line spacing ['60'] (expected -20), scale line ['200'] (expected 150) |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#univer) | Common | Unavailable | Emphasis marks are not displayed, and neither the Home tab, right-click menu nor the paragraph handle menu has an emphasis mark entry; Export check: There is no way to add an emphasis mark or change its type |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#univer) | Common | Unavailable | Distributed alignment is shown as justified, the Home tab has only four alignments (left/center/right/justified) and no distributed alignment entry, and the alignment value is also dropped in the export; Export check: The alignment of the centered paragraph is center, not distributed. |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#univer) | Common | Preserved only | The tab stop layout can be kept, but paragraph settings have only alignment, indents, spacing and line spacing, with no tab stop entry, and the ruler is not shown either; Export check: Added tab stops none; deleted tab stops none |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#univer) | Common | Preserved only | Paragraph borders and shading can be preserved, but paragraph settings have no border or shading, and the paragraph handle menu's Colors has only text color and text background color; Export check: Border line style not changed, color not changed, shading color not changed |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md#univer) | Common | Preserved only | The pagination control properties can be kept, but paragraph settings have no switches for keep with next, keep lines together or page break before; Insert → Breaks has no page break either; Export check: Keep with next toggled in 0 places, keep lines together toggled in 0 places, page break before added in 0 places |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#univer) | Common | Unavailable | A paragraph with pagination switches such as widow/orphan control and keep with next turned off is displayed the same as the default paragraph, and Paragraph Settings, right-click and the menus have no pagination control entry; Export check: Punctuation compression unchanged (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 0 places (off→on, counted only when the attribute is written explicitly) (2 more places went off→on but the attribute was omitted, possibly because the export dropped the attribute, so not counted) |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#univer) | Common | Preserved only | Outline levels are preserved, but paragraph settings have no outline level, the Heading drop-down can only apply heading styles, and the interface has no Navigation pane.; Export check: The outline level of the original level 2 paragraph is still [1, 1] |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md#univer) | Common | Preserved only | The Heading drop-down on the Home tab can only apply Normal/Title/Heading 1-5; the menu, right-click and panels have no entry for creating or modifying style definitions.; Export check: The effective font of every group of Heading 1 / inheritance levels is unchanged |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md#univer) | Common | Preserved only | Styles can be displayed and applied, but there is no dialog to modify a style (font, paragraph, based on), so style definitions cannot be edited; Export check: Normal style font size 21→21, spacing after none→0; the sample paragraph's actual font size is 21, spacing after 0 |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#univer) | Common | Preserved only | Chinese numbering can be displayed, but the Home tab Numbering drop-down has only 6 Western presets, with no "第一、" format or start value setting, and right-click has no numbering option either; Export check: Level 1 numbering chineseCounting "%1、", start value 1 |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#univer) | Common | Damaged | Applying Heading 2 to a body paragraph gives only heading spacing, with no number and no heading font, and the preceding "1.2 目标" is renumbered as "1.1"; Export check: This paragraph has heading level 2 and no numbering (a heading style is applied but there is no numbering) |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#univer) | Common | Preserved only | Numbering is displayed and preserved, but the numbering drop-down has only presets, and right-click has no “legal-form numbering” or multilevel list definition entry either; Export check: Level 2 is still in legal form (isLgl) |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#univer) | Common | Unavailable | The document grid section is laid out with one character per line; the section settings have only columns, page size, orientation, margins and start page number, with no characters per line or lines per page; Export check: Converted to 28 characters per line and 22 lines per page, same as the original file |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#univer) | Common | Unavailable | After double-clicking the header, the text watermark can only be selected as a picture, and the floating toolbar has no entry for editing its text. The picture watermark is still there after selecting it and pressing Delete, and is still there on export. Export lost the text watermark.; Export check: Text watermark ['内部资料']→[]; the picture page still has the picture watermark |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#univer) | Common | Unavailable | The diagonal line of the diagonal header is not displayed, and neither the Table tab nor the right-click menu has a diagonal line or diagonal border entry; Export check: The text of the first cell was not changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#univer) | Common | Preserved only | Cell margins, vertical alignment and text direction can be kept, but the table tab has only shading, borders, insert/delete, merge, distribute, table alignment, sort and so on, with no corresponding entry; Export check: Cells changed: margins 0, vertical alignment 0, text direction 0. |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md#univer) | Common | Preserved only | Fixed column width is displayed, but dragging a column border does not change the column width; the Table tab has only distribute evenly and column type, with no "autofit to contents" or column width value entry.; Export check: Column widths [1200, 3000, 4826]→[1200, 3000, 4826]; layout fixed→fixed |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#univer) | Common | Preserved only | A Heading 2 paragraph can be added, but the table of contents does not update with it, and neither the menu nor right-click has an update table of contents entry; Export check: Headings in the whole text 6→7; new headings ['1.3 新增标题']; appearing in the table of contents: none; the table of contents has no new entry |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#univer) | Common | Preserved only | Captions are displayed and preserved, but neither the Insert tab nor right-click has an insert caption entry, and the numbers are static text; Export check: Captions 4→4, no new caption |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#univer) | Common | Preserved only | The cross-reference text can be kept, but neither the Insert tab nor right-click has an entry for a cross-reference or updating fields; Export check: Reference fields 7→7; bookmarks whose heading was changed: 0, of which text-type references updated: 0, still the old result: 0. |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#univer) | Common | Unavailable | Footnote numbers are shown as 1, 2, 3 instead of ①②③, and neither the Insert menu nor right-click has an entry to insert or edit footnotes; Export check: Footnote references 5→5; number format decimalEnclosedCircleChinese→decimalEnclosedCircleChinese |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#univer) | Common | Preserved only | Endnotes are displayed and kept, but neither the Insert tab nor the right-click menu has an entry for inserting endnotes or setting the endnote position.; Export check: Endnote references 2→2; position sectEnd→sectEnd. |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md#univer) | Common | Unavailable | Tracked change content shows no change marks, and the UI has no Review tab and no entry for accepting or rejecting changes; Export check: Accepted insertions ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落'], rejected (restored) deletions: none; tracked changes remaining: 0. |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#univer) | Common | Unavailable | Tracked formatting changes are directly accepted with no change mark shown, and the interface has no Review tab; Export check: Character formatting changes remaining: 0; {'这几个字改为加粗': 'accepted', '这几个字改为红色斜体': 'accepted'}; the other character formatting changes have also disappeared (accepted together or lost on export). |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#univer) | Common | Unavailable | Comments show only the anchor underline and no comment card; the interface has no entry for replying, resolving or creating comments.; Export check: New replies 0; comments newly marked resolved 0 |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#univer) | Common | Unavailable | Tracked changes by multiple authors are not shown, with no distinction between authors and no entry for accepting or rejecting by author.; Export check: Tracked change authors {'审阅者甲': 1, '审阅者乙': 1, '审阅者丙': 1, '审阅者丁': 1} → {}; cleared ['审阅者甲', '审阅者乙', '审阅者丙', '审阅者丁'], partly reduced: none, untouched: none; the changes of more than one author were cleared (looks like accept all) |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#univer) | Common | Unavailable | Large-operator equations such as the integral are shown as plain text, and clicking does not open an equation edit box; Export check: n-ary operators 3→1; new upper and lower limits: none |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md#univer) | Common | Unavailable | The legacy equation object is treated as a picture and can only be selected and dragged; double-click only opens a picture preview, and the export is an ordinary picture, so the OLE object is lost |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#univer) | Common | Unavailable | The phonetic text and base text are expanded into one line of small text, and the interface has no phonetic guide entry; Export check: There is no phonetic guide in the export (originally 11); the phonetic guides are lost. |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md#univer) | Common | Partial | Changing the Chinese and English fonts separately in the Home tab font box: changing English to Arial succeeded, but the font list has only system fonts and no "黑体"; typing 黑体 matches only "冬青黑体简体中文", so the Chinese font cannot be changed to the target font. |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#univer) | Common | Partial | The superscript/subscript buttons on the Home tab change the superscript to subscript: succeeded, but the character raise/lower position is neither shown nor has an entry.; Export check: Superscript 1→0, subscript 1→2; new text raised 3 pt: none |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#univer) | Common | Partial | The "Text Background Color" on the Home tab changes yellow to green and adds gray shading to text; the display is correct, but export writes shd shading rather than highlight.; Export check: The yellow line sample became green; text newly given character shading: none |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#univer) | Common | Partial | "Clear Formatting" on the Home tab removes direct formatting, but also removes the Heading 1 style and turns it into Normal direct formatting; direct formatting cannot be cleared while keeping the style. |
| [C04-04 Continue numbering and restart](https://quirekit.github.io/docx-bench/en/probes/C04-04/index.md#univer) | Common | Partial | There is no "Restart at 1" entry; the only way is to reapply a numbering preset to the two items so that they start from 1, and the indents change at the same time |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#univer) | Common | Partial | The bullet presets in the numbering drop-down can change the symbol to ❖, but the original Symbol-font and picture bullets are shown as squares, and there is no entry for custom symbols or picture symbols; Export check: The bullet character, font and picture settings of each level are all identical to the source. |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#univer) | Common | Partial | Right-click Section Settings and change the top margin to 120px and left margin to 113.4px; the text area changes accordingly, but the panel has no gutter setting.; Export check: Margin changed: top, left; gutter width 567→0, gutter at top=False (gutter position not changed) |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#univer) | Common | Partial | Section start in right-click Section Settings can change the section break type to Continuous, but neither the Insert menu nor the right-click menu has an entry for inserting a section break. |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#univer) | Common | Partial | Right-click Section Settings and change two columns to 3 columns, and insert a column break with Insert → Breaks → Column Break; export is still 2 columns with no added column break. The line-between drop-down has no options, and export also lost the original line between.; Export check: Columns 2→2, line between True→False, column breaks 1→2; column break reflected |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#univer) | Common | Partial | Double-click the header to edit it; appending "（已改）" to the first-page header succeeds, but after clearing Different first page on the Header and Footer tab, the first-page header becomes blank instead of showing the default header. |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md#univer) | Common | Partial | On the Header & Footer tab, Link to previous is cleared, text is typed into the second section's header, and Link to previous is checked again; the change is kept in both display and export; Export check: The link is restored, but changes remain in section 1 header.even and section 2 header.even |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#univer) | Common | Partial | Right-click Section Settings and change the start page number to 3: takes effect; but the Page number drop-down on the Header and Footer tab has only current page/total pages/update field, with no page number format.; Export check: Front matter section format upperRoman→upperRoman, start page number [1, 1]→[3, 1] |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#univer) | Common | Partial | Page number in the Header & Footer tab can insert Current page and shows 3, but typing after inserting the field and inserting Total pages land in the wrong place, giving “第 3 页 页 共 14”; Export check: "第 X 页 共 Y 页" 2→2 places, PAGE fields 2→3, NUMPAGES fields 2→3; fields were added but do not form a complete "第 X 页 共 Y 页" |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#univer) | Common | Partial | Typing “（改）” in the header table cell “公开” takes effect in display and export, but the top-right floating picture in the header cannot be dragged, and its exported position is unchanged; Export check: Floating picture position unchanged; table cell text changed |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#univer) | Common | Partial | On the Header & Footer tab, Header top margin 37.8 changed to 50, and the export has header=750; neither the Header & Footer tab nor the paragraph settings offers a border, so the bottom border line of the header cannot be changed; Export check: Header border unchanged ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]); header distance from edge 567→750 |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md#univer) | Common | Partial | Merge cells in the Table tab merges B5 and C5 successfully, but Unmerge cells on the 2×2 merged cell has no effect, and the merged cell remains; Export check: Horizontal merges 4→5, vertically merged cells 5→5; split 0, new merges [(4, 1, 2)]; Merge two horizontal cells reflected, Split merged cell missing |
| [C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md#univer) | Common | Partial | Right-click Insert → Insert row below inserts a new row under the header row; on the Table tab, Pin header up to this row sets the repeated header row, and export has tblHeader.; Export check: Rows 74→75; header rows repeated 2→75; nearly all rows are marked as header rows, and the repeat header rows setting is abnormal |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#univer) | Common | Partial | In the Table tab the shading of the “solid shading” cell was changed to blue and takes effect, but the border color, Dashed 1.5pt and outer border settings do not apply to the table, and the exported borders are unchanged |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#univer) | Common | Partial | Table alignment in the Table tab changed the centered table to Align Right, and the export has jc=right; there is no entry for table left indent or wrapping position; Export check: Centered table jc center→right (row level none); left indent 840→840; reflected: change to right alignment; missing: change left indent. |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#univer) | Common | Partial | Insert column right in the Table tab inserts a column, and the export has 7 columns; the Delete menu has only delete row, column and table, with no delete cell; Export check: Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md#univer) | Common | Partial | Selected the in-line picture and dragging the control point to shrink it succeeded, but the floating toolbar and the Edit Image panel have only wrapping, crop and arrange, with no replace picture entry; Export check: The picture was resized, but the picture content was not replaced. |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#univer) | Common | Partial | The wrap button on the picture floating toolbar changes square to Top and Bottom, and dragging the picture changes its position; the text reflows as top and bottom.; Export check: The first picture wraps as wrapSquare; pictures with changed position/size: none (only XML offsets are compared, so the reflow effect cannot be judged) |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#univer) | Common | Partial | Selected the rectangle and in the Format Shape tab changed the fill to red and the line style to dotted, and double-clicked the shape to type text; the fill and text are preserved on export, and the line style is lost on export; Export check: Shapes 8→8; changed: fill, text; missing: line style. |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#univer) | Common | Partial | The Format Shape tab changes the border of the floating text box to red, and the export keeps it; "【已改】" typed by double-clicking the text box is shown in the UI but lost in the export; Export check: Text boxes 4→4; text changes 0, border changes 1 |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#univer) | Common | Partial | The VML ellipse can be selected; on the Format Shape tab the fill is changed to green and the shape dragged; the fill change is kept in the export, but the original shape is displayed incorrectly, and the export also rewrites it as an in-line DrawingML shape; Export check: Shapes 5→1; new fill colors: ['0da471']; VML position styles changed: none (XML comparison only); the change is there, but the other shapes are lost in export. |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#univer) | Common | Partial | In the chart editor, Customize → Series can change the color and marker; on screen the line turns red and the markers become triangles, but the series to change cannot be chosen. After export, the color and marker both return to their original values.; Export check: Lines with changed color none, lines with changed markers none |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md#univer) | Common | Partial | The edit button popped up by clicking the hyperlink successfully changes the address to https://example.com/edited, but neither the Insert tab nor the right-click menu has a bookmark entry; Export check: New external address none; new bookmarks none, of which linked none |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#univer) | Common | Partial | The matrix can be edited in the LaTeX edit box (−1 changed to −5) and the change is kept on export, but the piecewise function is shown as plain text and clicking it opens no equation edit box; Export check: Matrix elements changed (9→9 cells); piecewise function rows 2→None (eqArr or matrix notation both counted) |
| [C01-04 Strikethrough and double strikethrough](https://quirekit.github.io/docx-bench/en/probes/C01-04/index.md#univer) | Ordinary | Partial | The strikethrough button on the Home tab adds and removes single strikethrough, but there is no entry for double strikethrough, and clicking the button on double-strikethrough text clears it outright (export strike and dstrike are both 0). |

### Screenshots of editing deductions

*C01-03 Underline type · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-03-after.webp)

*C01-06 Character spacing and scale · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-06-after.webp)

*C01-09 Emphasis mark · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-09-after.webp)

*C02-01 Alignment · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-01-after.webp)

*C02-05 Tab stops · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-05-after.webp)

*C02-06 Paragraph borders and shading · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-06-after.webp)

*C02-07 Pagination control · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-07-after.webp)

*C02-09 Asian typography · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-09-after.webp)

*C02-10 Outline level · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C02/edit/C02-10-after.webp)

*C03-01 Style inheritance chain · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-02-after.webp)

*C04-02 Chinese numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-03-after.webp)

*C04-05 Legal-style numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-05-after.webp)

*C05-05 Document grid · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-05-after.webp)

*C05-09 Text watermark and picture watermark · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-09-after.webp)

*C07-05 Diagonal header · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-05-after.webp)

*C07-06 Cell margins, vertical alignment and text direction · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents. · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-after.webp)

*C10-01 Table of contents · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-01-after.webp)

*C10-02 Caption · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-03-after.webp)

*C11-01 Footnote number format and per-page restart · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-01-after.webp)

*C11-03 Endnote position · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C11/edit/C11-03-after.webp)

*C12-01 Insertion and deletion tracked changes · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-01-after.webp)

*C12-02 Tracked formatting changes · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-02-after.webp)

*C12-05 Comments, replies and resolved · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-05-after.webp)

*C12-06 Multiple authors · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C12/edit/C12-06-after.webp)

*C13-05 Integral, summation and limit · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-05-after.webp)

*C13-06 Legacy equation object · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C14/edit/C14-01-after.webp)

*C01-01 Separate East Asian and Latin fonts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-01-after.webp)

*C01-05 Superscript and subscript, raised and lowered position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-05-after.webp)

*C01-07 Highlight and character shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-07-after.webp)

*C03-05 Direct formatting overriding styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C03/edit/C03-05-after.webp)

*C04-04 Continue numbering and restart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-04-after.webp)

*C04-06 Bullets · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C04/edit/C04-06-after.webp)

*C05-02 Margins and gutter · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-02-after.webp)

*C05-03 Section break types · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-03-after.webp)

*C05-04 Columns · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-after.webp)

*C06-01 Different first page · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-01-after.webp)

*C06-03 Link to previous section and unlink · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-06-after.webp)

*C06-07 Header border line and distance from the edge · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C06/edit/C06-07-after.webp)

*C07-01 Horizontal and vertical merging · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-after.webp)

*C07-02 Repeat header rows across pages · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-after.webp)

*C07-09 Border conflicts and cell shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-after.webp)

*C07-10 Table alignment and indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-11-after.webp)

*C08-01 In-line pictures · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-01-after.webp)

*C08-02 Wrapping style · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-02-after.webp)

*C08-05 Preset shapes with fill and line · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-05-after.webp)

*C08-08 Text box and linked text boxes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-08-after.webp)

*C08-12 VML legacy shapes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C08/edit/C08-12-after.webp)

*C09-02 Line chart and combo chart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C09/edit/C09-02-after.webp)

*C10-04 Hyperlinks and bookmarks · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C10/edit/C10-04-after.webp)

*C13-04 Matrix and piecewise function · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-after.webp)

*C01-04 Strikethrough and double strikethrough · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C01/edit/C01-04-after.webp)

## Round trip deductions (48 below full marks, 69 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#univer) | Common | Lost | Neither kind of emphasis mark is shown; the emphasis marks are lost after the round trip |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#univer) | Common | Lost | Neither the top-left diagonal line nor the backslash diagonal line in the last row is shown; the diagonal lines are lost after export. |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#univer) | Common | Lost | Only the ellipse is shown; the rectangular text box and triangle are missing, the rectangle's text overlaps the title, the rounded rectangle has no fill or border, and the dashed arrow is missing. These shapes are lost after export. |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md#univer) | Common | Lost | 界面不显示任何修订标记：删除内容消失、插入内容成为普通文字，整段删除段落不见，相当于修订被直接接受 |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#univer) | Common | Lost | 界面：红色斜体、居中缩进显示，但“这几个字改为加粗”未加粗，且没有任何格式修订标示与修订竖线 |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#univer) | Common | Lost | In export, comment parts such as comments.xml and commentsExtended.xml and the comment ranges are all lost. |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#univer) | Common | Lost | 界面：多作者修订全部不标示（删除内容消失、插入成普通文字），只剩批注范围下划线 |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#univer) | Common | Lost | Matrix correct; the piecewise function degrades to plain text “fx=x, &x≥0−x, &x<0” with the alignment marker & shown as a literal character; after the round trip the piecewise function is likewise plain text |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#univer) | Common | Lost | The definite integral and double integral degrade to plain text "01x2dx=13" and "Dfx, ydxdy", and the lower limit of lim is placed at the lower right; after the round trip the integrals likewise become plain text. |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#univer) | Common | Lost | The phonetic text is not placed above the characters but shrunk to small text together with the base text on one line (such as "pīn 拼 yīn 音"); after the round trip it is likewise expanded into small inline text and the phonetic guide is lost; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#univer) | Common | Partial | The words-only underline is drawn as a continuous line, and the red underline is shown in black; after the round trip the underline color is lost and becomes black |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#univer) | Common | Partial | Superscript and subscript are correct, but raising 3 pt and lowering 3 pt do not take effect and are shown on the baseline; after the round trip the raised and lowered positions are lost |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#univer) | Common | Partial | Distributed alignment does not take effect: the last line and the single-line short paragraph are shown left-aligned; after the round trip distributed alignment is lost and becomes left-aligned; in the edited export, "【已编辑】" appears only at the end of this probe's heading |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#univer) | Common | Partial | Left/center/right alignment and the leaders are correct; the decimal-aligned tab stop does not take effect and the numbers are laid out left-aligned; after the round trip, decimal alignment becomes left alignment. |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#univer) | Common | Partial | Punctuation compression and full-stop hanging are correct; the paragraphs with punctuation overflow off and kinsoku off are still laid out by default, with the opening bracket left at the end of the line, and the paragraph with auto adjustment off still gets spaces; after the round trip the three settings of punctuation compression, kinsoku off and auto space off are lost |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#univer) | Common | Partial | "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the Chinese in "保留样式格式" and "标题 1 + 直接格式" is not shown as bold; after the round trip it also becomes bold in Word |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#univer) | Common | Partial | 两栏、不等宽三栏栏宽与栏中分栏符正确，但两组分栏的栏间分隔线均未显示 |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#univer) | Common | Partial | 文字水印“内部资料”变成标题旁不旋转的大字压住标题，图片水印移到页面左上角、未冲蚀并压住正文 |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md#univer) | Common | Partial | Horizontal and vertical merges match Word; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading, but the font of "×" in "2 × 2" in the table is changed |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#univer) | Common | Partial | The red double line at the A2/A3 conflict is shown as a thin single line, the 25% pattern shading is not shown, and horizontal stripes are shown as solid; after export the conflict becomes a blue line, and the pattern shading and stripes are lost |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#univer) | Common | Partial | The product page screenshot captures only an enlarged part, so it cannot be judged; after export, the square, tight and through objects move to the page edge, and the positions of pictures behind text and in front of text shift |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#univer) | Common | Partial | The diagonal-hatch pattern fill displays as solid dark teal, the triangle's dashed line displays as solid, the star's double line displays as a thick single line, and the arrow shadow is missing; after export the pattern, dashes and shadow are lost |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#univer) | Common | Partial | The floating text box extends past the text area to the right edge of the page, linked text boxes do not flow on and the text overflows the left box, and the borderless text box sits on top of the body text; after export the floating text box extends past the text area |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#univer) | Common | Partial | The dashed registrations line displays as solid, the combo chart's left axis interval becomes 10 and its labels crowd together, and there is no chart frame; after the round trip the dashed registrations line becomes solid and the combo chart's axis titles overlap the ticks |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#univer) | Common | Partial | Data labels become "产品甲：(42%)" as colored text in parentheses and are all placed outside the slices, with no chart frame; after the round trip the labels become two lines "category/percentage", move outside the slices, and the font size increases |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#univer) | Common | Partial | The inline fraction is not shrunk and enlarges the line spacing, and the linear fraction 1/4 and skewed fraction 3/8 are both shown as stacked fractions; after the round trip both become stacked fractions as well; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#univer) | Ordinary | Lost | The character border is drawn as a separate small box per character and misplaced, and the red double-line border is mostly drawn as a black single line; after the round trip both character borders are lost. |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#univer) | Ordinary | Lost | Shadow, outline, engrave and emboss are all not displayed; after the round trip all four effects are lost |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#univer) | Ordinary | Lost | 行号未显示；导出后 Word 中行号丢失 |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#univer) | Ordinary | Lost | 垂直居中页与底端对齐页的内容都停在页面顶部；导出后 Word 中两页都变成顶端对齐 |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#univer) | Ordinary | Lost | Gradient, outline and shadow are all not displayed, and the arch and wave warps do not take effect, so it displays as ordinary colored bold text; the WordArt effects are lost after export |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#univer) | Ordinary | Lost | 界面：丙段只在新位置以普通文字出现，原位置与移动标记都不显示，修订被直接接受 |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md#univer) | Ordinary | Lost | 界面：插入行按普通文字显示，删除行内容消失只剩一条空行，修订标记全无 |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#univer) | Ordinary | Lost | The horizontal-in-vertical “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; horizontal in vertical is lost after the round trip |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#univer) | Ordinary | Lost | Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown either. After the round trip, combine characters is lost and becomes ordinary text. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#univer) | Ordinary | Lost | Text box vertical text and whole-section vertical text (p07) are both displayed as horizontal; after the round trip both vertical texts become horizontal |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#univer) | Ordinary | Partial | Drop cap and in margin are both shown as a large letter on a line of its own with the body below it; after the round trip the dropped letter is slightly smaller and sits higher |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#univer) | Ordinary | Partial | Conditional formatting mostly takes effect, but the Chinese text in the header row and first column is not bold and the first column has no shading on banded rows; after the round trip the first column's banded shading is lost |
| [C07-04 Nested tables](https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md#univer) | Ordinary | Partial | The two nested tables match Word; in the edited export, the font of "×" in "3 × 3" is changed |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#univer) | Ordinary | Partial | The box relative to the margin moves to the upper-right corner of the page, the boxes positioned by column and character are not placed at their anchor positions, the character box drops to after the paragraph, and the two-column layout does not place boxes by column either; after export the position of each box is offset |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#univer) | Ordinary | Partial | Crop, rotation and flip directions are correct, but the picture rotated 30° stretches its cell to the bounding box; in the edited export the font of “°” in “90°” changes |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#univer) | Ordinary | Partial | All arrowheads are missing, and the green dashed curve is shown as a solid line with a different direction; after export, the arrowheads and dashes are lost. |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#univer) | Ordinary | Partial | Maximum of the vertical axis is 10 (Word: 12), horizontal axis interval is 2, and the legend’s trendline has a dot marker; after the round trip the observed-value dots gain a dark outline |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#univer) | Ordinary | Partial | The enclosed characters are not shown at all; after the round trip the enclosures are still there, but the position of "优", "急" and "秘" relative to the enclosures shifts slightly down. |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#univer) | Ordinary | Partial | The "关闭自动加空" line still has spacing between Chinese and English; after the round trip the line is also spaced |
| [C17-03 Document properties and custom properties](https://quirekit.github.io/docx-bench/en/probes/C17-03/index.md#univer) | Ordinary | Partial | In the "已审核" row, the value "是" sinks and is cut off by the cell's bottom border; the export loses the author (dc:creator emptied) and Manager properties, while custom properties and Company are kept, and the values on the page are only cached results |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#univer) | Rare | Partial | The canvas, background color, shapes and pictures are correct, but the two connectors lack arrowheads; the arrowheads are lost after export |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#univer) | Rare | Partial | The RTL paragraph is shown left-aligned, and the word order of the Hebrew and the mixed line is scrambled; the first column of the RTL table is at the far left; after the round trip the paragraphs are correct, but the right-to-left table setting is lost and the first column moves to the far left; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph |

### Screenshots of round trip deductions

*C01-09 Emphasis mark · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p09.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p09.webp)

*C07-05 Diagonal header · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p08.webp)

*C08-12 VML legacy shapes · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p12.webp)

*C12-01 Insertion and deletion tracked changes · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p01.webp)

*C12-02 Tracked formatting changes · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p02.webp)

*C12-05 Comments, replies and resolved · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p05.webp)

*C12-06 Multiple authors · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p06.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p06.webp)

*C13-04 Matrix and piecewise function · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p04.webp)

*C13-05 Integral, summation and limit · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p05.webp)

*C14-01 Phonetic guide · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p01.webp)

*C01-03 Underline type · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p03.webp)

*C01-05 Superscript and subscript, raised and lowered position · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p05.webp)

*C02-01 Alignment · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p01.webp)

*C02-05 Tab stops · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p05.webp)

*C02-09 Asian typography · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p13.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p13.webp)

*C03-05 Direct formatting overriding styles · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p05.webp)

*C05-04 Columns · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p09.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p09.webp)

*C05-09 Text watermark and picture watermark · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p15.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p15.webp)

*C07-01 Horizontal and vertical merging · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p01.webp)

*C07-09 Border conflicts and cell shading · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p12.webp)

*C08-02 Wrapping style · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p02.webp)

*C08-05 Preset shapes with fill and line · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p05.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p05.webp)

*C08-08 Text box and linked text boxes · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p08.webp)

*C09-02 Line chart and combo chart · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p02.webp)

*C09-03 Pie and doughnut charts · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p03.webp)

*C13-01 Inline equation · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p01.webp)

*C01-08 Character border · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p08.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p08.webp)

*C01-12 Text effects · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C01/reopen/export-edited/p12.webp)

*C05-07 Line numbers · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p12.webp)

*C05-08 Page vertical alignment · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p13.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p13.webp)

*C08-10 WordArt · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p10.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p10.webp)

*C12-03 Moved tracked change · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p03.webp)

*C12-04 Table row insert and delete tracked changes · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C12/reopen/export-edited/p04.webp)

*C14-03 Horizontal in vertical · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

*C14-04 Combine characters (two lines in one) · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p04.webp)

*C14-06 Vertical text · Round trip Lost · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p03.webp)

*C02-08 Drop cap and in margin · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p12.webp)

*C03-04 Table styles and conditional formatting · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p04.webp)

*C07-04 Nested tables · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p07.webp)

*C08-03 Positioning base · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p03.webp)

*C08-04 Crop, rotate and flip · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p04.webp)

*C08-06 Freeform curve and arrow · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p06.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p06.webp)

*C09-04 Scatter chart · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C09/reopen/export-edited/p04.webp)

*C14-02 Enclosed characters · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C14/reopen/export-edited/p02.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p02.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p02.webp)

*C17-03 Document properties and custom properties · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p03.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export/p03.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C17/reopen/export-edited/p03.webp)

*C08-11 Drawing canvas · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export/p11.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C08/reopen/export-edited/p11.webp)

*C16-01 Right-to-left paragraphs and tables · Round trip Partial · Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C16/reopen/export-edited/p01.webp)

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-univer/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-univer/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-univer/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-univer/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-univer/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-univer/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-univer/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-univer/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-univer/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/docx-editor-vs-univer/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/officecli-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/univer-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
