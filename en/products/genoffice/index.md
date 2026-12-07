# GenOffice: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/genoffice/ · zh-CN: https://quirekit.github.io/docx-bench/products/genoffice/index.md · en: https://quirekit.github.io/docx-bench/en/products/genoffice/index.md

Peer · ranked #7 by total score

- **Version tested**: 0.14.96 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: macOS local app
- **DOCX read/write**: Native OOXML, rewrites only changed parts
- **Project**: [https://github.com/genspark-ai/genoffice](https://github.com/genspark-ai/genoffice)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) | **77.2** | 69.1 | 75.3 | 100.0 | 71.5 | 63.1 | 66.7 | 0.14.96 |

round trip preserves everything. On display, equations (skewed fractions, piecewise functions), combo charts, preset shape fills and linked text boxes are wrong; pagination often leaves a paragraph's first character "第" on the previous page.

Results reflect only the version tested. Later updates to GenOffice are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (51 below full marks, 66 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#genoffice) | Common | Wrong | Expanded 3 pt and condensed 1 pt are correct; scale 200% and 50% do not stretch or squash the glyphs and only change character spacing, and the 50% line of text overlaps itself; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#genoffice) | Common | Wrong | Left/center/right tab stops and the four leaders (dot, dash, underscore, middle dot) are correct; the decimal-aligned tab stop is shown right-aligned, with the decimal points of the numbers not lined up. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#genoffice) | Common | Wrong | Three paragraphs with the same border are correctly merged into one frame; the line between paragraphs is not displayed; two paragraphs with different indents are merged into one stepped frame, while Word frames them separately; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#genoffice) | Common | Wrong | The two-column section is not balanced and the start of the right column moves down, so the last two lines of the left column overlap the text "【三栏】第一栏宽…" of the three-column section below; the line between of the three columns extends up into the two-column area; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#genoffice) | Common | Wrong | The eight in-line shapes are each stacked on their own line; gradient and diagonal-stripe pattern fills are shown as solid, the dashed triangle line and the dotted cloud line are shown as solid, and the arrow shadow is missing; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#genoffice) | Common | Wrong | The floating text box is correct; linked text boxes do not flow on, the second box moves below the first and is empty; the borderless text box falls below the note text; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#genoffice) | Common | Wrong | The three VML shapes are stacked in one column, and the ellipse gradient is shown as solid; the purple dashed arrow shows only an "embedded object" placeholder; the floating rounded rectangle moves below the page and overlaps the body text without wrapping; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#genoffice) | Common | Wrong | The combo chart shows only the sales columns; the growth-rate line and the percentage secondary axis on the right are not shown; in the line chart the dashed registrations line becomes solid, visits use small dark-teal diamond markers (should be blue dots), and the vertical axis maximum is 800 (Word: 700); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#genoffice) | Common | Wrong | Restart every page takes effect, but footnote numbers are shown as Arabic numerals 1, 2, 3 instead of circled digits; line spacing in the footnote area is slightly larger; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#genoffice) | Common | Wrong | Section-end endnotes i, ii are positioned correctly; the document-end endnote iii is drawn in the margin area above the body text on the last page (with a separator, in a sans-serif font), placed before the body text instead of after it; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#genoffice) | Common | Wrong | The mass–energy equation, inline fraction, radical and subscript are correct; the linear fraction 1/4 is shown as a stacked vertical fraction, and the skewed fraction 3/8 is also shown as a small vertical fraction (a slash style in Word); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#genoffice) | Common | Wrong | The bracket matrix is correct; the alignment mark & in the piecewise function is shown as text, "x,&x≥0" and "−x,&x<0"; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#genoffice) | Common | Deviation | Left, center, right and single-line distributed are all correct; the first line of the justified paragraph does not fill to the right edge (it looks left-aligned), and punctuation is not compressed, so each line holds one character fewer than in Word; distributed alignment breaks English words into letters on the last line to stretch it letter by letter. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#genoffice) | Common | Deviation | Line-breaking rules (kinsoku), moving an opening bracket to the next line and auto space between Asian and Latin text are correct; consecutive punctuation is not compressed to half width; allowing punctuation to overflow the margin does not take effect, and the full stop does not hang but wraps to the next line with two characters; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#genoffice) | Common | Deviation | "第 1 章 / 1.1" is generated from the heading style, and body paragraphs do not take part in numbering; but there is extra space between "第" and the number, and the Chinese in headings is not bold; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#genoffice) | Common | Deviation | Symbol dot, Wingdings arrow/square/check mark and picture bullets are all shown; the picture bullets are clearly larger than Word's 9 pt, and 宋体 ● is smaller than in Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#genoffice) | Common | Deviation | The first page shows “首页页眉” with an empty footer, and page 2 shows “非首页页眉”; but the page break falls in the middle of a paragraph, the character “第” stays at the end of page 1, and the body of page 2 starts from “2 页：…” (headers and footers are dimmed); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md#genoffice) | Common | Deviation | Headers, footers and page numbers right-aligned on odd pages and left-aligned on even pages are correct; likewise the character "第" is left at the end of the previous page, so page 2 body text lacks "第" (page 1 is a short page and the footer follows the body text closely). Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#genoffice) | Common | Deviation | Front matter I, II and body - 1 -, - 2 - are correct; but "前言第" and "正文第" are left at the end of the previous page, and the body text on the next page starts at "2 页：…" (pages 7 and 9 are short pages, with the footer right after the body text); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#genoffice) | Common | Deviation | "Page 3/4 of 14; this section has 2 pages" is correct; but the character "第" is left at the end of page 11, and the body text on the next page lacks "第"; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#genoffice) | Common | Deviation | The 1 cm header and dark blue double-line bottom border are positioned correctly (the double line is shown as two thin faint lines); the footer is about 2 cm from the bottom edge of the page, clearly higher than Word’s 1 cm; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#genoffice) | Common | Deviation | The red border at the A2/A3 conflict is correct but shown as a thin single line (Word shows a thick red double line); the 1.5 pt outer border is too thin; horizontal-stripe shading is shown as solid; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#genoffice) | Common | Deviation | All six wrapping types take effect; tight and through wrap around the rectangular bounding box instead of the circular outline, and the distance between text and circle is too large; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#genoffice) | Common | Deviation | The type, colors and stacking direction of the column and bar charts are correct; the axis scales differ from Word (column chart maximum 200 with interval 50, Word 180/20; bar chart maximum 400 with interval 100, Word 450/50), and the bars are thicker; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#genoffice) | Common | Deviation | Pie and doughnut slices, colors, start angle and in-slice label positions are correct; the data label separator is a comma “产品甲，42%” (Word uses a colon “产品甲：42%”); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#genoffice) | Common | Deviation | The last line, which contains the long footnote reference, is pushed to the next page, and the whole long footnote is placed on p04, with no continuation across pages, no "(continued on next page)" notice and no continuation separator; footnote 2 of this section on p05 is correct. The p04 screenshot is cropped on the left, so it was checked against the exported page. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#genoffice) | Common | Deviation | Interface: the first comment and its reply are shown as a thread in the comments sidebar; the second comment, which is resolved (including its reply), is hidden entirely, while Word shows it faded; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#genoffice) | Common | Deviation | Fraction, nested fraction, radical and superscript/subscript structures are correct; there is no paragraph spacing between the three equations and they are crowded together, and there is extra space after √(x+y); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#genoffice) | Common | Deviation | Integral, summation, limit and double-integral structure and limits are correct; the four equations have no spacing between them and are crowded together, and the subscript D of the double integral sits too low; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#genoffice) | Ordinary | Wrong | In table 1 the header row, total row, banded rows and first column all take effect (Chinese is not bold); in table 2 the banded column shading is not shown and the last column is not shown italic; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#genoffice) | Ordinary | Missing | The dark blue double-line page border on all four sides is not shown at all. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#genoffice) | Ordinary | Wrong | Line numbers are misaligned with the body lines: numbers 1 and 2 are drawn in the top margin, the gap without numbers falls in the preceding paragraph, and the “本段取消行号” paragraph is numbered 14–16 instead; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#genoffice) | Ordinary | Wrong | The two-column section is laid out as only the left column, and the box centered relative to the column drops to the bottom of the page; the boxes relative to the paragraph and relative to the character overlap the body text over a large area; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#genoffice) | Ordinary | Wrong | Each object takes its own line, stacked vertically; the arrowheads at the ends of the red curve and the elbow connector are missing, the dot at the start of the black straight line becomes an arrow, and the green dashed curve is shown as a solid line without an arrow. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#genoffice) | Ordinary | Wrong | The in-line groups are not shown in place; both groups are stacked as floating objects overlapping each other and cover the text of the "编辑要点" paragraph. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#genoffice) | Ordinary | Wrong | Arch and wave warps do not take effect and display as ordinary vertical text; the gradient color is a darker brown, unlike Word's orange to red; outline and shadow take effect; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#genoffice) | Ordinary | Wrong | The two lines of combined text are pulled apart, placed above and below the body line with a gap between them; the brackets are shown as a single line at body font size and do not enclose the two lines, and the line spacing of the four lines is enlarged by nearly double. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#genoffice) | Ordinary | Missing | The content of the combined characters is not shown (the positions of "示例单位" and "合并字符示例" are empty). Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#genoffice) | Ordinary | Missing | The result "乙方案" of the drop-down form field is not shown; the text form field result is correct, and the check box ☒/☐ is clearly smaller than in Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#genoffice) | Ordinary | Deviation | The single-line black box is correct; the red double-line box is drawn as a single line; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#genoffice) | Ordinary | Deviation | All four effects are reflected, but the shadow is very faint, the hollow Chinese text is still solid, and engrave and emboss are both drawn as light gray hollow text, unlike Word's blurred 3D look. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#genoffice) | Ordinary | Deviation | Drop cap and in margin both take effect; the drop-cap paragraph avoids only 3 lines (Word also indents line 4); in the in-margin paragraph the first 3 body lines are pushed to the right, while in Word the body still starts at the left margin; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md#genoffice) | Ordinary | Deviation | The red and underline of the character style and the font size of the linked style are correct, but the Chinese in the emphasis character style and the "Heading 2" linked style is not bold. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md#genoffice) | Ordinary | Deviation | Row 2 moves whole to the next page and row 3 splits across pages, correctly; but at the split there is no bottom border on the upper page and no top border on the lower page, and the character “第” of “第 3 行 第 22 行” stays on the previous page; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#genoffice) | Ordinary | Deviation | Crop and rotation/flip directions are correct; the picture rotated 30° clockwise moves up past the top border of the cell; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#genoffice) | Ordinary | Deviation | Scatter points are not connected and the trendline is correct; the observed values are small dark diamonds (should be blue dots), the trendline has square markers (Word has none), the vertical axis maximum is 10 (Word: 12), and the horizontal axis tick interval is 2 (Word: 1); round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#genoffice) | Ordinary | Deviation | The short separator on the first page is correct; the last line containing the reference to footnote 4 is pushed to the next page, and footnote 4 is placed whole on p08, not continued, and the continuation separator and the “(continued on next page)” notice do not appear. The left side of the p07 and p08 interface screenshots is cropped, so they were checked against the exported pages; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#genoffice) | Ordinary | Deviation | The enclosure shapes (circle, square, triangle, diamond) and combined characters are correct, but the enclosures are generally too large: the circle for shrunk text exceeds the body text height, and the triangle and diamond are clearly larger than in Word, with the inner characters smaller. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#genoffice) | Ordinary | Deviation | "12", "05", "AB" and "2026" are rotated, but after each rotated text there is extra blank space of about half a character width, which separates it from the following "月", "日", "。" and "件"; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md#genoffice) | Ordinary | Deviation | Theme accent color, hyperlink color and Georgia/Verdana are correct, but the Chinese in the accent color line is not bold; the Chinese in the body does not use KaiTi (font substitution: shown in a sans-serif font); round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#genoffice) | Rare | Wrong | The canvas's light gray background and border are missing, the three shapes are stacked vertically, the two connectors detach from the shapes and land below, and the picture inside the canvas is missing; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally |

### Screenshots of display deductions

*C01-06 Character spacing and scale · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C01/p06.webp)

*C02-05 Tab stops · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C02/p05.webp)

