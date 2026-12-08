# QuireKit Classic: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/classic/ · zh-CN: https://quirekit.github.io/docx-bench/products/classic/index.md · en: https://quirekit.github.io/docx-bench/en/products/classic/index.md

Peer · ranked #2 by total score

- **Version tested**: main 0402ffd43f (tested 2026-12-05 to 2026-12-06)
- **Tested via**: Classic demo page
- **DOCX read/write**: In-house LitAST codec
- **Project**: [https://quirekit.com/](https://quirekit.com/)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) | **84.6** | 83.8 | 76.0 | 99.7 | 88.7 | 72.1 | 66.7 | main 0402ffd43f |

88.7 on common display probes; round trip preserves almost everything. The problems are the comma-style emphasis mark, unequal-width columns, gradient and pattern fills on shapes, legacy VML shapes, and tracked changes coloured by type instead of by author. On editing, 10 common items, including header/footer page-number settings, gutter and section-break type, are not yet "Editable"; they are in the backlog and being fixed.

Progress on fixing these deductions is public item by item on [Classic progress](https://quirekit.github.io/docx-bench/en/classic-progress/index.md): each fix gets a tick and is re-tested in the next round.

Results reflect only the version tested. Later updates to QuireKit Classic are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (29 below full marks, 88 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#classic) | Common | Wrong | Dot-type emphasis marks are correct, and comma-type emphasis marks are not displayed |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#classic) | Common | Wrong | Gradient fill and pattern fill display as blank, the "渐变填充" text is missing, the arrow shadow is missing, and the star's double-line border displays as a thick single line |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#classic) | Common | Missing | VML shapes are not rendered; only a "preserved graphic" placeholder box is shown, overlapping the body text |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#classic) | Common | Deviation | The format of the five levels of Chinese numbering is correct, but the text start after the numbers of level 2 (一) and level 4 (1) is about 8 to 13 pt further left than in Word (the tab stop after the number is calculated differently) |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#classic) | Common | Deviation | Two columns, line between and column break take effect, but in the unequal three columns the text of the second column wraps at about 3.5 cm (the width of the first column) instead of 4.59 cm, so the text overflows into the third column |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#classic) | Common | Deviation | The A2/A3 border conflict is shown in blue (in Word the red double line wins); horizontal-stripe shading is shown as solid |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#classic) | Common | Deviation | The third series is shown in green (should be gray), the axis tick intervals differ from Word (30/100 versus 20/50), and the chart has no outer border; round trip matches the original file, and 【已编辑】 appears only in the first paragraph |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#classic) | Common | Deviation | The sector colors and the "category: percentage" labels are correct, but the label positions differ from Word, and some labels in the pie chart overlap each other. |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#classic) | Common | Deviation | According to the new pages: formatting change marks and change bars are shown, and "这几个字改为加粗" is outlined and bold; the paragraph with a paragraph formatting change has no change bar (Word has one) |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#classic) | Common | Deviation | According to the new pages: the tracked changes of all four authors are shown, and the bold on "实施日期另行通知" is shown, but the change colors are by type (insertion green, deletion red) rather than by author; of the two comments on "术语", only anchors are seen, and the cards are not within the page |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#classic) | Common | Deviation | Inline fraction, radical, subscript and baseline alignment are correct; the skewed fraction 3/8 is clearly smaller than in Word; in the edited export, “【已编辑】” appears only at the end of the first paragraph heading |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#classic) | Common | Deviation | Structure is correct, but the nested fraction 1/2 in the numerator shrinks to script size (close to body size in Word), and the spacing between the first and second equations is tight |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#classic) | Common | Deviation | The content of all five controls is there, and the check box is shown as ☒/☐ as in Word; but "可含加粗" is not shown as bold; the bold mark is there, but the synthetic bold stroke is too thin (0.44px) and looks regular; the same in the old version, not a regression |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md#classic) | Ordinary | Wrong | Both floating tables are shown as ordinary tables on their own lines, the first is not on the right, and the body text does not wrap |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#classic) | Ordinary | Missing | 新参考 Word 界面显示三个深蓝色块“需求、设计、实现”（白字居中），产品界面该区域为空，SmartArt 未显示（保留空白高度） |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#classic) | Ordinary | Wrong | Gradient, outline and shadow are all not displayed, and the arch and wave warps do not take effect, so it displays as ordinary bold text |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#classic) | Ordinary | Wrong | The first index entry is split: “表格” is pushed to the right end and the page numbers “2, 6” start a new line, and the other entries are correct |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#classic) | Ordinary | Missing | The enclosed characters are not shown at all (empty after "缩小文字型/增大圈号型"). |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#classic) | Ordinary | Missing | The horizontal-in-vertical “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text, not compressed or rotated |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#classic) | Ordinary | Missing | Combine characters (two lines in one) does not take effect: shown as ordinary single-line text and the brackets are not shown either. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#classic) | Ordinary | Missing | The content of the combined characters is not shown (the two combined-character positions are empty). |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#classic) | Ordinary | Missing | Text box vertical text and whole-section vertical text (p07) are both displayed as horizontal |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#classic) | Ordinary | Deviation | All four effects are reflected, but the hollow Chinese text is still solid, and engrave and emboss are drawn as the same blurred shadow, which differs from Word's appearance. |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#classic) | Ordinary | Deviation | Drop cap and in margin both take effect; the drop-cap paragraph avoids only 3 lines, and Word also indents line 4 |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#classic) | Ordinary | Deviation | Conditional formatting of the header row (including bold), total row, banded rows and columns, and last column all takes effect, but the Chinese in the first column and total row is not bold (digits are bold correctly), and thin vertical gaps are visible between header row cell shadings |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#classic) | Ordinary | Deviation | The positions of the five boxes are correct, and the body text makes way for each box; but the first line "排版引…擎需要" of the paragraph holding the right-column anchored box stays at the bottom of the left column, and a gap is left according to the position of the right-column box |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#classic) | Ordinary | Deviation | Crop and rotation/flip directions are correct; the rotated picture moves up out of its cell, and the caption “rotated 30° clockwise” is covered |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#classic) | Ordinary | Deviation | According to the new pages: the moved paragraph C has marks at both start and end, but is shown in the ordinary insertion/deletion style rather than Word's move style; the export loses moveFrom/moveToRangeStart, and after reopening in Word they become ordinary insertions/deletions |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#classic) | Rare | Wrong | The RTL paragraph is only right-aligned: the full stop goes to the right end, and the order of "Word 2016/120/2026" in the Arabic text is wrong; in the RTL table, the first cell "المنتج" is still at the far left, and the column order is not reversed |

### Screenshots of display deductions

*C01-09 Emphasis mark · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C01/p09.webp)

*C08-05 Preset shapes with fill and line · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C08/p05.webp)

*C08-12 VML legacy shapes · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C08/p12.webp)

