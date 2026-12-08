# ONLYOFFICE: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/onlyoffice/ · zh-CN: https://quirekit.github.io/docx-bench/products/onlyoffice/index.md · en: https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md

Benchmark · ranked #9 by total score

- **Version tested**: Docs Community / Desktop 10.0.0 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: Docs Community Edition (docker)
- **DOCX read/write**: Native OOXML
- **Project**: [https://github.com/ONLYOFFICE/DocumentServer](https://github.com/ONLYOFFICE/DocumentServer)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) | **74.7** | 68.0 | 80.1 | 83.1 | 69.4 | 65.1 | 50.0 | Docs Community / Desktop 10.0.0 |

the two display almost identically. Underline styles, distributed alignment, emphasis marks, phonetic guides, document grid, odd/even-page section breaks and picture bullets are the main gaps among common probes, and round trips mostly drop these settings too.

Results reflect only the version tested. Later updates to ONLYOFFICE are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (50 below full marks, 68 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#onlyoffice) | Common | Wrong | Double, thick, dotted, wavy, dashed and dot-dash are all drawn as plain single lines, words-only underline is drawn as a continuous line, and the underline color is not shown as red. Round trip: double, thick, dotted, wavy, dashed, dot-dash and words-only underlines all become single, and the underline color is lost. |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#onlyoffice) | Common | Wrong | Expanded and condensed take effect; scale 200% and 50% do not take effect and are shown at 100%; round trip: expanded and condensed character spacing is kept, and the 200%/50% scale is lost |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#onlyoffice) | Common | Missing | Neither kind of emphasis mark is shown; round trip: the emphasis marks are lost |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#onlyoffice) | Common | Wrong | Distributed alignment does not take effect: the last line and the single-line short paragraph are shown left-aligned; round trip: distributed alignment is lost |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#onlyoffice) | Common | Wrong | The decimal tab stop does not take effect and the numbers sit right against the labels. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts. |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#onlyoffice) | Common | Wrong | Punctuation compression does not take effect; the full stop does not hang outside the line end; no space is added automatically between Asian and Latin text or between Chinese and digits; round trip: the paragraph settings turning off kinsoku, punctuation overflow and auto space between Asian and Latin text are lost |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#onlyoffice) | Common | Wrong | "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#onlyoffice) | Common | Wrong | Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •; round trip: picture bullets are lost and become dots |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#onlyoffice) | Common | Wrong | Odd-page and even-page section breaks are treated as next page: no blank page is inserted, section 3 lands on even page 6 and section 4 on odd page 7. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts. |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#onlyoffice) | Common | Missing | The document grid does not take effect: character spacing and line spacing both follow ordinary layout, and each line holds far more than 28 characters; round trip: the document grid (28 characters per line, 22 lines per page) is lost |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#onlyoffice) | Common | Missing | Neither diagonal header is shown; after the round trip the diagonal lines are still there in Word; round trip: the cell diagonal lines are lost |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#onlyoffice) | Common | Wrong | The "vertical text" cell is shown horizontally, and the other directions and alignments are correct; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#onlyoffice) | Common | Wrong | Linked text boxes do not flow: the second box is empty and the text of the first box overflows; round trip: the text box link is lost, the second box is empty, and the text of the first box is cut off |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#onlyoffice) | Common | Wrong | Footnote numbers are shown as Arabic numerals 1, 2, 3 instead of circled numerals; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#onlyoffice) | Common | Missing | The base text with phonetic guides and the pinyin are not shown ("拼音指南", "长大、银行、重复" and "饕餮" all disappear); round trip: the pinyin is lost together with the base text. |
| [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md#onlyoffice) | Common | Deviation | All kinds of line spacing take effect, but the document grid (15.6 pt) is not used as the base, and single and multiple line spacing are both smaller than in Word (2.5 lines is about 34 pt; Word about 39 pt). Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts. |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#onlyoffice) | Common | Deviation | The text watermark is correct; the picture watermark is not washed out and shows in the original dark colors; round trip: the text watermark is preserved, the picture watermark's washout effect is lost |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#onlyoffice) | Common | Deviation | Header and footer distance from the edge is correct, but the header double-line bottom border is shown as a single thin line; round trip: the header double-line bottom border becomes a single line |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#onlyoffice) | Common | Deviation | The A2/A3 border conflict is shown in blue (Word shows a red double line); horizontal-stripe shading is shown as solid; round trip: the red double bottom border is lost, while the green line and the shading are kept |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#onlyoffice) | Common | Deviation | All six wrapping types take effect; a large blank gap appears in the middle of the first line of the through wrapping; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#onlyoffice) | Common | Deviation | The star's 4.5 pt double-line border displays as a thick single line, the rest is correct; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#onlyoffice) | Common | Deviation | Web interface: wrapping of the VML rectangle text box, triangle and floating rounded rectangle is correct; the ellipse gradient runs light at top to dark at bottom (light left to dark right in Word); the arrowhead at the end of the dashed arrow is slightly larger than in Word; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#onlyoffice) | Common | Deviation | The data labels of pie slices 丙 and 丁 are placed outside the slices (inside in Word); judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#onlyoffice) | Common | Deviation | Continuation across pages takes effect, but the “(continued on next page)” notice is missing, the continuation separator spans the full width (a short line in Word), and an extra blank page appears before this probe; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#onlyoffice) | Common | Deviation | The endnote position is correct, but there is an extra blank page before this probe. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts. |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#onlyoffice) | Common | Deviation | Web interface: the comment range is highlighted, but the page shows no comment boxes, and content, replies and resolved status require opening the comment sidebar; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#onlyoffice) | Common | Deviation | Web interface: tracked changes are colored by author; comments show only a range highlight, and the content requires opening the comment sidebar; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#onlyoffice) | Common | Deviation | The line spacing of the three equations is compressed, and the cube root index "3" is positioned too high; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#onlyoffice) | Common | Deviation | The line spacing of the equations is compressed, and the positions of the integral limits differ slightly from Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#onlyoffice) | Ordinary | Missing | The character borders are not shown. Round trip: the character borders are lost. |
| [C01-10 Hidden text](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md#onlyoffice) | Ordinary | Wrong | The hidden text “这是一段隐藏文字” is displayed; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#onlyoffice) | Ordinary | Missing | Shadow, outline, engrave and emboss are all not displayed; round trip: shadow, outline, engrave and emboss are lost |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#onlyoffice) | Ordinary | Missing | The content of both pages is top-aligned and the vertical alignment does not take effect; round trip: page vertical centering and bottom alignment are lost |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#onlyoffice) | Ordinary | Wrong | The box centered relative to the column is misplaced to the left and overlaps the paragraph-positioned box; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#onlyoffice) | Ordinary | Missing | The enclosed characters are not shown at all. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#onlyoffice) | Ordinary | Missing | Horizontal in vertical does not take effect and is shown as ordinary text; round trip: horizontal in vertical is lost |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#onlyoffice) | Ordinary | Missing | Combine characters (two lines in one) does not take effect: shown as ordinary single-line text. Round trip: combine characters is lost and becomes a single line. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#onlyoffice) | Ordinary | Missing | The content of the combined characters is not shown. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#onlyoffice) | Ordinary | Wrong | The text inside the text box runs vertically but the Chinese glyphs lie sideways; whole-section vertical text (p07) is displayed as horizontal; round trip: the text box vertical text is preserved, the whole-section vertical text is lost |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#onlyoffice) | Ordinary | Missing | The result "乙方案" of the drop-down form field is not shown, and the check box is correct; round trip: the form fields display normally, but calculate on exit and the default drop-down item are lost |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#onlyoffice) | Ordinary | Deviation | Drop cap and in margin both take effect; the dropped letter sits too high, and the indent of line 4 differs from Word; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#onlyoffice) | Ordinary | Deviation | Border position and color are correct, but it is displayed as a single line and the double-line style is lost; round trip: the thick-thin double page border becomes a single line |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#onlyoffice) | Ordinary | Deviation | Line-end arrowheads are clearly larger than in Word; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#onlyoffice) | Ordinary | Deviation | The floating group is inserted after the first line of the paragraph, splitting the paragraph; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#onlyoffice) | Ordinary | Deviation | Web interface: gradient fill and outline take effect (no SimHei, glyphs replaced with a light face); the arch and wave warps bend but clearly weaker than in Word; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#onlyoffice) | Ordinary | Deviation | Short separator correct, footnote 4 fits whole on this page and is not continued, and the continuation separator and notice do not appear; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#onlyoffice) | Ordinary | Deviation | Automatic spacing between Chinese and English does not take effect ("Word测试2026年版本v1.2"); round trip: "turn off automatic spacing" is lost, and spacing is added between Chinese and English on that line again |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md#onlyoffice) | Ordinary | Deviation | Table row heights are not aligned to the grid by the compatibility rules and are shorter than in Word; round trip: compatibility mode changes from 11 to 15, and the table row height compatibility option is lost |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#onlyoffice) | Rare | Wrong | In the mixed line, "Word 2016" displays as "2016 Word"; the first column of the RTL table is at the far left, and the order of "第一列 1" inside the cell is reversed; round trip: right-to-left paragraphs are preserved, the table's right-to-left direction is lost, and the column order is reversed |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#onlyoffice) | Rare | Deviation | Objects inside the canvas are correct, but the canvas's light gray background and border are not displayed; round trip: the canvas's background color and border are lost |

### Screenshots of display deductions

*C01-03 Underline type · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p03.webp)

*C01-06 Character spacing and scale · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p06.webp)

*C01-09 Emphasis mark · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p09.webp)

*C02-01 Alignment · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p01.webp)

