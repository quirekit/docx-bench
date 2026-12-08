# OfficeCLI: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/officecli/ · zh-CN: https://quirekit.github.io/docx-bench/products/officecli/index.md · en: https://quirekit.github.io/docx-bench/en/products/officecli/index.md

Peer · ranked #11 by total score

- **Version tested**: 1.0.163 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: brew / npm command line
- **DOCX read/write**: Command-line read/write, no editing UI
- **Project**: [https://github.com/iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) | **68.6** | 47.0 | 83.6 | 100.0 | 47.9 | 45.3 | 33.3 | 1.0.163 |

no editing interface; display comes from its HTML preview, with many errors in sections, page numbers, footnotes, columns and chart labels (display 47.0). Command-line edits and export are stable, and round trip preserves everything.

Results reflect only the version tested. Later updates to OfficeCLI are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (84 below full marks, 33 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#officecli) | Common | Wrong | Expanded and condensed take effect; scale 200% and 50% do not take effect and are shown at 100% |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#officecli) | Common | Wrong | Highlight and gray shading are correct; pattern shading is not shown |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md#officecli) | Common | Wrong | The 24 pt spacing after the previous paragraph and the 12 pt spacing before the next paragraph are not merged but added (spacing about 52 pt, Word about 39 pt); the paragraph spacing with 12 pt after is also too large |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#officecli) | Common | Wrong | Leaders are correct; the positions of the left-aligned and centered tab stops are shifted right, and the decimal tab stop does not take effect |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#officecli) | Common | Wrong | The three paragraphs in the same box merge correctly; the three paragraphs with a between line are drawn as three separate boxes, and two paragraphs with different indents have overlapping box lines. |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#officecli) | Common | Wrong | Punctuation compression is extended to all punctuation; the full stop does not hang outside the line end; the full stop in the kinsoku-off paragraph does not land at the start of a line; no space is added automatically between Asian and Latin text or between Chinese and digits |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#officecli) | Common | Wrong | "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the Chinese in "保留样式格式" is not shown as bold |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#officecli) | Common | Wrong | The odd/even section itself falls on the correct odd or even page, but every section break in the document is treated as an odd-page break, adding blank pages before each section (p04, p06, p11, p14, etc.), 27 pages in total. |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#officecli) | Common | Wrong | The column range is scrambled: the heading and caption paragraphs are placed in the first column, the equal-width two columns are nested on the right side of the page and then split again; the unequal three columns start on a new page |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#officecli) | Common | Missing | The document grid does not take effect: line spacing is tightened and character spacing follows ordinary layout |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#officecli) | Common | Wrong | The text watermark "内部资料" appears on all pages before this section, and the picture watermark page (p25) has neither the picture watermark nor the text watermark |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#officecli) | Common | Wrong | Front matter page numbers are shown as 9, 10, 11 instead of I, II, and the body shows "- 12 -" and "- 13 -"; both the Roman numerals and the restart fail |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#officecli) | Common | Wrong | The embedded picture and table are correct, but the floating picture at the top right lands outside the right edge of the page, with only a strip showing. |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#officecli) | Common | Wrong | gridBefore is ignored: rows 2 and 4 are left-aligned to the first column, and the cells are misplaced as a whole |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#officecli) | Common | Wrong | The two pictures behind text and in front of text jump to the top of the page and cover the heading and the first paragraph |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#officecli) | Common | Wrong | The eight shapes are stacked vertically in one column; the five-pointed star, heart and cloud are shown as rectangles, and the arrow has no shadow |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#officecli) | Common | Wrong | The floating text box is correct, but linked text boxes do not flow on and the text overflows the left box, and the borderless text box is placed on the same line as the note text |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#officecli) | Common | Missing | No VML shape is rendered; only the text inside them remains. |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#officecli) | Common | Wrong | The secondary axis of the combo chart shows decimals such as 0.1 and 0.2 instead of percentages and its labels are clipped, the line data points sit on category boundaries instead of the column centers, the legend shows the line as a color block, and the chart has no outer border |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#officecli) | Common | Wrong | Neither the pie nor the doughnut chart has “category: percentage” data labels, legend text wraps one character per line vertically, and there is no chart outer border |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#officecli) | Common | Wrong | In the preview the same set of footnotes appears more than ten times, numbered with Arabic numerals and not restarted per page (page 2 shows 4, 5); the preview has 47 pages, mostly blank; saved unchanged in the round trip, and 【已编辑】 appears only in the first paragraph |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#officecli) | Common | Wrong | The long footnote is not continued across pages and is repeated several times as a whole after the body text, with no continuation separator or “(continued on next page)”; the probe heading and the body are split over different pages with many blank pages in between |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#officecli) | Common | Wrong | Section-end endnotes i, ii are not placed at the end of this section and are piled up at the end of the document together with endnote iii |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#officecli) | Common | Deviation | Line style and red are correct, but the words-only underline is drawn as a continuous line; the underline is offset in height at the boundary between Asian and Latin text |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#officecli) | Common | Deviation | Dot-type emphasis marks are drawn above the characters (Word: below), and comma-type are correct |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#officecli) | Common | Deviation | All alignments take effect; distributed alignment breaks English into letters on the last line to stretch it letter by letter; single line spacing is tight (see C02-03); in the edited export, "【已编辑】" appears only at the end of this probe's heading. |
| [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md#officecli) | Common | Deviation | 1.5 lines, 2.5 lines, at least and exactly are correct; single line spacing is about 13 pt and does not use the 15.6 pt from the document grid |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#officecli) | Common | Deviation | Indent is correct and Chinese bold is correct, but uneven paragraph spacing appears between levels; Navigation pane levels cannot be checked from the page |
| [C04-01 Multilevel list](https://quirekit.github.io/docx-bench/en/probes/C04-01/index.md#officecli) | Common | Deviation | Numbering is correct, but the indents at each level are smaller than in Word, and the tab after the number is shown as a narrow space, so the text is not aligned; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#officecli) | Common | Deviation | Number format is correct, but level 1 extends into the left margin, the indents of each level differ from Word, and a narrow space follows the number |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#officecli) | Common | Deviation | Heading numbers are generated correctly, but the number is not bold, the font differs, and the gap after the number is wider |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#officecli) | Common | Deviation | Legal-style numbering is correct, but level 1 extends into the left margin and the level-2 number is indented, unlike Word's positions |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#officecli) | Common | Deviation | Symbol-font bullets are correct; picture bullets are about three times the size in Word and enlarge the line spacing of their lines |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#officecli) | Common | Deviation | Top, bottom and right margins take effect, but the 1 cm gutter is not counted, and the body text starts at 2.8 cm from the left |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#officecli) | Common | Deviation | First-page and non-first-page headers are correct, but the footer on page 2 wrongly shows the next section’s “偶数页页脚 第 2 页” (empty in Word); in the edited export, “【已编辑】” appears only at the end of the first paragraph heading |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md#officecli) | Common | Deviation | Odd/even headers and footers alternate correctly, but there is an extra blank page before the section and page numbers do not start at 1 (shown as page 3/4/5). |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#officecli) | Common | Deviation | All three fields take effect, but because page numbers do not restart and there are extra blank pages, it shows "page 14/15/16 of 20", while Word shows "page 3/4 of 14" |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#officecli) | Common | Deviation | Margins and vertical alignment are correct, but vertical text is displayed horizontally, rotate 270° has the same direction as 90°, and the column width also differs from Word |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#officecli) | Common | Deviation | The red double line at the A2/A3 conflict is shown as a thin single line, the 25% pattern shading is not shown, and horizontal stripes are shown as solid |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#officecli) | Common | Deviation | Left indent, centered and right-aligned are correct; the negative indent does not take effect and the table does not extend into the left page margin. |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#officecli) | Common | Deviation | Neither chart has a chart border, axis text is clearly too small, the bar chart's vertical axis category names are truncated ("1季度") and the legend order is reversed to 华北, 华南, 华东; round trip saves as opened, and "【已编辑】" appears only in the first paragraph |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#officecli) | Common | Deviation | The table of contents leader displays as a solid line instead of dotted, the space between number and heading text is missing ("1概述"), and entry line spacing is larger; round trip saves as opened, and "【已编辑】" appears only in the first paragraph |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md#officecli) | Common | Deviation | The HTML preview shows insertions underlined and deletions struck through, but insertions are green and deletions red (colored by type, not by author), with no change bars; round trip saves as opened, and "【已编辑】" appears only in the first paragraph |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#officecli) | Common | Deviation | Character formatting changes are marked with a dotted underline, but paragraph formatting changes have no mark at all and no change bar. |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#officecli) | Common | Deviation | Comments are shown only as highlights and icons, content is visible only on hover, replies do not form threads, and the resolved state is not shown. |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#officecli) | Common | Deviation | Tracked changes are colored by type rather than by author (the author appears only in the hover tip), and comments show only an icon |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#officecli) | Common | Deviation | The linear fraction 1/4 and the skewed fraction 3/8 are both shown as stacked fractions (HTML preview, equations use font substitution); in the edited export, “【已编辑】” appears only at the end of the first paragraph heading |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#officecli) | Common | Deviation | Structure is correct, but the spacing between the three equations is clearly too large, and the nested fraction 1/2 shrinks to script size (font substitution) |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#officecli) | Common | Deviation | Matrix correct; the left brace of the piecewise function is not stretched to two lines and stays single-line size |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#officecli) | Common | Deviation | All structures are present, but the integral and summation signs are not enlarged, the integral limits are positioned differently from Word, and the spacing between equations is large |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#officecli) | Common | Deviation | The content of all five controls is there, but "可含加粗" in the rich text is not shown as bold; the check box character is slightly small; in the edited export, "【已编辑】" appears only at the end of the first heading paragraph |
| [C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md#officecli) | Ordinary | Wrong | Theme colors are correct, the theme heading font is not resolved, and the preview directly shows Times New Roman |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#officecli) | Ordinary | Wrong | The drop cap is correct; the in-margin first letter is shown as dropped inside the body and does not extend into the left page margin |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md#officecli) | Ordinary | Wrong | Number position and hanging indent are both wrong: with the tab suffix the numbers shift right and wrapped lines do not align with the text, and with the “no separator” suffix the numbers are far from the left margin |
| [C05-10 Page background color](https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md#officecli) | Ordinary | Missing | The light yellow page background is not shown; the export keeps w:background FFF2CC |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#officecli) | Ordinary | Wrong | The box relative to the margin moves to the upper part of the page, the boxes relative to the column and paragraph are placed into the left column, and the box relative to the page goes outside the left edge of the page and is clipped |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#officecli) | Ordinary | Wrong | The freeform curve and connector are shown as rectangular boxes, the arrowheads are missing, and the shapes are stacked vertically |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#officecli) | Ordinary | Wrong | The nested groups (arrow and five-pointed star) in the two groups are missing, and the body text layout below the floating copy is disordered |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#officecli) | Ordinary | Missing | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示，也未保留占位高度 |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#officecli) | Ordinary | Wrong | The first row shows the gradient, but the arch and wave warps do not take effect, and the last two rows are ordinary bold text |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#officecli) | Ordinary | Wrong | The first index entry “表格 2, 6” is pushed to the right end of the line and preceded by a whole line of leader; all leaders are displayed as solid lines instead of dotted |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#officecli) | Ordinary | Wrong | Footnotes are stacked repeatedly in the preview, the long footnote 4 is not continued, and there is no continuation separator or “(continued on next page)” |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#officecli) | Ordinary | Missing | The enclosed characters are not shown at all. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#officecli) | Ordinary | Missing | Horizontal in vertical does not take effect and is shown as ordinary horizontal text |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#officecli) | Ordinary | Missing | Combine characters (two lines in one) does not take effect: the text is shown on a single line and the brackets are not shown either. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#officecli) | Ordinary | Missing | The content of the combined characters is not shown. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#officecli) | Ordinary | Wrong | Text box vertical text is correct, but whole-section vertical text (p07) is displayed as horizontal |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md#officecli) | Ordinary | Missing | Only the header row is shown; the three member rows in the repeating section (成员一 to 成员三) are all missing; the bold of the header "姓名/职责" is not shown either. |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#officecli) | Ordinary | Deviation | The border breaks into two boxes at the boundary between Asian and Latin text, and the red double-line box is drawn as a single line |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#officecli) | Ordinary | Deviation | Shadow and outline take effect; engrave and emboss are both drawn as a light drop shadow similar to the shadow, unlike Word’s offset effect |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md#officecli) | Ordinary | Deviation | The red, underline and font size of the character style are correct, but the Chinese in "emphasis character style", "underline added on top of emphasis" and "large bold" is not shown bold; the linked style "Heading 2" bold is correct. |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#officecli) | Ordinary | Deviation | Conditional formatting all takes effect, and the header row and first column are bold correctly, but each row is more than twice the height of Word's |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#officecli) | Ordinary | Deviation | The border is displayed as a thin line against the paper edge, so the thick-thin double line and the 24 pt distance from the page edge do not match; an extra blank page with a border appears before this section |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#officecli) | Ordinary | Deviation | Line numbers take effect, but the paragraph with line numbers suppressed is also numbered, and the numbers are not aligned with the body lines |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md#officecli) | Ordinary | Deviation | Row 2 moves whole to the next page correctly, but row 3, which may split across pages, also moves whole to the next page and does not split |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#officecli) | Ordinary | Deviation | Crop and rotation/flip directions are correct, but the picture rotated 30° crosses the top border of the table |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#officecli) | Ordinary | Deviation | The horizontal axis ticks are 0, 1.9, 3.8, 5.6, 7.5 (Word: integers 0 to 8), the legend observed values are shown with line markers, and there is no chart frame |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#officecli) | Ordinary | Deviation | The moved paragraph 丙 is marked at both start and end, but is shown in the ordinary insertion/deletion style (single underline, single strikethrough, red and green) rather than Word’s move style |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#officecli) | Ordinary | Deviation | The selected check box is shown as a smaller ☑ rather than ☒, and the unchecked box is also small; the text and drop-down types are correct |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#officecli) | Ordinary | Deviation | Automatic spacing between Chinese and English does not take effect ("Word测试2026年版本v1.2") |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md#officecli) | Ordinary | Deviation | Theme colors are correct, but theme fonts do not take effect: the Latin text in the body is in a serif font instead of Verdana, the accent color line is not bold, and line spacing is too tight |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#officecli) | Rare | Wrong | The canvas displays as one large blue "开始" rectangle, and the other shapes, connectors and the picture are missing |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#officecli) | Rare | Deviation | Paragraph and table directions are correct, but the table cell "1 第一列" displays as "第一列 1" and row height is larger; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md#officecli) | Rare | Deviation | Glyph composition is correct and Thai breaks lines at word boundaries; line spacing is tight, and the top line of the Devanagari presses into the Chinese on the line above. |

### Screenshots of display deductions

*C01-06 Character spacing and scale · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C01/p06.webp)

*C01-07 Highlight and character shading · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C01/p07.webp)

*C02-04 Spacing before and after · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C02/p04.webp)

*C02-05 Tab stops · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C02/p05.webp)

*C02-06 Paragraph borders and shading · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C02/p06.webp)

*C02-09 Asian typography · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C02/p13.webp)