*C02-06 Paragraph borders and shading · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C02/p06.webp)

*C05-04 Columns · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*C08-05 Preset shapes with fill and line · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C08/p05.webp)

*C08-08 Text box and linked text boxes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C08/p08.webp)

*C08-12 VML legacy shapes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C08/p12.webp)

*C09-02 Line chart and combo chart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C09/p02.webp)

*C11-01 Footnote number format and per-page restart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C11/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C11/p02.webp)

*C11-03 Endnote position · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C11/p06.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C11/p09.webp)

*C13-01 Inline equation · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C13/p01.webp)

*C13-04 Matrix and piecewise function · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*C02-01 Alignment · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C02/p01.webp)

*C02-09 Asian typography · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C02/p13.webp)

*C04-03 Heading numbering linked to heading styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C04/p03.webp)

*C04-06 Bullets · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C04/p06.webp)

*C06-01 Different first page · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C06/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C06/p02.webp)

*C06-02 Different odd and even · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C06/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C06/p04.webp)

*C06-04 Page number format and restart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C06/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C06/p08.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C06/p09.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C06/p10.webp)

*C06-05 Page X of Y · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C06/p11.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C06/p12.webp)

*C06-07 Header border line and distance from the edge · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C06/p14.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*C08-02 Wrapping style · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C08/p02.webp)

