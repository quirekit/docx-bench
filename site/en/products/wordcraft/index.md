# WordCraft: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/wordcraft/ · zh-CN: https://quirekit.github.io/docx-bench/products/wordcraft/index.md · en: https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md

Peer · ranked #6 by total score

- **Version tested**: 0.20.1 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: Desktop app from GitHub Releases
- **DOCX read/write**: In-house Rust implementation
- **Project**: [https://github.com/storytold/wordcraft](https://github.com/storytold/wordcraft)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) | **78.4** | 72.9 | 77.4 | 93.8 | 75.0 | 67.9 | 66.7 | 0.20.1 |

many deviations, few errors on display; the main errors are decimal tab stops, punctuation compression, picture bullets, combo charts, and a text watermark spreading across the whole document.

Results reflect only the version tested. Later updates to WordCraft are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (49 below full marks, 68 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#wordcraft) | Common | Wrong | Left, center and right tab stops and the four leaders are correct, but the decimal-aligned tab stop is laid out right-aligned, with the decimal points of the numbers not lined up. |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#wordcraft) | Common | Wrong | Punctuation compression does not take effect (consecutive punctuation is not compressed to half width), and in the default paragraph the full stop does not hang outside the line end but carries the previous character to the next line; the paragraphs with overflow off, first/last control off and auto space between Asian and Latin text are correct; round trip: Word opens it with the same display, but the export changes characterSpacingControl from compressPunctuation to doNotCompress |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#wordcraft) | Common | Wrong | Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •, and the level-5 SimSun ● becomes smaller; round trip: the export loses the picture bullets (lvlPicBulletId and the image), and they become dots in Word |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#wordcraft) | Common | Wrong | The text watermark and washout picture watermark are themselves correct, but the text watermark spreads to every page of the document (including the picture watermark page and the C05-10 section whose header is empty); after the round trip the text watermark in Word is only two very faint diagonal lines and appears on every page of the document, and the picture watermark is preserved |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#wordcraft) | Common | Missing | Neither diagonal line of the top-left and backslash cells is shown; export loses tl2br/tr2bl, and the diagonal lines also disappear in Word. |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#wordcraft) | Common | Wrong | The ellipse's diagonal-hatch pattern fill displays as solid red, the cloud displays as an ellipse, and the star's double-line border displays as a thick single line; after the round trip these three are likewise lost |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#wordcraft) | Common | Wrong | The combo chart lacks the year-over-year growth line and the secondary axis on the right and shows only columns; the dashed registrations line in the line chart is drawn solid (should be dashed), and the legend marker is a square |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#wordcraft) | Common | Deviation | Yellow and green highlight and gray shading are correct, and pct25 pattern shading is not shown; round trip: pattern shading is exported as a solid white fill and lost in Word |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#wordcraft) | Common | Deviation | Dot-type emphasis marks are drawn above the characters (Word: below), and comma-shaped emphasis marks are drawn as small dots above the characters |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#wordcraft) | Common | Deviation | Left, center, right and justified alignment are correct; distributed alignment breaks English into letters on the last line to stretch it letter by letter (Word distributes by word); after the round trip, the line-break position of the first line of the justified paragraph changes slightly. |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#wordcraft) | Common | Deviation | Same-border paragraphs merge, and different colors and different indents each form their own box, correctly; the between line (between) in the second group of paragraphs is not shown. |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#wordcraft) | Common | Deviation | Paragraph style bold + character style bold should toggle to not bold, but the product still shows bold; the other overrides are correct; font substitution: KaiTi displays as a SimHei-like font; the 1.5-line paragraph's line spacing is about twice Word's (document grid, not downgraded) |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#wordcraft) | Common | Deviation | Number format is correct, but an extra tab gap follows level-1 “一、”, and “总则” and “职责” shift clearly to the right |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#wordcraft) | Common | Deviation | Two columns, unequal three columns and column break are correct, but an extra line between is drawn before the empty third column |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#wordcraft) | Common | Deviation | Chinese characters are laid out on the 28-characters / 22-lines grid, but Latin text and digits do not fall into the character grid (the title "C05-05", "28字" and "22行" are squeezed together) |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#wordcraft) | Common | Deviation | Header in-line picture and floating picture are positioned correctly, but the row height of the header 2×2 table is too small and the text touches the top border line |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#wordcraft) | Common | Deviation | Cell margins and vertical alignment are correct, and in "Rotate 90 degrees" the digits "90" are shown upside down as "06" |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#wordcraft) | Common | Deviation | The A2/A3 border conflict is shown as a blue line (Word shows a red double line), the 25% pattern shading is missing and shown as a white background, and horizontal-stripe shading is shown as solid |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#wordcraft) | Common | Deviation | Column counts of each row and gridBefore/gridAfter are structurally correct, but the 6 columns are not evenly divided (first and last columns too wide, middle columns too narrow). |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#wordcraft) | Common | Deviation | VML rectangle, gradient ellipse and triangle are correct; the floating rounded rectangle is shifted right and down with its shadow missing, and body text also wraps on its right side; the purple dashed arrow is shown as a solid line; the same changes after the round trip |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#wordcraft) | Common | Deviation | The data and colors of the two charts are correct, but the axis scales differ: the column chart's vertical axis maximum is 175 with step 25 (Word 180, step 20), and the bar chart's horizontal axis goes to 500 with step 100 (Word 450, step 50) |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#wordcraft) | Common | Deviation | Pie and doughnut slices are correct, but the “category: percentage” data labels are all not displayed |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#wordcraft) | Common | Deviation | Circled numbering and per-page restart are correct, but the numbers in the body and footnote area are not superscript and are shown at body font size. |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#wordcraft) | Common | Deviation | Continuation across pages and “(continued on next page)” are correct, but the numbers are shown as circled ①② (should be Arabic numerals 1, 2) and are not superscript, and the continuation separator spans the full width (a short line in Word) |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#wordcraft) | Common | Deviation | According to the PDF with margin comments (pages-markup): comments and replies are shown as a thread, but resolved comments are not grayed out, and the comment range highlight starts from the paragraph start (it should cover only the commented text) |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#wordcraft) | Common | Deviation | According to the PDF with margin comments (pages-markup): tracked changes are colored by author, but the two comments by C and D are merged into one box in the same color, and the comment range highlight starts from the paragraph start |
| [C13-01 Inline equation](https://quirekit.github.io/docx-bench/en/probes/C13-01/index.md#wordcraft) | Common | Deviation | The skewed fraction 3/8 is shrunk to small superscript and subscript glyphs, clearly smaller than Word's full-size skewed fraction; the other inline equations match |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#wordcraft) | Common | Deviation | The line spacing between the three equations is compressed so they almost touch, and the nested fraction 1/2 has too small a font size |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#wordcraft) | Common | Deviation | The integral sign, double-integral sign and summation sign are drawn at inline size and look small, the integral limits sit right against the integral sign, and equation line spacing is squeezed |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#wordcraft) | Ordinary | Wrong | The drop cap “春” and the in-margin “夏” are drawn as giant characters far taller than three lines, covering the heading, and “夏” extends past the left edge of the page; round trip: the horizontal anchor of the in-margin first letter changes from page to text, so in Word “夏” is no longer in the left margin and becomes an ordinary drop cap |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#wordcraft) | Ordinary | Wrong | The text box centered relative to the column does not land at the top of the right column but overlaps the text box positioned relative to the paragraph; the second line of text in several text boxes is cut off; the position and wrapping of the character-positioned box differ |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#wordcraft) | Ordinary | Wrong | The warped Bezier curve becomes a polyline, the dot at the start of the straight line becomes an arrow, the left-right arrow becomes a right arrow, and the curved arrow becomes a gray rectangle; after the round trip the curve warp, left-right arrow and curved arrow are likewise lost |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#wordcraft) | Ordinary | Wrong | The gradient is missing and shows as dark gray, the arch text and wave text are both not warped into straight text, and the wave text color is wrong; after the round trip the gradient and arch are restored, but the wave text is enlarged and flattened |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md#wordcraft) | Ordinary | Wrong | Chinese characters in the field results are missing: the date is shown as "2026 12 6" without the year/month/day characters, the subject property is only "DOCX", and the Chinese in the file name is lost. |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md#wordcraft) | Ordinary | Wrong | Chinese characters in merge field names are missing; «收件人» and the like are shown as garbled text or blank. After the round trip, the salutation "先生" becomes "女". |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#wordcraft) | Ordinary | Missing | Horizontal in vertical does not take effect; “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; round trip: horizontal in vertical is preserved |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#wordcraft) | Ordinary | Missing | Combine characters (two lines in one) does not take effect: shown as ordinary single-line text and the brackets are lost. Round trip: combine characters and the brackets are kept. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#wordcraft) | Ordinary | Missing | The content of the combined characters is not shown at all; only the punctuation before and after remains. Round trip: the eq field is kept, but the 5 pt font size inside the field is lost, and the two lines of text overlap at body font size. |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#wordcraft) | Ordinary | Deviation | The red double-line character border is drawn as a single thick line, and the spacing between its line and the previous line is too small |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#wordcraft) | Ordinary | Deviation | Shadow and outline match the Word reference; engrave and emboss are not displayed and are drawn as ordinary text |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#wordcraft) | Ordinary | Deviation | The page border is drawn as a 3 pt thick single line, losing the thick-outside/thin-inside or thin-outside/thick-inside double line; after the round trip the double line is preserved, but the measurement base changes from the page edge to the text, and the border moves inward |
| [C08-04 Crop, rotate and flip](https://quirekit.github.io/docx-bench/en/probes/C08-04/index.md#wordcraft) | Ordinary | Deviation | Crop, rotation and flip directions are correct, but the table rows are stretched by the rotated bounding box, so the layout differs from Word |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#wordcraft) | Ordinary | Deviation | The group and nested group contents are correct, but the floating copy sits too high, and the anchor paragraph is split above and below the group |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#wordcraft) | Ordinary | Deviation | Maximum of the vertical axis is 10 (Word: 12), the horizontal axis starts at 1 (Word: 0), and the points and trendline are correct |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#wordcraft) | Ordinary | Deviation | Short separator, continuation and “(continued on next page)” correct, but the numbering is shown as circled ①–④ (should be Arabic superscript numerals), and the continuation separator spans the full width (a short line in Word) |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#wordcraft) | Ordinary | Deviation | The enclosures are drawn about 30% larger than in Word, and adjacent enclosures touch. Round trip: the enclosed structure is kept, but the font size settings of the enclosure and character are lost, so the enclosure shrinks and the characters overflow it. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#wordcraft) | Ordinary | Deviation | Text box vertical text and whole-section vertical text (p07) both take effect, but the colon in the whole-section vertical text is not changed to the vertical glyph (two dots, horizontal); round trip: both vertical texts are preserved, and character spacing inside the text box is slightly tight |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#wordcraft) | Rare | Deviation | The canvas background color, border, connectors and picture are correct, but the "开始" and "结束" terminator shapes display as rounded rectangles; after the round trip the shapes likewise become rounded rectangles |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#wordcraft) | Rare | Deviation | Right-to-left paragraphs and table column order are correct, but in the RTL table cell "1 第一列" is shown as "第一列 1", with the number and text order reversed |

### Screenshots of display deductions

*C02-05 Tab stops · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p05.webp)

*C02-09 Asian typography · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p13.webp)

*C04-06 Bullets · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p06.webp)

*C05-09 Text watermark and picture watermark · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![WordCraft p15](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p15.webp)
- ![WordCraft p16](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p16.webp)

*C07-05 Diagonal header · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p08.webp)