*C03-05 Direct formatting overriding styles · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C03/p05.webp)

*C05-03 Section break types · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C05/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C05/p07.webp)

*C05-04 Columns · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C05/p12.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C05/p13.webp)

*C05-05 Document grid · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C05/p15.webp)

*C05-09 Text watermark and picture watermark · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C05/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C05/p02.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C05/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C05/p04.webp)

*C06-04 Page number format and restart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C06/p09.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C06/p10.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C06/p11.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C06/p12.webp)

*C06-06 Pictures, tables and floating objects in headers · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![OfficeCLI p17](https://quirekit.github.io/docx-bench/img/officecli/C06/p17.webp)
- ![OfficeCLI p18](https://quirekit.github.io/docx-bench/img/officecli/C06/p18.webp)

*C07-11 Irregular table · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C07/p16.webp)

*C08-02 Wrapping style · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C08/p02.webp)

*C08-05 Preset shapes with fill and line · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C08/p05.webp)

*C08-08 Text box and linked text boxes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C08/p08.webp)

*C08-12 VML legacy shapes · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C08/p12.webp)

*C09-02 Line chart and combo chart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C09/p02.webp)

*C09-03 Pie and doughnut charts · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C09/p03.webp)

*C11-01 Footnote number format and per-page restart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C11/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C11/p02.webp)

