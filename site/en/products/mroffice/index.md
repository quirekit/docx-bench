# MROffice: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/mroffice/ · zh-CN: https://quirekit.github.io/docx-bench/products/mroffice/index.md · en: https://quirekit.github.io/docx-bench/en/products/mroffice/index.md

Peer · ranked #4 by total score

- **Version tested**: 0.1.10 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: mroffice.ai
- **DOCX read/write**: Tiptap/ProseMirror editor + closed-source DOCX component
- **Project**: [https://github.com/XinaTian/MROffice](https://github.com/XinaTian/MROffice)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) | **78.8** | 70.4 | 78.8 | 100.0 | 74.6 | 59.3 | 83.3 | 0.1.10 |

every judged round-trip item is preserved (unchanged parts stay byte for byte); the review file failed to export and the edited exports of the Chinese typography and document settings files lack the edit, so those items are pending review. On display, picture bullets, linked text boxes, SECTIONPAGES and endnote position are wrong; in editing, saving failed after changing header/footer "different first page", the page-number format and inserting page numbers, judged Damaged.

Results reflect only the version tested. Later updates to MROffice are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (52 below full marks, 65 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#mroffice) | Common | Wrong | Left, center, right and decimal alignment are correct; the dot, dash and middle-dot leaders are not shown, and the underscore leader is drawn low, below the line. |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#mroffice) | Common | Wrong | Symbol and Wingdings bullets are correct (the square is small and grayish); the level 5 宋体 ● is shown as a small dot; the two picture bullets are shown as ordinary dots • |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#mroffice) | Common | Wrong | The odd-page section break does not insert a blank page: section 3 lands on even page 6 and section 4 on odd page 7, so the document is 1 page shorter than in Word. |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#mroffice) | Common | Wrong | The text watermark and picture watermark display in this section (the text watermark is small), but the text watermark spreads to every page of the other sections, including the page in C05-10 cut off by an empty header |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#mroffice) | Common | Wrong | PAGE and NUMPAGES are correct (page 3/4 of 14 pages), but SECTIONPAGES shows 14, where Word shows "this section has 2 pages" |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#mroffice) | Common | Wrong | The floating text box position is correct, but the two linked text boxes are stacked vertically instead of side by side, and the second box's text overflows the border onto the paragraph below; the borderless text box lands below the note text; bold on the first paragraph in the box is not displayed |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#mroffice) | Common | Wrong | Restart every page takes effect, but footnote numbers are shown as Arabic numerals 1, 2, 3 instead of circled digits, and the footnote text size is larger than in Word; the as-opened export is byte-identical to the original file, "【已编辑】" appears only at the end of the first line's heading, and nothing else is changed |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#mroffice) | Common | Wrong | Footnote continuation across pages takes effect, but the last body line “长脚注的引用位于本段¹，其后强制分页” is covered by the footnote area and only its upper half shows; the “(continued on next page)” is missing, and the continuation separator is a full-width long line (a short line in Word) |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#mroffice) | Common | Wrong | Section-end endnotes i, ii do not appear at the end of this section (p06 has no endnotes) and are placed at the end of the whole text together with iii |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#mroffice) | Common | Deviation | Punctuation compression, line-breaking rules (kinsoku) and auto space between Asian and Latin text are correct; the two paragraphs with "Allow punctuation to overflow the margin" off and "Control first and last characters per Chinese convention" off are still laid out by default, with the full stop left at the end of the first line |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#mroffice) | Common | Deviation | Indents of the outline-level paragraphs are correct, but the Chinese in the paragraphs is not shown bold (only the digits are bold); the Navigation pane levels cannot be checked from the page. |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md#mroffice) | Common | Deviation | Inheritance and overrides are basically correct (color, font size, 1.5-line spacing, level 3 not bold or italic); the Chinese in level 2 and in Heading 1 and the derived heading is not shown bold (only the digits are bold); font substitution: KaiTi falls back to a sans-serif (Hei) face; in the edited export, “【已编辑】” appears only at the end of this probe’s heading |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#mroffice) | Common | Deviation | Direct formatting override, centering and green are correct; the Chinese in "Keep source formatting" and "paragraph style bold + direct bold" is not shown bold; font substitution: KaiTi falls back to a SimHei-like font |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#mroffice) | Common | Deviation | "第1章 / 1.1" is generated from the heading style, and body paragraphs do not take part in numbering; the Chinese characters "第" and "章" in the numbering are not bold |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#mroffice) | Common | Deviation | The column widths of the two columns and the unequal three columns and the column break are correct, but the line between is not shown for either column group |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#mroffice) | Common | Deviation | The 28-characters-per-line character grid is correct, but the line grid does not take effect; line spacing is about half of Word's, and each page holds far more than 22 lines |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#mroffice) | Common | Deviation | Margins, vertical alignment and rotate 90°/270° take effect, but the “vertical text” cell is displayed horizontally, and “rotate 90 degrees” wraps into two columns |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#mroffice) | Common | Deviation | The red double line wins, and horizontal stripe and pattern shading are correct, but for the “no border on four sides” cell, the top and left edges it shares with adjacent cells are removed as well (Word keeps the adjacent cells’ lines) |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#mroffice) | Common | Deviation | Square, top and bottom, behind text and in front of text are correct, but tight and through wrap around the rectangular bounding box and do not follow the circular outline, and the last line of the tight paragraph is pushed to the right by the wrap area of the circle below; the bold of "【…型】" is not shown. |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#mroffice) | Common | Deviation | All VML shapes are shown, but the rectangular text box is placed below the ellipse and triangle on a new line, and the floating rounded rectangle is shown with square corners |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#mroffice) | Common | Deviation | The sectors, start angle and donut hole are correct, but both the pie chart and the donut chart lack the "category: percentage" data labels. |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#mroffice) | Common | Deviation | 12-07 补测 pages：格式修订以紫色底纹与下划线标出，段落居中与首行缩进生效；“这几个字改为加粗”未显示加粗；导出需登录，往返待补跑 |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#mroffice) | Common | Deviation | 12-07 补测 pages：四位作者的修订都显示，但颜色按类型而非按作者区分；“实施日期另行通知”加粗未显示，只有格式修订标记；导出需登录，往返待补跑 |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#mroffice) | Common | Deviation | Inline fraction, radical, subscript and baseline alignment are correct; the skewed fraction 3/8 is clearly smaller than in Word; the as-opened export is byte-identical to the original file, and 【已编辑】 appears only at the end of the first-line heading |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#mroffice) | Common | Deviation | Structure is correct, but the nested fraction 1/2 in the numerator shrinks to script size (close to body size in Word) |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#mroffice) | Common | Deviation | The bracket matrix is correct; a visible gap is inserted between the two columns of the piecewise function (Word sets "x,x ≥ 0" tight) |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#mroffice) | Common | Deviation | The content of all five controls is there; "可含加粗" in the rich text is not shown as bold, and the check box is drawn as a small colored icon instead of the ☒/☐ characters; the as-opened export is byte-for-byte identical to the original, and "【已编辑】" appears only at the end of the first heading line |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#mroffice) | Ordinary | Missing | Line numbers are not displayed |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#mroffice) | Ordinary | Wrong | Positioning relative to page, margin and paragraph is correct, but the two text boxes relative to column and relative to character do not make way for the body text and sit directly on the text (Word: square wrapping) |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#mroffice) | Ordinary | Wrong | Crop and horizontal and vertical flip are correct, but “rotate 90° and flip horizontally” is handled as rotate first then flip, so the corner colors differ from Word; the picture rotated 30° stretches its cell to the bounding box |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#mroffice) | Ordinary | Missing | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#mroffice) | Ordinary | Wrong | Gradient fill is not displayed (the first line is dark gray); the arch and wave warps take effect but with a blurry unwarped ghost layered on top, and all three lines are left-aligned instead of centered |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#mroffice) | Ordinary | Wrong | Footnote 4 continues across pages, but the last body line “较长脚注的引用⁴，其后强制分页” is covered by the footnote area and only its upper half shows; the “(continued on next page)” notice is missing, and the continuation separator is a full-width long line (a short line in Word) |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#mroffice) | Ordinary | Wrong | 带圈字符组合错误：“①②㊊”合并成一个大圈“12甲”，“③㊝”合并为“3优”，圈号尺寸与位置均与 Word 不同；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#mroffice) | Ordinary | Missing | 纵横混排的“12”“05”“AB”“2026”按普通横排显示，未旋转；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#mroffice) | Ordinary | Wrong | 双行合一的两行文字被叠印在同一行内无法辨认，括号按正文字号单行显示；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#mroffice) | Ordinary | Missing | 合并字符内容未显示（“示例单位”“合并字符示例”消失）；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#mroffice) | Ordinary | Wrong | 文本框竖排生效但文字列贴在框左侧（Word 靠右）；整节竖排（p07）按横排显示；12-07 补测：页面视图下焦点停在窗口外框，键盘输入进不了编辑器，编辑导出与原样相同，往返-编辑改记待复核（不可编辑已在编辑维度扣分） |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#mroffice) | Ordinary | Deviation | Shadow takes effect; outline is hollow only for Latin text and gray solid for Chinese; engrave and emboss are drawn with the same drop-shadow effect as the shadow |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#mroffice) | Ordinary | Deviation | Drop cap and in margin both take effect, but the dropped and hanging letters are too large and move up to cover the caption text above |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md#mroffice) | Ordinary | Deviation | The red, underline and font size of the character style are correct, but the Chinese in "emphasis character style", "underline added on top of emphasis" and "large bold" is not shown bold. |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#mroffice) | Ordinary | Deviation | Conditional formatting of header row, total row, banded rows and columns, and first column takes effect, but the Chinese in the header row and first column is not bold, the last column of table 2 is not shown italic, and extra white vertical lines appear between cells |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md#mroffice) | Ordinary | Deviation | The first line of text in the group with only a 42 pt tab stop set lands at 63 pt (the custom tab stop is ignored); the groups with the default tab character, spaces and no separator are correct |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#mroffice) | Ordinary | Deviation | Border position and color are correct, but the double line is drawn as two lines of equal thickness, without distinguishing thick-outside/thin-inside from thin-outside/thick-inside |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#mroffice) | Ordinary | Deviation | The group and nested group are complete, but the in-line group is left-aligned instead of centered, and the floating copy is placed below the anchor paragraph text (above it in Word) |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md#mroffice) | Ordinary | Deviation | Date-time formats, document properties and DOCVARIABLE are correct, but FILENAME lacks the extension (shows "C10-域与引用"; Word shows "C10-域与引用.docx"); bold in the table header is not displayed |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#mroffice) | Ordinary | Deviation | Index entries, sorting, level-2 indent and right-aligned page numbers are correct, but dot leaders are missing |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#mroffice) | Ordinary | Deviation | 12-07 补测 pages：丙段新旧位置都有标记，但按普通插入/删除样式显示（青绿下划线、红色删除线），不是 Word 的绿色双线移动样式；导出需登录，往返待补跑 |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md#mroffice) | Ordinary | Deviation | The repeating-section table content is correct, but bold in the header “姓名/职责” is not shown |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#mroffice) | Ordinary | Deviation | Text and drop-down results are correct; the check box form field ☒/☐ is clearly smaller than in Word |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md#mroffice) | Ordinary | Deviation | 主题强调色、超链接色与拉丁主题字体（Georgia/Verdana）正确，但东亚主题字体未生效：标题与正文中文未用黑体/楷体，强调色行中文未加粗；12-07 补测：文件为只读强制保护，产品拒绝输入，与 Word 行为一致，编辑导出无从判定，往返-编辑改记待复核 |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#mroffice) | Rare | Deviation | RTL paragraph direction, full stop position, the order of numbers and English in the Arabic text, and the table column order are all correct; the table cell "1 第一列" is shown as "第一列 1" (the cell paragraph is not laid out as RTL); the as-opened export is byte-for-byte identical to the original, and "【已编辑】" appears only at the end of the first heading line |

### Screenshots of display deductions

*C02-05 Tab stops · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C02/p05.webp)

*C04-06 Bullets · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C04/p06.webp)