*C02-05 Tab stops · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p05.webp)

*C02-09 Asian typography · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p13.webp)

*C03-05 Direct formatting overriding styles · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p05.webp)

*C04-06 Bullets · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/p06.webp)

*C05-03 Section break types · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p07.webp)

*C05-05 Document grid · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p09.webp)

*C07-05 Diagonal header · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p08.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p09.webp)

*C08-08 Text box and linked text boxes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p08.webp)

*C11-01 Footnote number format and per-page restart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p01.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p02.webp)

*C14-01 Phonetic guide · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p01.webp)

*C02-03 Line spacing · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p03.webp)

*C05-09 Text watermark and picture watermark · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p14.webp)
- ![ONLYOFFICE p15](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p15.webp)

*C06-07 Header border line and distance from the edge · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/p14.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p12.webp)

*C08-02 Wrapping style · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p02.webp)

*C08-05 Preset shapes with fill and line · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p05.webp)

*C08-12 VML legacy shapes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p12.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/p03.webp)

*C11-02 Long footnote continued across pages · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p03.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p04.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p06.webp)

*C11-03 Endnote position · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p07.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p08.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p10.webp)

*C12-05 Comments, replies and resolved · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p05.webp)

*C12-06 Multiple authors · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/p06.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p03.webp)