*C09-01 Column chart and bar chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C09/p01.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C09/p03.webp)

*C11-02 Long footnote continued across pages · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C11/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C11/p04.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C11/p05.webp)

*C12-05 Comments, replies and resolved · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C12/p05.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C13/p03.webp)

*C13-05 Integral, summation and limit · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C13/p05.webp)

*C03-04 Table styles and conditional formatting · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

*C05-06 Page border · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C05/p11.webp)

*C05-07 Line numbers · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C05/p12.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C08/p03.webp)

*C08-06 Freeform curve and arrow · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C08/p06.webp)

*C08-07 Group object · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C08/p07.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C08/p10.webp)

*C14-04 Combine characters (two lines in one) · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C14/p05.webp)

*C15-03 Legacy form fields · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C15/p03.webp)

*C01-08 Character border · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C01/p08.webp)

*C01-12 Text effects · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C01/p12.webp)

*C02-08 Drop cap and in margin · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C02/p12.webp)

*C03-03 Character styles and linked styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C03/p03.webp)

*C07-03 Rows breaking across pages and not breaking · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C07/p05.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C07/p06.webp)

*C08-04 Crop, rotate and flip · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C08/p04.webp)

*C09-04 Scatter chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C09/p04.webp)