*C11-02 Long footnote continued across pages · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C11/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C11/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C11/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C11/p06.webp)

*C11-03 Endnote position · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![OfficeCLI p25](https://quirekit.github.io/docx-bench/img/officecli/C11/p25.webp)
- ![OfficeCLI p47](https://quirekit.github.io/docx-bench/img/officecli/C11/p47.webp)

*C01-03 Underline type · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C01/p03.webp)

*C01-09 Emphasis mark · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C01/p09.webp)

*C02-01 Alignment · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C02/p01.webp)

*C02-03 Line spacing · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C02/p03.webp)

*C02-10 Outline level · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C02/p14.webp)

*C04-01 Multilevel list · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C04/p01.webp)

*C04-02 Chinese numbering · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C04/p02.webp)

*C04-03 Heading numbering linked to heading styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C04/p03.webp)

*C04-05 Legal-style numbering · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C04/p05.webp)

*C04-06 Bullets · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C04/p06.webp)

*C05-02 Margins and gutter · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C05/p05.webp)

*C06-01 Different first page · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C06/p01.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C06/p02.webp)

*C06-02 Different odd and even · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C06/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C06/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C06/p05.webp)

*C06-05 Page X of Y · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C06/p14.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C06/p15.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C06/p16.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C07/p11.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C07/p14.webp)