*C13-05 Integral, summation and limit · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p05.webp)

*C01-08 Character border · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p08.webp)

*C01-10 Hidden text · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p10.webp)

*C01-12 Text effects · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/p12.webp)

*C05-08 Page vertical alignment · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p12.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p13.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p03.webp)

*C14-02 Enclosed characters · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p02.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p03.webp)

*C14-04 Combine characters (two lines in one) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p05.webp)

*C14-06 Vertical text · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/p06.webp)

*C15-03 Legacy form fields · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/p03.webp)

*C02-08 Drop cap and in margin · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p12.webp)

*C05-06 Page border · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p10.webp)

*C08-06 Freeform curve and arrow · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p06.webp)

*C08-07 Group object · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p07.webp)

*C08-10 WordArt · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p10.webp)

*C11-04 Footnote separator and continuation separator · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p09.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/p10.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p02.webp)

*C17-02 Compatibility mode · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/p02.webp)

*C16-01 Right-to-left paragraphs and tables · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/p01.webp)

*C08-11 Drawing canvas · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![ONLYOFFICE p11](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/p11.webp)

## Editing deductions (21 below full marks, 53 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#onlyoffice) | Common | Unavailable | All underlines are shown as black single lines and the underline color is not shown either; the Home tab has only a single-underline toggle, and Paragraph Advanced Settings → Font has no underline style or color, so it cannot be changed to wavy.; Export check: Still single, no color |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#onlyoffice) | Common | Unavailable | Emphasis marks are not displayed; neither the Home tab nor Advanced Paragraph Settings → Font has an emphasis mark setting, so it cannot be changed; Export check: There is no way to add an emphasis mark or change its type |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#onlyoffice) | Common | Unavailable | The Home tab and Paragraph Advanced Settings → Alignment have only left, center, right and justified, with no distributed alignment, so the centered paragraph cannot be changed to distributed; the existing distributed paragraph is shown as justified, and a single short line is not stretched to full width.; Export check: The alignment of the centered paragraph is center, not distributed. |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#onlyoffice) | Common | Unavailable | Consecutive punctuation is not compressed and no automatic space is added between Asian and Latin text, so the feature itself is not displayed; neither the paragraph advanced settings, the Layout tab nor File → Advanced settings has switches for punctuation compression or auto space between Asian and Latin text; Export check: Punctuation compression changed (characterSpacingControl compressPunctuation→doNotCompress, paragraph topLinePunct added 0); auto space between Asian and Latin text toggled in 0 places (off→on, counted only when the attribute is written explicitly) (2 more places went off→on but the attribute was omitted, possibly because the export dropped the attribute, so not counted) |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#onlyoffice) | Common | Preserved only | Legal-style numbering displays as usual; Home → Multilevel List dropdown → List Settings has only type, number format and levels, with no "Legal-style numbering" option, so it cannot be turned on or off; Export check: Level 2 is still in legal form (isLgl) |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#onlyoffice) | Common | Unavailable | The document grid is not displayed; Layout → Margins → Custom Margins and other page setup have no document grid setting (characters per line, lines per page), so it cannot be changed; Export check: The exported section has no docGrid. |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#onlyoffice) | Common | Unavailable | The diagonal line of the diagonal header is not displayed; neither the table right-click menu nor the Borders and Background in advanced table settings has a diagonal border, so it cannot be changed; Export check: The text of the first cell was not changed; both diagonal lines are absent from the export, which looks more like a loss on import than deleting one line |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#onlyoffice) | Common | Unavailable | The phonetic text of the phonetic guide is not displayed; neither the Home nor Insert tab has a phonetic guide entry, so it cannot be changed; Export check: There is no phonetic guide in the export (originally 11); the phonetic guides are lost. |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#onlyoffice) | Common | Partial | Selected the “expanded 3 pt” sample, right-click → Paragraph advanced settings → Font → Character spacing changed to -1 pt, and the text tightens; the dialog has no character scale item, the original 200% and 50% scales are also not displayed, and the scale cannot be changed; Export check: Expanded line spacing ['-20'] (expected -20), scale line ['None'] (expected 150) |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#onlyoffice) | Common | Partial | Home → Highlight changes yellow to green: succeeded; there is no character shading entry (only paragraph shading and highlight), so character shading cannot be added to text.; Export check: The yellow line sample became green; text newly given character shading: none |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#onlyoffice) | Common | Partial | Right-click → Paragraph Advanced Settings → Tabs: add a 300 pt right-aligned tab stop with a dot leader and delete the original 225.638 pt tab stop; takes effect. Alignment offers only left, center and right, with no decimal alignment, and the original decimal tab stop cannot be set back either.; Export check: Added tab stops [('right', 6000, 'dot')]; deleted tab stops [('decimal', 4513, 'none')] (the added one is not a decimal tab stop with a leader) |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#onlyoffice) | Common | Partial | Right-click → Paragraph Advanced Settings → Borders and Shading: change the red border to a 1.5 pt blue box and the shading to yellow; takes effect. Only weight and color can be chosen, with no line style options (dashed, double, etc.).; Export check: Border line style not changed, color changed, shading color changed |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#onlyoffice) | Common | Partial | Layout → Breaks → Insert Section Break → Odd Page can insert a new odd-page section break; an existing section break has no entry to change its type (no "Section start" setting), so changing next page to continuous requires deleting the section break and inserting it again. |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#onlyoffice) | Common | Partial | Double-click the header to edit it. Select the "内部资料" WordArt watermark in the middle of the page and change it to "绝密资料"; only this section is affected. Then enter the header of the picture-watermark page, select the picture watermark and delete it with Delete. Layout → Watermark → Custom Watermark recognizes the text watermark, but a text change is applied to all sections of the document, and it does not recognize the picture watermark; it can only be edited directly in the header. |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#onlyoffice) | Common | Partial | Double-click the header, Header and Footer → change Header from Top from 28.35 to 45 pt, and the header moves down; right-click the header paragraph → Paragraph Advanced Settings → Borders and Shading, change the bottom border to 1.5 pt red. Borders offer only weight and color, with no line styles such as double; the original double bottom border is shown as a single line. |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#onlyoffice) | Common | Partial | Right-click the centered table → Advanced Table Settings → Text Wrapping → Alignment right, and the table moves to the right; on the left-indented table, the same place changes "Indent from left" from 1.48 cm to 70 pt, and the table moves right accordingly.; Export check: Centered table jc center→right (row level ['center']); left indent 840→1400; the row-level jc still conflicts with the table level. |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#onlyoffice) | Common | Partial | Right-click "1-3" → Insert → Right column adds a column to each row; right-click "2-3" → Delete → Cell (shift left) deletes that cell. When the column is inserted, rows 3 and 5 gain an extra space before the cell that spans columns, and the spanning position of 3-2 and 5-2 shifts right by one cell, misaligned with the columns above. |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#onlyoffice) | Common | Partial | After selecting the line chart, clicked the “访问量” line and changed the line to green in the right Shape Settings; then clicked that series’ data markers and changed the marker fill and border to green too. Advanced chart settings only have show/hide markers, with no marker shape or size options; Export check: Lines with changed color ['访问量'], lines with changed markers none |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#onlyoffice) | Common | Partial | Selected the pie chart, Chart Design → Edit Data changed product 丁 from 14 to 30, and the proportions of all slices are recalculated correctly; Chart Elements → Data Labels → Center can move the labels, but a value like “3000%” immediately appears in the label; the data labels in advanced chart settings have only series name, category name and value, with no percentage option, so the original “category: percentage” label cannot be kept |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#onlyoffice) | Common | Partial | References → Footnotes → Insert Footnote can add a footnote, and the following numbers shift; note settings take effect after changing the number format to i, ii, iii with restart each page (when "Apply changes to" is set to "Current section", it actually changed the last section of the document; "Whole file" must be chosen). But the original circled-number format is not shown (shown as 1, 2, 3), the format field in the settings box shows "15" and the numbering field shows "每节重编行号", and the format list has no circled numbers, so the original format cannot be restored. |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#onlyoffice) | Common | Partial | Accept on the Collaboration tab has only "current change/all changes", and the display mode has no filtering by reviewer; the only way is to use Next to see the authors in the balloons one by one and manually accept reviewer A's "第一阶段" insertion, so changes of a single author cannot be accepted at once |