*C04-02 Chinese numbering · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C04/p02.webp)

*C05-04 Columns · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C05/p09.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C07/p12.webp)

*C09-01 Column chart and bar chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C09/p01.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C09/p03.webp)

*C12-02 Tracked formatting changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C12/p02.webp)

*C12-06 Multiple authors · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C12/p06.webp)

*C13-01 Inline equation · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C13/p01.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C13/p03.webp)

*C15-01 Content controls · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C15/p01.webp)

*C07-08 Floating tables and text wrapping · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p11.webp)
- ![QuireKit Classic p11](https://quirekit.github.io/docx-bench/img/classic/C07/p11.webp)

*C08-09 SmartArt · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C08/p09.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C08/p10.webp)

*C10-08 Index · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p08.webp)
- ![QuireKit Classic p08](https://quirekit.github.io/docx-bench/img/classic/C10/p08.webp)

*C14-02 Enclosed characters · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C14/p02.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C14/p03.webp)

*C14-04 Combine characters (two lines in one) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C14/p05.webp)

*C14-06 Vertical text · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C14/p06.webp)

*C01-12 Text effects · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C01/p12.webp)

*C02-08 Drop cap and in margin · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C02/p12.webp)

*C03-04 Table styles and conditional formatting · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C03/p04.webp)

*C08-03 Positioning base · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C08/p03.webp)

*C08-04 Crop, rotate and flip · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C08/p04.webp)

*C12-03 Moved tracked change · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C12/p03.webp)

*C16-01 Right-to-left paragraphs and tables · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C16/p01.webp)