*C05-03 Section break types · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C05/p05.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C05/p06.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C05/p07.webp)

*C05-09 Text watermark and picture watermark · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C05/p14.webp)
- ![MROffice p15](https://quirekit.github.io/docx-bench/img/mroffice/C05/p15.webp)

*C06-05 Page X of Y · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C06/p11.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C06/p12.webp)

*C08-08 Text box and linked text boxes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C08/p08.webp)

*C11-01 Footnote number format and per-page restart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C11/p01.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C11/p02.webp)

*C11-02 Long footnote continued across pages · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C11/p03.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C11/p04.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C11/p05.webp)

*C11-03 Endnote position · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C11/p06.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C11/p09.webp)

*C02-09 Asian typography · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C02/p13.webp)

*C02-10 Outline level · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C02/p14.webp)

*C03-01 Style inheritance chain · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C03/p01.webp)

*C03-05 Direct formatting overriding styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C03/p05.webp)

*C04-03 Heading numbering linked to heading styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C04/p03.webp)

*C05-04 Columns · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C05/p08.webp)

*C05-05 Document grid · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C05/p09.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C07/p12.webp)

*C08-02 Wrapping style · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C08/p02.webp)

*C08-12 VML legacy shapes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C08/p12.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C09/p03.webp)