*C08-05 Preset shapes with fill and line · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p05.webp)

*C09-02 Line chart and combo chart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p02.webp)

*C01-07 Highlight and character shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p07.webp)

*C01-09 Emphasis mark · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p09.webp)

*C02-01 Alignment · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p01.webp)

*C02-06 Paragraph borders and shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p06.webp)

*C03-05 Direct formatting overriding styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p06.webp)

*C04-02 Chinese numbering · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C04/p02.webp)

*C05-04 Columns · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p09.webp)

*C05-05 Document grid · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p10.webp)

*C06-06 Pictures, tables and floating objects in headers · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C06/p13.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p09.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p12.webp)

*C07-11 Irregular table · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p14.webp)

*C08-12 VML legacy shapes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p12.webp)

*C09-01 Column chart and bar chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p01.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p03.webp)

*C11-01 Footnote number format and per-page restart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p01.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p02.webp)

*C11-02 Long footnote continued across pages · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p03.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p04.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p05.webp)

*C12-05 Comments, replies and resolved · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p05.webp)

*C12-06 Multiple authors · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C12/p06.webp)

*C13-01 Inline equation · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p01.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p03.webp)

*C13-05 Integral, summation and limit · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p05.webp)

*C02-08 Drop cap and in margin · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p12.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p03.webp)