*C11-04 Footnote separator and continuation separator · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C11/p07.webp)
- ![GenOffice p08](https://quirekit.github.io/docx-bench/img/genoffice/C11/p08.webp)

*C14-02 Enclosed characters · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C14/p02.webp)

*C14-03 Horizontal in vertical · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C14/p03.webp)

*C17-04 Theme · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C17/p04.webp)

*C08-11 Drawing canvas · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![GenOffice p11](https://quirekit.github.io/docx-bench/img/genoffice/C08/p11.webp)

## Editing deductions (32 below full marks, 42 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#genoffice) | Common | Preserved only | A chart is a read-only object: single-click and double-click show no chart tools or data editing, the right-click menu has only generic text items, and data, type or format cannot be changed; export keeps chart1-7 as they were.; Export check: Charts with changed data none, charts with changed title none (cached values only; the embedded workbook was not checked) |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#genoffice) | Common | Preserved only | The line chart and combo chart likewise have no chart tools or data table editing entry, and the right-click menu has no chart item; they can only be preserved as a whole, and the exported chart part matches the original file; Export check: Lines with changed color none, lines with changed markers none |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#genoffice) | Common | Preserved only | Pie and doughnut charts cannot have labels, slices or hole size edited, and double-clicking only selects the title text, which cannot be changed; the exported chart part is kept as is; Export check: Series with changed values: none, series with changed data labels: none |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#genoffice) | Common | Damaged | After opening the edit box for the matrix and the piecewise function, the LaTeX is reduced to just “A” and “f” and cannot be edited; after rewriting in full LaTeX, the original matrix/system of equations is not replaced and the LaTeX source is placed as ordinary characters in front of the equation, so display and export both become garbled; Export check: Matrix elements unchanged (9→9 cells); piecewise function rows 2→None (eqArr or matrix notation both counted) |
| [C01-01 Separate East Asian and Latin fonts](https://quirekit.github.io/docx-bench/en/probes/C01-01/index.md#genoffice) | Common | Partial | Home → Font drop-down: select the Chinese text in the first line and change it to SimHei (黑体), then select the English and change it to Arial; each takes effect separately.; Export check: East Asian font SimSun (宋体), Latin font Arial (the Latin font has been changed to Arial) |
| [C02-02 Indent](https://quirekit.github.io/docx-bench/en/probes/C02-02/index.md#genoffice) | Common | Partial | Format → Paragraph dialog: changing first-line indent to hanging indent and left indent to 1 cm both take effect; but the indent unit is locked to centimeters and cannot be set as "2 characters", so only 0.74 cm can be entered as an approximation |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#genoffice) | Common | Partial | Home → Numbering → Define New Number Format: Chinese numerals can be chosen, start value set to 2 and format "第%1、", but it applies only to the current paragraph (a new list starts and the indent changes), and the same-level "二、职责" does not become "第三、". |
| [C04-03 Heading numbering linked to heading styles](https://quirekit.github.io/docx-bench/en/probes/C04-03/index.md#genoffice) | Common | Partial | After applying "Heading 2" in the Styles pane, the paragraph gets the heading font but not the style-linked automatic numbering (should be 1.3) |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#genoffice) | Common | Partial | The existing list cannot be modified: right-click offers only restart/continue numbering, set numbering value and adjust indents; Home → Multilevel List → Define New Multilevel List… does have a "Legal style numbering" check box, but it can only create a new list and applies only to the current paragraph (level 1 changed to Chinese numerals and level 2 without legal style shows "一.1." for that paragraph, with changed indents), while the other items in the same list, 1.2 and 2.1, are unchanged.; Export check: Only 1/3 of the level-2 sample items have legal style numbering turned off. |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#genoffice) | Common | Partial | Home → Bullets → Define New Bullet (with Symbol and Picture pages) changed to ★, but it applies only to the current paragraph and changes the indent, and the same-level "回到第一级" does not change. |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#genoffice) | Common | Partial | Layout → Margins → Custom Margins changes the top and left margins to 3 cm, applying only to this section; the dialog has only top, bottom, left, right and "Normal / Mirror margins", with no gutter width or position.; Export check: Margin changed: top, left; gutter width 567→567, gutter at top=False (gutter position not changed) |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#genoffice) | Common | Partial | Layout → Breaks → Odd Page can insert a new section break at the end of section 1, and section 2 moves to the next odd page; the existing "next page" section break has no entry to change its type (the Breaks menu can only insert, and File → Page Setup has no visible dialog). |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#genoffice) | Common | Partial | Design → Watermark: “Remove Watermark” and “Custom Watermark…” both apply to the whole document, not this section; after deleting and then inserting the text watermark “已改水印”, the picture watermark is deleted and the text is changed, but the new text watermark is added both to the original picture-watermark pages and to other sections; the dialog does not read the existing watermark, and the watermark object cannot be selected in header editing state either; Export check: Text watermark ['内部资料']→['已改水印']; the picture page has no picture watermark and has a text watermark overlaid on it |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#genoffice) | Common | Partial | Double-click the header to edit the first-page header ("（已改）" kept on export). Clearing "Different First Page" on the Header and Footer tab works on screen for the moment, but after saving, different first page is restored (export still has titlePg); turning off different first page was not saved.; Export check: The first-page header text was changed; Different first page is still on |
| [C06-02 Different odd and even](https://quirekit.github.io/docx-bench/en/probes/C06-02/index.md#genoffice) | Common | Partial | Double-click the footer and add text to the odd-page and even-page footers; both are kept on export. After editing and leaving, however, that footer no longer shows on screen, and when switching to the other footer in header/footer mode, input lands elsewhere; header/footer mode must be closed first and then double-click again. |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md#genoffice) | Common | Partial | Double-click the section 2 header, then Header and Footer → clear "Link to Previous"; the header can then be edited separately ("【第二节已断开】" added, section 1 unchanged, kept on export). After unlinking, clicking "Link to Previous" again has no effect: the button stays unselected and the link cannot be restored.; Export check: The header of section 2 differs from section 1 (unlinked and modified, but the link was not restored) |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#genoffice) | Common | Partial | Double-click the header to edit it: drag the floating picture B at the top right to the left and double-click the table cell to change "公开" to "内部"; export keeps the new position and text. After saving, however, the paragraph "浮动图片锚定在本段…" appears twice in the header, and after leaving header editing the header is temporarily not shown on screen. |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#genoffice) | Common | Partial | Header & Footer → Header from Top changed from 1 cm to 2 cm, taking effect and exporting header=1134; the header border can only be set by position through the Home → Paragraph Borders drop-down (after changing to the top border the original double bottom border is replaced), and in the header the Format → Borders and Shading… dialog is disabled as a whole, so line style and color cannot be changed |
| [C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md#genoffice) | Common | Partial | Table Layout → Split Cells can split the 2×2 merged cell into 4 cells; Merge is available only when a whole row/column is selected, and dragging or Shift-clicking B5 and C5 selects only text, so Merge Cells stays gray; Export check: Horizontal merges 4→2, vertically merged cells 5→3; split 4, new merges []; Split merged cell reflected, Merge two horizontal cells missing |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#genoffice) | Common | Partial | The text in the diagonal-header cell can be edited directly ("部门" changed to "部门名称") and is preserved; there is no usable entry to remove the diagonal line: Table Design → Borders → Diagonal Down Border can only add (when no cell is selected it is added to every cell of the whole table), and after selecting a cell, "No Border" clears the inner borders of the whole table, so the result of removing the diagonal line was not preserved; Export check: The text of the first cell was changed; the upper-left diagonal line is still there and the upper-right diagonal line is still there; reflected: header text changed, missing: diagonal line deleted |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#genoffice) | Common | Partial | Table Design → Shading, Pen weight, Pen color and Borders can add light green shading and a 3 pt red outer border to a cell (first use Table Layout → Select → Select Cell, otherwise the outer border is added to the whole table); after undoing one whole-table outer border, the original 1.5 pt table outer border becomes thinner |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#genoffice) | Common | Partial | Table → Table Properties… → Table alignment: changed the centered table to right-aligned, which takes effect and is preserved; neither the properties dialog nor the ribbon has an input for table left indent, so the left indent cannot be changed; Export check: Centered table jc center→right (row level ['center']); left indent 840→840; reflected: change to right alignment; missing: change left indent. |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#genoffice) | Common | Partial | Picture Format → Wrap Text → Top and Bottom can change square to top and bottom (the picture is also moved to the center); the tight-wrap circle can be dragged into the middle of a paragraph and the text reflows, but for a picture set to wrap on both sides, the left side is left empty and the text is laid out only on the right. |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#genoffice) | Common | Partial | Selected the shape → Shape Format: changed shape fill to green, shape outline to red and weight to 3 pt, and double-clicking the shape can append text inside it; all preserved on export; the outline has only color and weight, with no dash style option |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#genoffice) | Common | Partial | After selecting the floating text box, the shape outline can be changed to red and is preserved on export; clicking or double-clicking the text in the text box cannot put the cursor into the text box, typed characters fall into the body text, and the text in the text box cannot be edited; Export check: Text boxes 4→4; text changes 0, border changes 1 |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#genoffice) | Common | Partial | Selected the VML rectangle text box → Shape Fill → yellow, and the interface turns yellow immediately; after saving, the exported v:rect is still fillcolor=#deebf7, and the change is not written back; Export check: Shapes 5→5; new fill colors: none; VML position styles changed: none (XML comparison only). |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#genoffice) | Common | Partial | Add a paragraph and set it to Heading 2 through the Styles pane; after References → Update Table, the new entry appears; but the automatic numbering of the original entries (1, 1.1, 1.2.1, etc.) is all lost |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#genoffice) | Common | Partial | With the cursor at the end of the heading "2.1 示例表格" → Insert → Caption…: label "表" chosen, caption text entered and inserted, the new caption is "表 2-1 新增题注", the following three captions automatically change to 2-2, 2-3, 2-4, and the REF result referencing the table caption changes to "表 2-4" accordingly; exported as STYLEREF+SEQ fields, with correct result values; Export check: "表" captions 3→4; numbers [21, 2, 3, 4]; the numbers are not consecutive or are duplicated, and the following numbers are not advanced |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#genoffice) | Common | Partial | Insert → Cross-reference… can insert a REF field by heading text (automatically adding a _Ref bookmark to the heading), and the export is correct; but after changing the referenced heading "适用对象" to "适用对象与范围", Select All then F9 updates only the table of contents, the new reference still shows the old text, it does not update after reopening the file either, and the interface has no update-fields entry |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#genoffice) | Common | Partial | References → Insert Footnote adds a footnote before the original footnote, and the following numbers shift to 2, 3, 4; right-click footnote → Footnote and Endnote Options changes the number format to a, b, c and applies it; the new footnote text is saved but is not shown at the bottom of the page. |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#genoffice) | Common | Partial | Double-click the long footnote that spans pages to open a plain-text "Edit Footnote" box; add "【已改】" at the start and confirm. footnotes.xml is written on export and the three-part structure is kept, but the footnote does not refresh on screen; the file must be reopened to show the new text. Footnotes can only be edited as plain text, not formatted. |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#genoffice) | Common | Partial | The check box can be checked with a click, and export is w14:checked=1; text can be typed in the plain text control, but after export that w:sdt disappears and only plain text remains; the drop-down list and date control are shown as plain text, and neither click nor right-click gives an option list or date picker.; Export check: Reflected 1/4: check box; export defect: plain text. |

### Screenshots of editing deductions

*C09-01 Column chart and bar chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C09/edit/C09-03-after.webp)

*C13-04 Matrix and piecewise function · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

*C01-01 Separate East Asian and Latin fonts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C01/edit/C01-01-after.webp)

*C02-02 Indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C02/edit/C02-02-after.webp)

*C04-02 Chinese numbering · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-02-after.webp)

*C04-03 Heading numbering linked to heading styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-03-after.webp)

*C04-05 Legal-style numbering · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-05-after.webp)