*C12-02 Tracked formatting changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C12/p02.webp)

*C12-06 Multiple authors · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C12/p06.webp)

*C13-01 Inline equation · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C13/p01.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C13/p03.webp)

*C13-04 Matrix and piecewise function · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)

*C15-01 Content controls · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C15/p01.webp)

*C05-07 Line numbers · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![MROffice p11](https://quirekit.github.io/docx-bench/img/mroffice/C05/p11.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C08/p03.webp)

*C08-04 Crop, rotate and flip · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C08/p04.webp)

*C08-09 SmartArt · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C08/p09.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C08/p10.webp)

*C11-04 Footnote separator and continuation separator · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C11/p07.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C11/p08.webp)

*C14-02 Enclosed characters · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C14/p02.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C14/p03.webp)

*C14-04 Combine characters (two lines in one) · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C14/p05.webp)

*C14-06 Vertical text · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C14/p06.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C14/p07.webp)

*C01-12 Text effects · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C01/p12.webp)

*C02-08 Drop cap and in margin · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C02/p12.webp)

*C03-03 Character styles and linked styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C03/p03.webp)

*C03-04 Table styles and conditional formatting · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C03/p04.webp)

*C04-07 Tab and space after the number · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C04/p07.webp)