## Editing deductions (54 below full marks, 63 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#classic) | Common | Preserved only | Legal-style numbering displays correctly, but neither the custom numbering dialog (style, indent and font pages) nor the right-click menu has a "Legal-style numbering" switch; Export check: Level 2 is still in legal form (isLgl) |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#classic) | Common | Preserved only | Page numbers are displayed correctly, but changing the number format and start number in “Page → Page number” has no effect, and the position options are all unavailable.; Export check: Front matter section format upperRoman→upperRoman, start page number [1, 1]→[1, 1] |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#classic) | Common | Preserved only | The "第 x 页共 y 页" footer is shown correctly, but when editing the footer, clicking the ribbon exits the footer, the page number position is unavailable, and page number or total pages fields cannot be inserted in the footer.; Export check: "第 X 页 共 Y 页" 2→2 places, PAGE fields 2→2, NUMPAGES fields 2→2 |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#classic) | Common | Preserved only | "Edit chart data" can change only categories, values and series names, and has no entry point for changing the line series color and data markers.; Export check: Lines with changed color none, lines with changed markers none |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md#classic) | Common | Partial | Home → Format → Text can set Chinese and Latin fonts separately: Chinese is changed to "Noto 黑体" (the font list has no "黑体"); the Latin font Arial is not among the available fonts, and adding Arimo in the font center also failed, so the Latin font could not be changed.; Export check: East Asian font Noto Sans SC, Latin font Times New Roman (the Chinese font was changed to a non-SimHei one) |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#classic) | Common | Partial | Format Settings → Text → Subscript changes the superscript in m2 to subscript; entering 3 pt in the position box changes lowered text to raised 3 pt; Export check: Superscript 1→0, subscript 1→2; new text raised 3 pt: none |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#classic) | Common | Partial | Format Settings → Text → Character spacing: enter -1 pt and character scale 150%; the display changes accordingly; Export check: Expanded line spacing ['60'] (expected -20), scale line ['150'] (expected 150) |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#classic) | Common | Partial | Format Settings → Text → Emphasis mark choose "Dot"; the comma-shaped emphasis mark changes to a dot; Export check: Only the type of the existing emphasis-mark text was changed (dot); it was not added to new text. |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md#classic) | Common | Partial | Format Settings → Paragraph → Special format choose "Hanging indent" 2 characters and change before text to 3 characters; the display changes accordingly; Export check: The first-line indent paragraph was not changed to hanging; sample paragraphs with changed left indent: [0]; the hanging indent appears in another paragraph (sample 1) |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#classic) | Common | Partial | Format Settings → Paragraph → Tab stops…: a tab stop with a dotted leader can be added and one deleted, but alignment has only start/center/end and no decimal alignment; the paragraph dialog does not allow editing a paragraph that already has a decimal tab stop; Export check: Added tab stops [('right', 6803, 'dot')]; deleted tab stops [('center', 4513, 'none')] (the added one is not a decimal tab stop with a leader) |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#classic) | Common | Partial | Format Settings → Paragraph → Asian typography can turn off auto space between Asian and Latin text and between Chinese and digits; the document-level "punctuation compression" (compress punctuation marks only) has no entry in the interface; Export check: Punctuation compression unchanged (characterSpacingControl compressPunctuation→compressPunctuation, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 2 places (off→on, counted only when the attribute is written explicitly) |
| [C03-02 Document defaults and the Normal style](https://quirekit.github.io/docx-bench/en/probes/C03-02/index.md#classic) | Common | Partial | After changing the font size of "Normal" to 12 pt in Manage Styles, the whole document changes accordingly; but the style form has only font, size, color, alignment and line spacing, with no spacing before/after, so spacing after cannot be changed; Export check: Normal style font size 21→24, spacing after none→none; the sample paragraph's actual font size is 24, spacing after None (only one item was changed) |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#classic) | Common | Partial | Home → Clear Formatting removes the direct formatting of red and size Small 3, but also resets the paragraph style to "Body"; "Heading 1" must be chosen again in the style box to restore the style formatting. |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#classic) | Common | Partial | Page → Margins → Custom Margins can change top, bottom, left and right and apply them to the current section, but there are no settings for the gutter and its position; Export check: Margin changed: top, left; gutter width 567→567, gutter at top=False (gutter position not changed) |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#classic) | Common | Partial | Insert → Section Break can newly insert an odd-page section break; the type of an existing section break (next page to continuous) has no entry to change in the section break menu, the right-click menu or Page Setup |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#classic) | Common | Partial | Page → Watermark can change the text to “严禁复制”, but when changing the text “Apply to current section” is unavailable and it can only apply to the whole document, and the picture-watermark pages are also replaced by the text watermark; removing the watermark can apply to the current section, and the two cannot each be applied to this section only; Export check: Text watermark ['内部资料']→['严禁复制']; the picture page has no picture watermark and has a text watermark overlaid on it |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#classic) | Common | Partial | The header table cell can be typed in and the floating picture can be dragged, but the mouse cannot click into the header table cell, which can only be entered from the header paragraph with the arrow keys. |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#classic) | Common | Partial | The header toolbar “From top” can change the distance, but opening “Borders and Shading” or right-clicking leaves header editing, so the header border line cannot be changed.; Export check: Header border unchanged ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864')]); header distance from edge 567→1134 |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#classic) | Common | Partial | The diagonal-header text can be edited, and "Select border position → Clear diagonal" can remove the diagonal line, but clicking the end of right-aligned text turns into a cell selection, and after the change the text is clipped by the cell's right edge. |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md#classic) | Common | Partial | A handle appears when hovering over a column boundary and can be dragged to change the column width, but table settings and menus have no "AutoFit to contents" entry.; Export check: Column widths [1200, 3000, 4826]→[1200, 2100, 4826]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#classic) | Common | Partial | "Table alignment" is changed to right-aligned and "Table settings → Table → Left indent" to 2 cm; the result is correct.; Export check: Centered table jc center→right (row level ['center']); left indent 840→1134; the row-level jc still conflicts with the table level. |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#classic) | Common | Partial | Right-click "Insert column to the right" can insert a column into the irregular table, but there is no entry for deleting a single cell (only rows, columns or the whole table can be deleted).; Export check: Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#classic) | Common | Partial | "Text wrapping" can change square to top and bottom, and the body text reflows, but a square or top-and-bottom picture returns to its original position when released after dragging; only pictures in front of text can be dragged.; Export check: The first picture wraps as wrapTopAndBottom; pictures with changed position/size: none (only XML offsets are compared, so the reflow effect cannot be judged) |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#classic) | Common | Partial | Clicking the VML rectangle lets "Shape fill" change its color, but the VML ellipse and triangle show only a "preserved graphic" placeholder and cannot be changed. |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#classic) | Common | Partial | After selecting the chart, “Edit chart data” can change values and the graphic updates accordingly, but the edit box of the native column chart has no chart title entry.; Export check: Charts with changed data [1], charts with changed title none (cached values only; the embedded workbook was not checked) |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#classic) | Common | Partial | "Edit chart data" can change the values of the pie chart sectors, but has no entry point for data label settings.; Export check: Series with changed values ['占比'], series with changed data labels: none |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#classic) | Common | Partial | The "Accept" menu has only "Accept all changes in the document" and no entry to filter or accept by author; the only way is to find reviewer A's changes one by one and accept them individually. |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#classic) | Common | Partial | The matrix can be edited in the equation editor (element 0 changed to 5), but double-clicking the piecewise function shows “This equation is not compatible with the current editing scheme”, so a row cannot be added to the piecewise function.; Export check: Matrix elements changed (9→9 cells); piecewise function rows 2→2 (eqArr or matrix notation both counted) |
| [C13-06 Legacy equation object](https://quirekit.github.io/docx-bench/en/probes/C13-06/index.md#classic) | Common | Partial | The legacy equation object can be selected with a single click, but double-click has no editing entry and dragging does not move it; the only way is to cut and paste it to the start of the paragraph. |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#classic) | Common | Partial | After fully selecting the imported pinyin, "Home → Phonetic Guide" only says that editing imported complex phonetic annotation is not supported yet; the only way is to retype "长大" as ordinary text and add pinyin, changed to cháng at 8 pt. |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#classic) | Common | Partial | The plain-text control accepts input, clicking the drop-down list control lets you choose “选项三” in the control panel, and clicking the check box checks it, but the date control panel says imported date settings cannot be modified yet, so no date can be chosen.; Export check: Reflected 3/4: text, drop-down item, check box. |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#classic) | Ordinary | Preserved only | The character border is displayed correctly, but the ribbon, right-click menu and format panel have no character border entry (paragraph borders and "Borders and Shading" apply only to paragraphs), so it can neither be added nor removed. |
| [C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md#classic) | Ordinary | Unavailable | The floating table displays as an inline table on the left and body text does not wrap around it; changing horizontal alignment via "Table Settings → Layout" does not change the view, and it cannot be dragged to position either. |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#classic) | Ordinary | Damaged | The text box can be dragged to change its horizontal offset, but there is no entry for the positioning base. Choosing "Move with text" on a text box positioned relative to the page makes DOCX export fail with an error (move-with-text cannot be relative to the page on both axes). |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#classic) | Ordinary | Preserved only | The group object can be selected, but neither the right-click menu nor the toolbar has an entry to ungroup, select a child object or regroup. |
| [C08-09 SmartArt](https://quirekit.github.io/docx-bench/en/probes/C08-09/index.md#classic) | Ordinary | Preserved only | SmartArt can only be selected as a whole; there is no operation toolbar, and double-clicking does not enter text editing or add nodes. |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#classic) | Ordinary | Preserved only | In the scatter chart, "Edit chart data" can change the coordinate data and title, but there is no entry to change the axis range. |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md#classic) | Ordinary | Preserved only | Double-clicking a mail merge field shows only "Field Information"; the field code is read-only and the field name cannot be changed, and the view has no way to switch between field codes and field results. |
| [C10-08 Index](https://quirekit.github.io/docx-bench/en/probes/C10-08/index.md#classic) | Ordinary | Preserved only | The index displays correctly, but “Fields and parameters” has no index entry (XE) category and no way to update the index. |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#classic) | Ordinary | Unavailable | The moved tracked change is split into an ordinary insertion and deletion; “Accept current change” and Accept on the change card both have no effect, and paragraph 丙 stays in both places. |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#classic) | Ordinary | Unavailable | Enclosed characters (EQ field) are shown as blank; double-clicking offers no edit entry, and the ribbon has no enclosed characters command either. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#classic) | Ordinary | Unavailable | Horizontal-in-vertical text can be rewritten directly and keeps its properties, but the horizontal-in-vertical effect is not displayed and there is no setting entry point for it. |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#classic) | Ordinary | Unavailable | The combined text can be rewritten directly and its properties are kept, but it is shown as ordinary single-line text, and there is no entry for combine characters or its brackets. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#classic) | Ordinary | Unavailable | Combined characters (EQ field) are shown as blank; double-clicking offers no edit entry, and the ribbon has no combine characters command either. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#classic) | Ordinary | Unavailable | Text can be entered in the text box via "Edit text", but both the text in the box and the whole-section vertical text are displayed as horizontal, and the object toolbar has no text direction entry. |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#classic) | Ordinary | Preserved only | A single click on the legacy check box and drop-down form fields does nothing, and double-click only opens a read-only "Field info" (editing this field is not yet supported), so the box cannot be checked and no drop-down item can be chosen. |
| [C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md#classic) | Ordinary | Partial | Font color and font can only be chosen from fixed colors/fonts: changed to blue and Noto Serif (宋体), but neither the color palette nor the font list has theme colors or theme fonts, so it cannot be changed to another theme color or theme font. |
| [C04-07 Tab and space after the number](https://quirekit.github.io/docx-bench/en/probes/C04-07/index.md#classic) | Ordinary | Partial | Custom numbering → Indent → After number can change the tab to a space; but the dialog has no tab stop position for the number, the tab stop is not visible in the paragraph “Tabs…” dialog either, and the tab stop position cannot be changed |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#classic) | Ordinary | Partial | The curve color can be changed with "Shape Outline", but the outline line styles have no arrow style entry. |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#classic) | Ordinary | Partial | "Edit text" can change the WordArt text, but "Shape fill" changes only the text box background color and has no entry point for changing the WordArt text fill (gradient). |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md#classic) | Ordinary | Partial | With the whole row selected, "Reject current change" is unavailable; the inserted content can only be rejected cell by cell, and after rejecting, the table keeps an empty row instead of deleting the row. |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md#classic) | Ordinary | Partial | There is no "+" entry to add a repeating item, and "More table operations" has only "Row content control properties"; the only way is to use the table's "Insert a row after row 4" to add an ordinary row, and the new row does not belong to the repeating section. |
| [C15-04 Embedded Excel object](https://quirekit.github.io/docx-bench/en/probes/C15-04/index.md#classic) | Ordinary | Partial | The embedded Excel preview can be selected with a single click, but double-click has no edit entry and dragging cannot move it; the only way is to cut it and paste at the start of the next paragraph. |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#classic) | Rare | Preserved only | The drawing canvas can only be selected as a whole, there is no toolbar, and double-clicking cannot select the shapes in it to move them. |

### Screenshots of editing deductions

*C04-05 Legal-style numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-05-after.webp)

*C06-04 Page number format and restart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-04-after.webp)

*C06-05 Page X of Y · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-05-after.webp)

*C09-02 Line chart and combo chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-02-after.webp)

*C01-01 Separate East Asian and Latin fonts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-01-after.webp)

*C01-05 Superscript and subscript, raised and lowered position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-06-after.webp)

*C01-09 Emphasis mark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-09-after.webp)

*C02-02 Indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-02-after.webp)