### Screenshots of editing deductions

*C01-03 Underline type · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-03-after.webp)

*C01-09 Emphasis mark · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-09-after.webp)

*C02-01 Alignment · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-01-after.webp)

*C02-09 Asian typography · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-09-after.webp)

*C04-05 Legal-style numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/edit/C04-05-after.webp)

*C05-05 Document grid · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-05-after.webp)

*C07-05 Diagonal header · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-05-after.webp)

*C14-01 Phonetic guide · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/edit/C14-01-after.webp)

*C01-06 Character spacing and scale · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/edit/C01-07-after.webp)

*C02-05 Tab stops · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-05-after.webp)

*C02-06 Paragraph borders and shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/edit/C02-06-after.webp)

*C05-03 Section break types · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-03-after.webp)

*C05-09 Text watermark and picture watermark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-09-after.webp)

*C06-07 Header border line and distance from the edge · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/edit/C06-07-after.webp)

*C07-10 Table alignment and indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-after.webp)

*C09-02 Line chart and combo chart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C09/edit/C09-03-after.webp)

*C11-01 Footnote number format and per-page restart · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C11/edit/C11-01-after.webp)

*C12-06 Multiple authors · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/edit/C12-06-after.webp)

## Round trip deductions (32 below full marks, 85 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#onlyoffice) | Common | Lost | Double, thick, dotted, wavy, dashed and dot-dash are all drawn as plain single lines, words-only underline is drawn as a continuous line, and the underline color is not shown as red. Round trip: double, thick, dotted, wavy, dashed, dot-dash and words-only underlines all become single, and the underline color is lost. |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#onlyoffice) | Common | Lost | Neither kind of emphasis mark is shown; round trip: the emphasis marks are lost |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#onlyoffice) | Common | Lost | The document grid does not take effect: character spacing and line spacing both follow ordinary layout, and each line holds far more than 28 characters; round trip: the document grid (28 characters per line, 22 lines per page) is lost |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#onlyoffice) | Common | Lost | Neither diagonal header is shown; after the round trip the diagonal lines are still there in Word; round trip: the cell diagonal lines are lost |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#onlyoffice) | Common | Lost | Linked text boxes do not flow: the second box is empty and the text of the first box overflows; round trip: the text box link is lost, the second box is empty, and the text of the first box is cut off |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#onlyoffice) | Common | Lost | The base text with phonetic guides and the pinyin are not shown ("拼音指南", "长大、银行、重复" and "饕餮" all disappear); round trip: the pinyin is lost together with the base text. |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#onlyoffice) | Common | Partial | Expanded and condensed take effect; scale 200% and 50% do not take effect and are shown at 100%; round trip: expanded and condensed character spacing is kept, and the 200%/50% scale is lost |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#onlyoffice) | Common | Partial | Distributed alignment does not take effect: the last line and the single-line short paragraph are shown left-aligned; round trip: distributed alignment is lost |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#onlyoffice) | Common | Partial | Punctuation compression does not take effect; the full stop does not hang outside the line end; no space is added automatically between Asian and Latin text or between Chinese and digits; round trip: the paragraph settings turning off kinsoku, punctuation overflow and auto space between Asian and Latin text are lost |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#onlyoffice) | Common | Partial | Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •; round trip: picture bullets are lost and become dots |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#onlyoffice) | Common | Partial | The text watermark is correct; the picture watermark is not washed out and shows in the original dark colors; round trip: the text watermark is preserved, the picture watermark's washout effect is lost |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#onlyoffice) | Common | Partial | Header and footer distance from the edge is correct, but the header double-line bottom border is shown as a single thin line; round trip: the header double-line bottom border becomes a single line |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#onlyoffice) | Common | Partial | The A2/A3 border conflict is shown in blue (Word shows a red double line); horizontal-stripe shading is shown as solid; round trip: the red double bottom border is lost, while the green line and the shading are kept |
| [C12-02 Tracked formatting changes](https://quirekit.github.io/docx-bench/en/probes/C12-02/index.md#onlyoffice) | Common | Partial | Web interface: formatting changes are marked with colored boxes and change bars, and the new formatting (bold, red italic, underline removed) is displayed correctly; round trip: paragraph formatting changes are lost |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#onlyoffice) | Ordinary | Lost | The character borders are not shown. Round trip: the character borders are lost. |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#onlyoffice) | Ordinary | Lost | Shadow, outline, engrave and emboss are all not displayed; round trip: shadow, outline, engrave and emboss are lost |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#onlyoffice) | Ordinary | Lost | The content of both pages is top-aligned and the vertical alignment does not take effect; round trip: page vertical centering and bottom alignment are lost |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#onlyoffice) | Ordinary | Lost | Horizontal in vertical does not take effect and is shown as ordinary text; round trip: horizontal in vertical is lost |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#onlyoffice) | Ordinary | Lost | Combine characters (two lines in one) does not take effect: shown as ordinary single-line text. Round trip: combine characters is lost and becomes a single line. |
| [C01-13 Theme fonts and theme colors](https://quirekit.github.io/docx-bench/en/probes/C01-13/index.md#onlyoffice) | Ordinary | Partial | Theme colors are correct; font substitution: Chinese falls back to a 宋体-like font; round trip: theme colors are kept, the theme Chinese font is lost, and the glyphs of Chinese headings change |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#onlyoffice) | Ordinary | Partial | Border position and color are correct, but it is displayed as a single line and the double-line style is lost; round trip: the thick-thin double page border becomes a single line |
| [C05-07 Line numbers](https://quirekit.github.io/docx-bench/en/probes/C05-07/index.md#onlyoffice) | Ordinary | Partial | Line numbers and the suppressed paragraph are handled correctly (lines wrap differently because of different character widths); round trip: “suppress line numbers” is lost, and the excluded paragraph also gets line numbers |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md#onlyoffice) | Ordinary | Partial | Round trip refreshes only the time fields; round trip: document variables are lost, and DOCVARIABLE keeps only the cached result. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#onlyoffice) | Ordinary | Partial | The text inside the text box runs vertically but the Chinese glyphs lie sideways; whole-section vertical text (p07) is displayed as horizontal; round trip: the text box vertical text is preserved, the whole-section vertical text is lost |
| [C15-02 Repeating section content control](https://quirekit.github.io/docx-bench/en/probes/C15-02/index.md#onlyoffice) | Ordinary | Partial | Matches Word; round trip: the table content is there, but the repeating section content control is lost |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#onlyoffice) | Ordinary | Partial | The result "乙方案" of the drop-down form field is not shown, and the check box is correct; round trip: the form fields display normally, but calculate on exit and the default drop-down item are lost |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#onlyoffice) | Ordinary | Partial | Automatic spacing between Chinese and English does not take effect ("Word测试2026年版本v1.2"); round trip: "turn off automatic spacing" is lost, and spacing is added between Chinese and English on that line again |
| [C17-01 Restrict editing and read-only recommended](https://quirekit.github.io/docx-bench/en/probes/C17-01/index.md#onlyoffice) | Ordinary | Partial | Page content matches; protection and read-only recommended settings are both preserved; round trip: restricted editing and exception regions are preserved, and “recommend opening read-only” is lost |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md#onlyoffice) | Ordinary | Partial | Table row heights are not aligned to the grid by the compatibility rules and are shorter than in Word; round trip: compatibility mode changes from 11 to 15, and the table row height compatibility option is lost |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md#onlyoffice) | Ordinary | Partial | Theme colors and Georgia/Verdana are correct; the Chinese KaiTi is font substitution; round trip: the HeiTi and KaiTi in the theme are lost, and the Chinese no longer uses KaiTi |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#onlyoffice) | Rare | Partial | Objects inside the canvas are correct, but the canvas's light gray background and border are not displayed; round trip: the canvas's background color and border are lost |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#onlyoffice) | Rare | Partial | In the mixed line, "Word 2016" displays as "2016 Word"; the first column of the RTL table is at the far left, and the order of "第一列 1" inside the cell is reversed; round trip: right-to-left paragraphs are preserved, the table's right-to-left direction is lost, and the column order is reversed |

### Screenshots of round trip deductions

*C01-03 Underline type · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p03.webp)

*C01-09 Emphasis mark · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p09.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p09.webp)

*C05-05 Document grid · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p10.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p10.webp)

*C07-05 Diagonal header · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p08.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p08.webp)

*C08-08 Text box and linked text boxes · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p08.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p08.webp)