*C05-06 Page border · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C05/p10.webp)

*C08-07 Group object · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C08/p07.webp)

*C10-05 Date and document property fields · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C10/p05.webp)

*C10-08 Index · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C10/p08.webp)

*C12-03 Moved tracked change · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C12/p03.webp)

*C15-02 Repeating section content control · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C15/p02.webp)

*C15-03 Legacy form fields · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C15/p03.webp)

*C17-04 Theme · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C17/p04.webp)

*C16-01 Right-to-left paragraphs and tables · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C16/p01.webp)

## Editing deductions (26 below full marks, 48 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#mroffice) | Common | Damaged | Ctrl+Space does nothing; Home → Clear Formatting clears the direct formatting together with the "Heading 1" paragraph style (pStyle disappears from the export); reapplying Heading 1 from the style gallery gives direct formatting with the built-in look |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#mroffice) | Common | Preserved only | The Define New Multilevel List dialog (checked level by level, levels 1-3), the list style dialog and the right-click menu have no "Legal style numbering" option; as-opened export has isLgl.; Export check: Level 2 is still in legal form (isLgl) |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#mroffice) | Common | Damaged | Double-click the header, type text at the end of the line, and clear "Different First Page" under Header and Footer: the first page then shows the non-first-page header, correct on screen. After that, saving the document fails (sectionStoryGraph is not a valid closed section story graph) and it cannot be exported. Export works normally when only the header text is edited. |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#mroffice) | Common | Damaged | In the section 1 footer, use Header and Footer → Page Number → Format Page Numbers… to change the number format from I, II, III to 1, 2, 3 and set the start number to 5; the dialog completes. After the change, however, saving the document fails (invalid sectionStoryGraph), and exporting with this item alone also fails. |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#mroffice) | Common | Damaged | Press Enter in the footer and type "第 ", then Page Number → Insert Page Number and Page Number → Total Pages; the page shows "第 9页 共 14页". Saving afterwards, however, reports "Save conflict / Collaboration state must be reconciled", and exporting with this item alone also fails. |
| [C01-02 Font size and Chinese size names](https://quirekit.github.io/docx-bench/en/probes/C01-02/index.md#mroffice) | Common | Partial | Neither the font size box nor the font size list in the font dialog has Chinese size names such as "小四" (Small 4); typing "小四" has no effect and only 12 can be typed; then typing 20 takes effect, and export is 20 pt. |
| [C03-01 Style inheritance chain](https://quirekit.github.io/docx-bench/en/probes/C03-01/index.md#mroffice) | Common | Partial | In the Styles pane "In document" page, modifying "inheritance level 2": the style base is grayed out and wrongly shown as Normal, the single font box writes a CSS font string into rFonts, no change is visible at level 3, and a "File problem" message pops up after the modification |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md#mroffice) | Common | Partial | In the Styles pane "All" page, modifying Normal to a 12 pt font size takes effect (exported sz 24), but in the modify dialog spacing before/after and the "Paragraph…" button are grayed out, with a message that the DOCX style graph is preserved faithfully, so the paragraph spacing of the Normal style cannot be changed; Export check: Normal style font size 21→24, spacing after none→none; the sample paragraph's actual font size is 24, spacing after None (only one item was changed) |
| [C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md#mroffice) | Common | Partial | Press Enter at the end of a level-2 item, type a new item and press Tab to demote it to level 3; the page shows 1.1.1 and the following numbers shift. Export, however, moves the new item and the items after it to a new numId 15 and a separate abstract numbering, so the numbering in Word may break and renumber. |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#mroffice) | Common | Partial | The Design → Watermark dialog can change the text watermark to “机密文件”, but it is a document-level setting, so the export writes that text watermark into all headers and also overlays text on the picture-watermark pages; the picture watermark cannot be selected by click, double-click or right-click in header mode, so it cannot be edited; Export check: Text watermark ['内部资料']→['机密文件']; the picture page still has the picture watermark and has a text watermark overlaid on it |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#mroffice) | Common | Partial | The header table cell can be changed to “公开（已改）” and exported; the header picture is rendered as an undraggable part at the end of the paragraph, clicking shows only resize handles, and neither dragging nor cutting can move it |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#mroffice) | Common | Partial | The text in the diagonal-header cell can be edited directly; the "Diagonal Down Border" in the table border menu and the Borders and Shading dialog only draws the diagonal line again (exported tl2br becomes 1.5 pt), and there is no separate entry to remove it; the only way is to apply "No Border" to the cell and then "Outside Borders", which gives tl2br nil in the export, but the line weight of the four borders changes to 1.5 pt |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#mroffice) | Common | Partial | Table Layout → Insert → Insert Right works, but spans in irregular rows are widened (3-2 and 4-1 span 3 columns, 5-2 spans 4 columns); the Delete Cells dialog says “The table has merged cells, so cells cannot be moved”, and neither shift left nor shift up can be selected, so only a whole row or column can be deleted, not a single cell; Export check: Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#mroffice) | Common | Partial | After selecting the square-wrapped picture, Picture → Wrap Text changed it to top and bottom and the picture was dragged; the body text reflows accordingly; but after switching the wrapping the picture jumps away from its original position, and the exported vertical offset (about 3.5 cm) does not match the actual drag distance |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#mroffice) | Common | Partial | After selecting the text box border, the shape outline changed to red, and the export ln is FF0000; when explored on its own, clicking text inside the box can enter the text box for typing, but in the full run four clicks on the text in the box all put the cursor in the wrapping body text (once text was typed into the body), so typing in the box is unstable, and the export did not get the new text in the box; Export check: Text boxes 4→4; text changes 0, border changes 1 |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#mroffice) | Common | Partial | Format → Format Pane → Fill & Line can change the "访问量" series line to red, and the exported ln is FF0000; in the same pane, after changing the data marker type from circle to diamond, the export is still circle, so the marker change did not take effect; Export check: Lines with changed color ['访问量'], lines with changed markers none |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#mroffice) | Common | Partial | Edit data changed the first pie slice from 42 to 60; Add Chart Element → Data Labels → Outside End changed the label position; the exported value is 60 and dLblPos is outEnd; after choosing the position, the label content changes from “category: percentage” to the value (showVal=1); Export check: Series with changed values ['占比'], series with changed data labels: none |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#mroffice) | Common | Partial | References → Insert Caption can insert a "表" caption above the table, and the following captions shift accordingly (the original 表 2-3 becomes 表 2-4); but "Include chapter number" in the dialog cannot be checked (it prompts to enable heading numbering first), so the new caption can only be "表 3 新增表", exported as SEQ 表 \* Arabic with no chapter number. |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#mroffice) | Common | Partial | References → Insert Cross-reference can insert a "heading text" reference, exported as REF bookmark \h; after the referenced heading is changed to "范围调整", the new reference updates on the page, but in export the result is still the old text "范围", and select-all F9 does not update the existing REF fields either. |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#mroffice) | Common | Partial | After dragging to select to "第二处引用" and using References → Insert Footnote, the new footnote on the page is numbered 2 and later ones shift; Footnote and Endnote settings change the number format to a, b, c and keep restart every page, and the exported numFmt lowerLetter is correct; but in the export the new footnote's reference points to an empty footnote (id 13), the text lands in id 14 which has no reference, and the format list lacks the original's circled digits; Export check: Footnote references 5→6 (with an empty footnote); number format decimalEnclosedCircleChinese→lowerLetter; the new footnote is empty |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#mroffice) | Common | Partial | References → Insert Endnote inserts a new endnote reference in the body, but the cursor does not enter the endnote area, text typed afterwards lands in the body, and the new endnote content in export is empty; the Footnote and Endnote settings dialog can switch the endnote position between "end of section / end of document", and after changing to end of document, export endnotePr pos is docEnd.; Export check: Endnote references 2→3 (with an empty endnote); position sectEnd→docEnd; the position is not end of section; the new endnote is empty. |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md#mroffice) | Common | Partial | Review tab: place the cursor in the inserted "周四" and click Accept Current Change, and in the deleted "两天" click Reject Current Change; both tracked-change marks disappear and the text is kept as expected; the other tracked changes are unaffected.; Export check: Accepted insertions ['周四', '请各部门提前十分钟到场', '这是整段插入的新段落'], rejected (restored) deletions ['两天']; tracked changes remaining: 0; no tracked-change marks remain in the export, and the other tracked changes were accepted together or lost. |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#mroffice) | Common | Partial | Review → Show Markup → Specific People can check only "Reviewer 甲", and then the "Accept" drop-down → Accept All Changes Shown accepts 甲's body insertions and deletions (including whole-paragraph insertion/deletion), while the changes of 乙 and 丙 are kept; but 甲's whole-row table insertion is not accepted, and in export that row's trPr still has 甲's w:ins. |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#mroffice) | Common | Partial | The numerator x+1 can be changed directly to x+2; a degree cannot be added to the radical in place, and the only way is to replace it with the Equation → Structure → Radical → degree radical template and re-enter 3 and x+y; the exported m:deg is 3 |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#mroffice) | Common | Partial | In Print Layout this file stays in “Draft preview” and cannot be edited, so it has to be switched to Web Layout; after switching, clicked the pinyin of “长” → Home → Phonetic Guide, changed the pinyin to cháng and the size from 5 to 8 pt, and the interface updates immediately; the export has w:rt cháng and hps=16, and the other pinyin is unchanged |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#mroffice) | Common | Partial | Typed at the end of the plain-text control, chose “选项三” in the drop-down list, chose “北区” in the combo box, changed the date control to 20 March, and clicked the unchecked check box to check it; all display correctly, and the sdt values of the first four are correct in the export; but the checked check box exports w14:checked=1 with an empty sdtContent, and ☒ is written outside the control as ordinary text; Export check: Reflected 3/4: text, drop-down item, date; export defect: check box content is empty. |

### Screenshots of editing deductions

*C03-05 Direct formatting overriding styles · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-05-after.webp)

*C04-05 Legal-style numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-05-after.webp)

*C06-01 Different first page · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-01-after.webp)