*C02-05 Tab stops · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-05-after.webp)

*C02-09 Asian typography · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-09-after.webp)

*C03-02 Document defaults and the Normal style · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-02-after.webp)

*C03-05 Direct formatting overriding styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-05-after.webp)

*C05-02 Margins and gutter · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-02-after.webp)

*C05-03 Section break types · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-03-after.webp)

*C05-09 Text watermark and picture watermark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-09-after.webp)

*C06-06 Pictures, tables and floating objects in headers · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-06-after.webp)

*C06-07 Header border line and distance from the edge · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C06/edit/C06-07-after.webp)

*C07-05 Diagonal header · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-05-after.webp)

*C07-07 Fixed column width and autofit to contents. · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)

*C07-10 Table alignment and indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-after.webp)

*C08-02 Wrapping style · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-02-after.webp)

*C08-12 VML legacy shapes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-12-after.webp)

*C09-01 Column chart and bar chart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-01-after.webp)

*C09-03 Pie and doughnut charts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-03-after.webp)

*C12-06 Multiple authors · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-06-after.webp)

*C13-04 Matrix and piecewise function · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-after.webp)

*C13-06 Legacy equation object · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-06-after.webp)

*C14-01 Phonetic guide · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-01-after.webp)