*C08-06 Freeform curve and arrow · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p06.webp)

*C08-10 WordArt · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p10.webp)

*C10-05 Date and document property fields · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p05.webp)

*C10-07 Mail merge field · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C10/p07.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p03.webp)

*C14-04 Combine characters (two lines in one) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p05.webp)

*C01-08 Character border · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p08.webp)

*C01-12 Text effects · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C01/p12.webp)

*C05-06 Page border · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p11.webp)

*C08-04 Crop, rotate and flip · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p04.webp)

*C08-07 Group object · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p07.webp)

*C09-04 Scatter chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C09/p04.webp)

*C11-04 Footnote separator and continuation separator · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p07.webp)
- ![WordCraft p08](https://quirekit.github.io/docx-bench/img/wordcraft/C11/p08.webp)

*C14-02 Enclosed characters · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p02.webp)

*C14-06 Vertical text · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C14/p06.webp)

*C08-11 Drawing canvas · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![WordCraft p11](https://quirekit.github.io/docx-bench/img/wordcraft/C08/p11.webp)

*C16-01 Right-to-left paragraphs and tables · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C16/p01.webp)

## Editing deductions (25 below full marks, 48 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#wordcraft) | Common | Preserved only | Dot-type emphasis marks display correctly; neither the ribbon, the Font dialog (⌘D) nor the right-click menu has an emphasis mark entry, so an emphasis mark cannot be added; Export check: There is no way to add an emphasis mark or change its type |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md#wordcraft) | Common | Preserved only | Section 2 correctly inherits the header of section 1, but Insert → Header, the right-click menu and Page Setup have no “Link to Previous”, so neither unlinking nor relinking is possible |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#wordcraft) | Common | Preserved only | The existing PAGE/NUMPAGES/SECTIONPAGES footer is displayed correctly; Insert → Page number → "第 X 页，共 Y 页" inserts nothing when clicked in either the body or the footer, and the saved XML has no new field either; Export check: "第 X 页 共 Y 页" 2→2 places, PAGE fields 2→2, NUMPAGES fields 2→2 |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#wordcraft) | Common | Unavailable | Neither the top-left diagonal line nor the backslash diagonal line is shown; the cell is only plain text; the border dialog has no diagonal line option either, so diagonal lines cannot be changed or deleted.; Export check: The text of the first cell was not changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#wordcraft) | Common | Damaged | Table Design → Shading can change a cell’s color; Table Design → Borders applies to the whole table even after first choosing “Select cells”, and the original red double line, green 3 pt and blue dashed cell borders are all unified into a thin black line (the border change was undone); Export check: Cells with changed borders: 0, changed shading: 1; no table-level border change; reflected: cell shading, missing: cell borders |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#wordcraft) | Common | Preserved only | The chart is displayed correctly; selecting, double-clicking and right-clicking offer no entry for editing data or the title (right-click has only generic text items and text wrapping).; Export check: Charts with changed data none, charts with changed title none (cached values only; the embedded workbook was not checked) |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#wordcraft) | Common | Preserved only | The line chart displays, but there is no chart editing entry, so the series color and data markers cannot be changed (the registrations series is also not shown as a dashed square); Export check: Lines with changed color none, lines with changed markers none |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#wordcraft) | Common | Preserved only | The pie chart can be displayed (data labels not shown), and there is no chart editing entry, so slice values and data labels cannot be changed; Export check: Series with changed values: none, series with changed data labels: none |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#wordcraft) | Common | Partial | Home → Subscript button changes the superscript of m² to subscript: succeeded; the font dialog (⌘D) has only character spacing, with no position raise/lower, so raising by 3 pt cannot be done.; Export check: Superscript 1→1, subscript 1→2; new text raised 3 pt: none (the subscript was added elsewhere, and the superscript is still there) |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#wordcraft) | Common | Partial | In the font dialog (⌘D), changing expanded 3 pt to spacing -1 pt (condensed) takes effect; the ribbon, font dialog and paragraph tools have no character scale entry, so 200%→150% cannot be done.; Export check: Expanded line spacing ['-20'] (expected -20), scale line ['200'] (expected 150) |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#wordcraft) | Common | Partial | View → Outline → Level drop-down changed the “Outline level 2” paragraph to level 1, and the Navigation pane levels update; but the paragraph is given the Heading 1 style, its font size and color change, and the paragraph dialog has no outline level item |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#wordcraft) | Common | Partial | Home → Clear All Formatting also resets the paragraph style to body text; Ctrl+Space has no effect; only reapplying the "Heading 1" style to the paragraph removes the red and size Small 3 and restores the style formatting. |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#wordcraft) | Common | Partial | Multilevel List → Define New Multilevel List: change the level 1 format to "第%1、" and the start number to 3, and the current paragraph shows "第三、"; but it applies only to the current paragraph, the "二、职责" in the same list keeps the original format, and the list is split. The number style drop-down has no Chinese numerals. |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#wordcraft) | Common | Partial | Multilevel List → Define New Multilevel List → clear "Legal style numbering" at level 2, and the current paragraph becomes "一.1"; but it applies only to the current paragraph, and the next item in the same list still shows "1.2".; Export check: Only 1/3 of the level-2 sample items have legal style numbering turned off. |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#wordcraft) | Common | Partial | Layout → Margins → Custom Margins: change the top margin to 3 cm and the gutter to 1.5 cm, and the text area moves accordingly; the Page Setup dialog has no gutter position (left/top) option.; Export check: Margin changed: top; gutter width 567→850, gutter at top=False (gutter position not changed) |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#wordcraft) | Common | Partial | Layout → Breaks → Odd Page inserts an odd-page section break at the end of section 2, and the following text moves to the next odd page (total pages 17→19); Page Setup has no "Section start", so an existing section break cannot be changed from next page to continuous. |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#wordcraft) | Common | Partial | Design → Watermark → Custom Watermark changed the text to “仅供评测”; double-clicked the header to select the picture watermark and deleted it with the Delete key; Export check: Text watermark ['内部资料']→['仅供评测']; the picture page has no picture watermark and has a text watermark overlaid on it |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#wordcraft) | Common | Partial | In the header, Home → Borders → Borders and Shading changed the bottom border from a double line to a thick line; Page Setup has no header/footer distance from edge, so the distance cannot be changed; Export check: Header border changed ([('bottom', 'double', '6', '1f3864')]→[('bottom', 'double', '6', '1f3864'), ('bottom', 'thick', '6', '1f3864')]); header distance from edge 567→567 |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#wordcraft) | Common | Partial | Right-click → Insert → Insert Column to the Right and Delete → Delete Cells both run, but the inserted column is misaligned by one cell in row 2, which has leading spaces, and after deleting 2-4, the column widths of columns 1-5 in row 1 also change. |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#wordcraft) | Common | Partial | Shape Format → Shape Fill changes to dark green, and Format Shape changes the outline to a 3 pt dashed line; a shape that already has text can be double-clicked to add text, but the heart without text has no "Add Text" entry, and typing after double-clicking replaces the whole embedded shape. |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#wordcraft) | Common | Partial | References → Insert Caption has only the built-in labels Figure/Table/Equation, and inserting gives English Table 1, which does not connect to the document's "表" numbering (a new label needs Chinese to be typed, not verified this round); after copying an existing caption and select-all F9 to update fields, the following captions correctly shift to 表 2-3 and 2-4. |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#wordcraft) | Common | Partial | References → Cross-reference can insert a heading text reference (XNEW); the heading number and caption number references update correctly to 1.3 and 表 2-4 after F9, but after the referenced heading is changed to NEWY and the range to Z, neither right-click Update Field nor select-all F9 updates the heading text reference. |
| [C10-04 Hyperlinks and bookmarks](https://quirekit.github.io/docx-bench/en/probes/C10-04/index.md#wordcraft) | Common | Partial | Insert → Bookmark can create bkx, and Insert hyperlink with "Place in This Document" can link to bkx; but the link dialog does not show the existing address, so changing an external link requires reselecting the text and setting the address again (ex.org), and after resetting, the link and the new link both lack hyperlink style |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#wordcraft) | Common | Partial | References → Insert Endnote adds an endnote (nen), and the following numbers shift to iii and iv; in the Footnote and Endnote dialog, changing the endnote position from end of section to end of document moves this section's endnotes to the end of the document.; Export check: Endnote references 2→3; position sectEnd→docEnd; the position is not end of section. |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#wordcraft) | Common | Partial | Review → Show Markup has only "All Markup / No Markup", and the Accept menu has neither filtering by reviewer nor "Accept All Changes Shown"; the only way is to place the cursor in each of Reviewer 甲's insertions and Accept; export keeps the changes of the other three authors. |

### Screenshots of editing deductions

*C01-09 Emphasis mark · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-09-after.webp)