*C07-10 Table alignment and indent · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C07/p15.webp)

*C09-01 Column chart and bar chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C09/p01.webp)

*C10-01 Table of contents · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C10/p01.webp)

*C12-01 Insertion and deletion tracked changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C12/p01.webp)

*C12-02 Tracked formatting changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C12/p02.webp)

*C12-05 Comments, replies and resolved · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C12/p05.webp)

*C12-06 Multiple authors · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C12/p06.webp)

*C13-01 Inline equation · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C13/p01.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C13/p03.webp)

*C13-04 Matrix and piecewise function · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C13/p04.webp)

*C13-05 Integral, summation and limit · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C13/p05.webp)

*C15-01 Content controls · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C15/p01.webp)

*C01-13 Theme fonts and theme colors · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C01/p13.webp)

*C02-08 Drop cap and in margin · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C02/p12.webp)

*C04-07 Tab and space after the number · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C04/p07.webp)

*C05-10 Page background color · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![OfficeCLI p27](https://quirekit.github.io/docx-bench/img/officecli/C05/p27.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C08/p03.webp)

*C08-06 Freeform curve and arrow · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C08/p06.webp)

*C08-07 Group object · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C08/p07.webp)

*C08-09 SmartArt · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C08/p09.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![OfficeCLI p10](https://quirekit.github.io/docx-bench/img/officecli/C08/p10.webp)

*C10-08 Index · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C10/p08.webp)