*C06-04 Page number format and restart · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-05-after.webp)

*C01-02 Font size and Chinese size names · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C01/edit/C01-02-after.webp)

*C03-01 Style inheritance chain · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-01-after.webp)

*C03-02 Document defaults and the Normal style · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C03/edit/C03-02-after.webp)

*C04-01 Multilevel list · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C04/edit/C04-01-after.webp)

*C05-09 Text watermark and picture watermark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-09-after.webp)

*C06-06 Pictures, tables and floating objects in headers · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C06/edit/C06-06-after.webp)

*C07-05 Diagonal header · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-05-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-after.webp)

*C08-02 Wrapping style · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-02-after.webp)

*C08-08 Text box and linked text boxes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C08/edit/C08-08-after.webp)

*C09-02 Line chart and combo chart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C09/edit/C09-03-after.webp)

*C10-02 Caption · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C10/edit/C10-03-after.webp)

*C11-01 Footnote number format and per-page restart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-01-after.webp)

*C11-03 Endnote position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C11/edit/C11-03-after.webp)

*C12-01 Insertion and deletion tracked changes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-01-after.webp)

*C12-06 Multiple authors · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C12/edit/C12-06-after.webp)

*C13-03 Fraction, radical, superscript/subscript · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-03-after.webp)

*C14-01 Phonetic guide · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C14/edit/C14-01-after.webp)

*C15-01 Content controls · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C15/edit/C15-01-after.webp)

## Round trip deductions (0 below full marks, 112 full marks)

No deductions.

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-mroffice/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-mroffice/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-mroffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-mroffice/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-mroffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