*C14-01 Phonetic guide · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p01.webp)

*C01-06 Character spacing and scale · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p06.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p06.webp)

*C02-01 Alignment · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p01.webp)

*C02-09 Asian typography · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/reopen/export-edited/p13.webp)

*C04-06 Bullets · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export/p06.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C04/reopen/export-edited/p06.webp)

*C05-09 Text watermark and picture watermark · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p15.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p15.webp)

*C06-07 Header border line and distance from the edge · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export/p14.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C06/reopen/export-edited/p14.webp)

*C07-09 Border conflicts and cell shading · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p12.webp)

*C12-02 Tracked formatting changes · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export/p02.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C12/reopen/export-edited/p02.webp)

*C01-08 Character border · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p08.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p08.webp)

*C01-12 Text effects · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p12.webp)

*C05-08 Page vertical alignment · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p13.webp)

*C14-03 Horizontal in vertical · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

*C14-04 Combine characters (two lines in one) · Round trip Lost · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p04.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p04.webp)

*C01-13 Theme fonts and theme colors · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p13.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export/p13.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C01/reopen/export-edited/p13.webp)

*C05-06 Page border · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p11.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p11.webp)

*C05-07 Line numbers · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/reopen/export-edited/p12.webp)

*C10-05 Date and document property fields · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export/p05.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C10/reopen/export-edited/p05.webp)

*C14-06 Vertical text · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C14/reopen/export-edited/p03.webp)

*C15-02 Repeating section content control · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p02.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p02.webp)

*C15-03 Legacy form fields · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export/p03.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C15/reopen/export-edited/p03.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p02.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p02.webp)

*C17-01 Restrict editing and read-only recommended · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p01.webp)

*C17-02 Compatibility mode · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p02.webp)

*C17-04 Theme · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C17/reopen/export/p04.webp)

*C08-11 Drawing canvas · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export/p11.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C08/reopen/export-edited/p11.webp)

*C16-01 Right-to-left paragraphs and tables · Round trip Partial · Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export/p01.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C16/reopen/export-edited/p01.webp)

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-onlyoffice/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-onlyoffice/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-onlyoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-mroffice/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-onlyoffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-euro-office/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