*C11-04 Footnote separator and continuation separator · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![OfficeCLI p26](https://quirekit.github.io/docx-bench/img/officecli/C11/p26.webp)
- ![OfficeCLI p27](https://quirekit.github.io/docx-bench/img/officecli/C11/p27.webp)
- ![OfficeCLI p28](https://quirekit.github.io/docx-bench/img/officecli/C11/p28.webp)
- ![OfficeCLI p29](https://quirekit.github.io/docx-bench/img/officecli/C11/p29.webp)

*C14-02 Enclosed characters · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C14/p02.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C14/p03.webp)

*C14-04 Combine characters (two lines in one) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C14/p05.webp)

*C14-06 Vertical text · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C14/p06.webp)

*C15-02 Repeating section content control · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C15/p02.webp)

*C01-08 Character border · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![OfficeCLI p08](https://quirekit.github.io/docx-bench/img/officecli/C01/p08.webp)

*C01-12 Text effects · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C01/p12.webp)

*C03-03 Character styles and linked styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C03/p03.webp)

*C03-04 Table styles and conditional formatting · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C03/p04.webp)

*C05-06 Page border · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C05/p16.webp)
- ![OfficeCLI p17](https://quirekit.github.io/docx-bench/img/officecli/C05/p17.webp)

*C05-07 Line numbers · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![OfficeCLI p19](https://quirekit.github.io/docx-bench/img/officecli/C05/p19.webp)

*C07-03 Rows breaking across pages and not breaking · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C07/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C07/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C07/p07.webp)

*C08-04 Crop, rotate and flip · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C08/p04.webp)