*C15-01 Content controls · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-01-after.webp)

*C01-08 Character border · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-08-after.webp)

*C07-08 Floating tables and text wrapping · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-08-after.webp)

*C08-03 Positioning base · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-03-after.webp)

*C08-07 Group object · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-07-after.webp)

*C08-09 SmartArt · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-09-after.webp)

*C09-04 Scatter chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C09/edit/C09-04-after.webp)

*C10-07 Mail merge field · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-07-after.webp)

*C10-08 Index · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C10/edit/C10-08-after.webp)

*C12-03 Moved tracked change · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-03-after.webp)

*C14-02 Enclosed characters · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-02-after.webp)

*C14-03 Horizontal in vertical · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-03-after.webp)

*C14-04 Combine characters (two lines in one) · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-04-after.webp)

*C14-05 Combine characters (merged characters) · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-05-after.webp)

*C14-06 Vertical text · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C14/edit/C14-06-after.webp)

*C15-03 Legacy form fields · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-03-after.webp)

*C01-13 Theme fonts and theme colors · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C01/edit/C01-13-after.webp)

*C04-07 Tab and space after the number · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C04/edit/C04-07-after.webp)

*C08-06 Freeform curve and arrow · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-06-after.webp)

*C08-10 WordArt · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-10-after.webp)

*C12-04 Table row insert and delete tracked changes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C12/edit/C12-04-after.webp)

*C15-02 Repeating section content control · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-02-after.webp)

*C15-04 Embedded Excel object · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C15/edit/C15-04-after.webp)

*C08-11 Drawing canvas · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C08/edit/C08-11-after.webp)

## Round trip deductions (1 below full marks, 116 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#classic) | Ordinary | Partial | According to the new pages: the moved paragraph C has marks at both start and end, but is shown in the ordinary insertion/deletion style rather than Word's move style; the export loses moveFrom/moveToRangeStart, and after reopening in Word they become ordinary insertions/deletions |

### Screenshots of round trip deductions

*C12-03 Moved tracked change · Round trip Partial · Round trip: QuireKit Classic's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![Word opening QuireKit Classic's as-opened export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export/p03.webp)
- ![Word opening QuireKit Classic's edited export](https://quirekit.github.io/docx-bench/img/classic/C12/reopen/export-edited/p03.webp)

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-classic/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-classic/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/classic-vs-mroffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/classic-vs-libreoffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/classic-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/classic-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/classic-vs-euro-office/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/classic-vs-onlyoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/classic-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/classic-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/classic-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/classic-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