*C04-06 Bullets · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C04/edit/C04-06-after.webp)

*C05-02 Margins and gutter · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-02-after.webp)

*C05-03 Section break types · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-03-after.webp)

*C05-09 Text watermark and picture watermark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-09-after.webp)

*C06-01 Different first page · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-01-after.webp)

*C06-02 Different odd and even · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-02-after.webp)

*C06-03 Link to previous section and unlink · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-03-after.webp)

*C06-06 Pictures, tables and floating objects in headers · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-06-after.webp)

*C06-07 Header border line and distance from the edge · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C06/edit/C06-07-after.webp)

*C07-01 Horizontal and vertical merging · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

*C07-05 Diagonal header · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-05-after.webp)

*C07-09 Border conflicts and cell shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

*C07-10 Table alignment and indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-after.webp)

*C08-02 Wrapping style · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-02-after.webp)

*C08-05 Preset shapes with fill and line · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-05-after.webp)

*C08-08 Text box and linked text boxes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-08-after.webp)

*C08-12 VML legacy shapes · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C08/edit/C08-12-after.webp)

*C10-01 Table of contents · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-01-after.webp)

*C10-02 Caption · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C10/edit/C10-03-after.webp)

*C11-01 Footnote number format and per-page restart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-01-after.webp)

*C11-02 Long footnote continued across pages · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C11/edit/C11-02-after.webp)

*C15-01 Content controls · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C15/edit/C15-01-after.webp)

## Round trip deductions (0 below full marks, 121 full marks)

No deductions.

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-genoffice/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-genoffice/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-genoffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-genoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-genoffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-genoffice/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-genoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/genoffice-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