*C09-04 Scatter chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C09/p04.webp)

*C12-03 Moved tracked change · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C12/p03.webp)

*C15-03 Legacy form fields · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C15/p03.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C16/p02.webp)

*C17-04 Theme · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C17/p04.webp)

*C08-11 Drawing canvas · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C08/p11.webp)

*C16-01 Right-to-left paragraphs and tables · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C16/p01.webp)

*C16-03 Complex scripts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C16/p03.webp)

## Editing deductions (20 below full marks, 54 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#officecli) | Common | Unavailable | The product’s own HTML preview does not show the document grid (Display dimension is Missing), and it was opened to confirm with no modification made; sections also have no characters-per-line or lines-per-page properties, only the document-level docGrid.linePitch/charSpace; Export check: Converted to 28 characters per line and 22 lines per page, same as the original file |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md#officecli) | Common | Damaged | set picture width/height resizes successfully; replacing the picture with set src deletes relationship rId4, which is shared by 5 other pictures, so all in-line small pictures and floating pictures (square, top and bottom, etc.) lose their images, and validate reports that rId4 does not exist; Export check: Picture 1 is lost (no picture content) |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#officecli) | Common | Damaged | set picture wrap=topandbottom changes to top and bottom wrapping successfully; moving the picture with set hPosition=6cm does not remove the existing hAlign, so positionH contains both align and posOffset, which violates the schema (validate reports an error), and hAlign cannot be set |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#officecli) | Common | Unavailable | The product’s own HTML preview does not render VML shapes (Display dimension is Missing), and it was opened to confirm with no modification made; VML shapes can only be read through the generic path and have no properties such as fill color; Export check: Shapes 5→5; new fill colors: none; VML position styles changed: none (XML comparison only). |
| [C02-04 Spacing before and after](https://quirekit.github.io/docx-bench/en/probes/C02-04/index.md#officecli) | Common | Partial | set paragraph spaceBefore=12pt, spaceAfter=10pt is overridden by the existing line-based values and has no effect; there is no command to clear beforeLines/afterLines, so the only way is set spaceBeforeLines/spaceAfterLines=0, after which the product's own preview lays out with spacing before and after at 0 |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#officecli) | Common | Partial | There is no "Clear Formatting" command, and color/size cannot be set empty either (color=auto only writes another override value); the only way is to edit the source: raw-set deletes the w:rPr of each run in the paragraph, restoring the Heading 1 style |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#officecli) | Common | Partial | set /watermark text=保密资料 changes the text watermark; remove /watermark deletes the text watermark and the picture watermark together, and the picture watermark has no separate path, so the source must be changed: raw-set /header[1] deletes the run containing w:pict |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md#officecli) | Common | Partial | set cell colspan=1 splits the "2 columns merged horizontally" cell (adding an empty cell), and set colspan=2 merges B5 and C5; the merge directly discards the text "C5" of the merged cell, which Word would keep |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md#officecli) | Common | Partial | set each cell's width changes the column widths (tblGrid is synchronized), and set table layout=autofit switches to autofit to contents; the table width does not accept auto and can only be written as width=0, and the column widths still keep their original values |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#officecli) | Common | Partial | set table align=right changes only tblPr, and the w:jc=center carried by each row still takes effect; only set tr rowAlign=right row by row (not listed as settable in help) really right-aligns; set table indent=1200 changes the left indent |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#officecli) | Common | Partial | remove tc deletes one cell in row 2 successfully; add --type column can only append a column at the end (inserting in the middle is rejected because of cells spanning columns), the new cells in rows 2 and 5 with gridAfter are placed before the trailing blank cell, so column positions are scrambled and widths are uneven |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#officecli) | Common | Partial | For the rectangle with text, /body/textbox[6] set fill/line.style/line.color changes the fill and dashes and add run enters text; the five-pointed star (/body/shape[1]) can change fill and line type, but add text to a shape without text writes a w:p that violates the schema (validate reports an error), so text cannot be entered in it |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#officecli) | Common | Partial | set series values= changes the sector values (workbook synchronized); set /chart[5] labelPos=inEnd, labelfont=12:C00000 can change label position and font, but set dataLabels=category,value is written only at the chart-group level and is overridden by the series' own "category: percentage", so the label content cannot be changed; series-level dataLabels is not supported |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#officecli) | Common | Partial | add paragraph style=2 adds a level 2 heading; after refresh (no Word on macOS, so the HTML fallback is used) rebuilds the table of contents, the new entry appears; but the rebuilt table of contents loses heading numbers, dotted leaders and page numbers |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#officecli) | Common | Partial | After add paragraph style=a3, add --type field styleref/seq builds a new caption "图 X-Y"; refresh (no Word, HTML fallback) does not compute SEQ/STYLEREF, the new caption shows "«1»-1", and the original "图 1-1" is not advanced to 1-2; Export check: "图" captions 1→2; numbers [1, 1]; the numbers are not consecutive or are duplicated, and the following numbers are not advanced |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#officecli) | Common | Partial | add --type field fieldType=ref name=_Ref190000101 hyperlink=true inserts a cross-reference, but the result is only the placeholder "«_Ref190000101»"; after the referenced heading is changed to "适用范围", refresh updates no REF result, and the original reference still shows "范围" |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#officecli) | Common | Partial | set /footnote[@footnoteId=7]/p[1]/r[3] text= changes the first paragraph of a long footnote, and the following two continued paragraphs are kept; setting the footnote text directly clears the last two paragraphs, so the run must be changed; Export check: Long footnote 763→388 characters, similarity 0.67; the footnote content is heavily rewritten or shortened (original text lost) |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#officecli) | Common | Partial | add --type endnote adds an endnote at the end of a paragraph; the endnote position can only be written to the section properties with set /section[3] endnotePr.pos=sectEnd, and the document-level endnote position that Word reads (settings) has no corresponding property, so only raw-set works |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md#officecli) | Common | Partial | The legacy equation object is exposed only as an ordinary run (query ole returns nothing), and move can place it after "x²+y²=r²"; there is no entry to edit the object's content |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#officecli) | Common | Partial | Via the generic path, set .../ruby[1]/rt[1]/r[2] text=ǐ changed the pinyin text, and each rt run size=7pt changed the pinyin font size; setting the phonetic guide properties rubyPr/hps reports success but is not written, and ruby is not an element in help; Export check: Phonetic guides 11→11; new phonetic text ['pǐn']; new phonetic font size (half-points) none |

### Screenshots of editing deductions

*C05-05 Document grid · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-05-after.webp)