*C06-03 Link to previous section and unlink · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-03-after.webp)

*C06-05 Page X of Y · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-05-after.webp)

*C07-05 Diagonal header · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-05-after.webp)

*C07-09 Border conflicts and cell shading · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-after.webp)

*C09-01 Column chart and bar chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C09/edit/C09-03-after.webp)

*C01-05 Superscript and subscript, raised and lowered position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C01/edit/C01-06-after.webp)

*C02-10 Outline level · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C02/edit/C02-10-after.webp)

*C03-05 Direct formatting overriding styles · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C03/edit/C03-05-after.webp)

*C04-02 Chinese numbering · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-02-after.webp)

*C04-05 Legal-style numbering · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C04/edit/C04-05-after.webp)

*C05-02 Margins and gutter · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-02-after.webp)

*C05-03 Section break types · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-03-after.webp)

*C05-09 Text watermark and picture watermark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-09-after.webp)

*C06-07 Header border line and distance from the edge · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C06/edit/C06-07-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-after.webp)

*C08-05 Preset shapes with fill and line · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C08/edit/C08-05-after.webp)

*C10-02 Caption · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-03-after.webp)

*C10-04 Hyperlinks and bookmarks · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C10/edit/C10-04-after.webp)