*C08-01 In-line pictures · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-01-after.webp)

*C08-02 Wrapping style · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-02-after.webp)

*C08-12 VML legacy shapes · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-12-after.webp)

*C02-04 Spacing before and after · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C02/edit/C02-04-after.webp)

*C03-05 Direct formatting overriding styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C03/edit/C03-05-after.webp)

*C05-09 Text watermark and picture watermark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-09-after.webp)

*C07-01 Horizontal and vertical merging · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-after.webp)

*C07-07 Fixed column width and autofit to contents. · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-after.webp)

*C07-10 Table alignment and indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-11-after.webp)

*C08-05 Preset shapes with fill and line · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C08/edit/C08-05-after.webp)

*C09-03 Pie and doughnut charts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C09/edit/C09-03-after.webp)

*C10-01 Table of contents · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-01-after.webp)

*C10-02 Caption · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C10/edit/C10-03-after.webp)

*C11-02 Long footnote continued across pages · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-02-after.webp)

*C11-03 Endnote position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C11/edit/C11-03-after.webp)

*C13-06 Legacy equation object · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C14/edit/C14-01-after.webp)

## Round trip deductions (0 below full marks, 117 full marks)

No deductions.

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-officecli/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-officecli/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-officecli/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-officecli/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-officecli/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-officecli/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-officecli/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-officecli/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-officecli/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/docx-editor-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/officecli-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/officecli-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