*C11-03 Endnote position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C11/edit/C11-03-after.webp)

*C12-06 Multiple authors · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C12/edit/C12-06-after.webp)

## Round trip deductions (15 below full marks, 103 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#wordcraft) | Common | Lost | Neither diagonal line of the top-left and backslash cells is shown; export loses tl2br/tr2bl, and the diagonal lines also disappear in Word. |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#wordcraft) | Common | Partial | Yellow and green highlight and gray shading are correct, and pct25 pattern shading is not shown; round trip: pattern shading is exported as a solid white fill and lost in Word |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#wordcraft) | Common | Partial | Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •, and the level-5 SimSun ● becomes smaller; round trip: the export loses the picture bullets (lvlPicBulletId and the image), and they become dots in Word |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#wordcraft) | Common | Partial | The text watermark and washout picture watermark are themselves correct, but the text watermark spreads to every page of the document (including the picture watermark page and the C05-10 section whose header is empty); after the round trip the text watermark in Word is only two very faint diagonal lines and appears on every page of the document, and the picture watermark is preserved |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#wordcraft) | Common | Partial | The ellipse's diagonal-hatch pattern fill displays as solid red, the cloud displays as an ellipse, and the star's double-line border displays as a thick single line; after the round trip these three are likewise lost |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#wordcraft) | Common | Partial | VML rectangle, gradient ellipse and triangle are correct; the floating rounded rectangle is shifted right and down with its shadow missing, and body text also wraps on its right side; the purple dashed arrow is shown as a solid line; the same changes after the round trip |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#wordcraft) | Ordinary | Partial | The drop cap “春” and the in-margin “夏” are drawn as giant characters far taller than three lines, covering the heading, and “夏” extends past the left edge of the page; round trip: the horizontal anchor of the in-margin first letter changes from page to text, so in Word “夏” is no longer in the left margin and becomes an ordinary drop cap |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#wordcraft) | Ordinary | Partial | The page border is drawn as a 3 pt thick single line, losing the thick-outside/thin-inside or thin-outside/thick-inside double line; after the round trip the double line is preserved, but the measurement base changes from the page edge to the text, and the border moves inward |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#wordcraft) | Ordinary | Partial | The warped Bezier curve becomes a polyline, the dot at the start of the straight line becomes an arrow, the left-right arrow becomes a right arrow, and the curved arrow becomes a gray rectangle; after the round trip the curve warp, left-right arrow and curved arrow are likewise lost |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#wordcraft) | Ordinary | Partial | The gradient is missing and shows as dark gray, the arch text and wave text are both not warped into straight text, and the wave text color is wrong; after the round trip the gradient and arch are restored, but the wave text is enlarged and flattened |
| [C10-06 Calculation fields and IF fields](https://quirekit.github.io/docx-bench/en/probes/C10-06/index.md#wordcraft) | Ordinary | Partial | After the round trip, the nested IF field result "条件成立" becomes "3". |
| [C10-07 Mail merge field](https://quirekit.github.io/docx-bench/en/probes/C10-07/index.md#wordcraft) | Ordinary | Partial | Chinese characters in merge field names are missing; «收件人» and the like are shown as garbled text or blank. After the round trip, the salutation "先生" becomes "女". |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#wordcraft) | Ordinary | Partial | The enclosures are drawn about 30% larger than in Word, and adjacent enclosures touch. Round trip: the enclosed structure is kept, but the font size settings of the enclosure and character are lost, so the enclosure shrinks and the characters overflow it. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#wordcraft) | Ordinary | Partial | The content of the combined characters is not shown at all; only the punctuation before and after remains. Round trip: the eq field is kept, but the 5 pt font size inside the field is lost, and the two lines of text overlap at body font size. |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#wordcraft) | Rare | Partial | The canvas background color, border, connectors and picture are correct, but the "开始" and "结束" terminator shapes display as rounded rectangles; after the round trip the shapes likewise become rounded rectangles |

### Screenshots of round trip deductions

*C07-05 Diagonal header · Round trip Lost · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C07/reopen/export/p08.webp)

*C01-07 Highlight and character shading · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C01/reopen/export/p07.webp)

*C04-06 Bullets · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C04/reopen/export/p06.webp)

*C05-09 Text watermark and picture watermark · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p15.webp)

*C08-05 Preset shapes with fill and line · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p05.webp)

*C08-12 VML legacy shapes · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p12.webp)

*C02-08 Drop cap and in margin · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C02/reopen/export/p12.webp)

*C05-06 Page border · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C05/reopen/export/p11.webp)

*C08-06 Freeform curve and arrow · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p06.webp)

*C08-10 WordArt · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p10.webp)

*C10-06 Calculation fields and IF fields · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p06.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p06.webp)

*C10-07 Mail merge field · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p07.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C10/reopen/export/p07.webp)

*C14-02 Enclosed characters · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p02.webp)

*C14-05 Combine characters (merged characters) · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C14/reopen/export/p05.webp)

*C08-11 Drawing canvas · Round trip Partial · Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C08/reopen/export/p11.webp)

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-wordcraft/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-wordcraft/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-wordcraft/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-wordcraft/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/mroffice-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-wordcraft/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-wordcraft/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/wordcraft-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
