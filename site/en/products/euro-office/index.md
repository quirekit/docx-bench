# Euro-Office: DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/euro-office/ · zh-CN: https://quirekit.github.io/docx-bench/products/euro-office/index.md · en: https://quirekit.github.io/docx-bench/en/products/euro-office/index.md

Lineage · ranked #8 by total score

- **Version tested**: 9.3.8 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: Desktop Editors
- **DOCX read/write**: ONLYOFFICE fork
- **Project**: [https://github.com/Euro-Office/DocumentServer](https://github.com/Euro-Office/DocumentServer)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) | **75.1*** | 66.7 | 80.1* | 88.6 | 68.8 | 61.9 | 50.0 | 9.3.8 |

the two display almost identically. Underline styles, distributed alignment, emphasis marks, phonetic guides, document grid, odd/even-page section breaks and picture bullets are the main gaps among common probes, and round trips mostly drop these settings too.

Results reflect only the version tested. Later updates to Euro-Office are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (50 below full marks, 64 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#euro-office) | Common | Wrong | Double, thick, dotted, wavy, dashed and dot-dash are all drawn as plain single lines, words-only underline is drawn as a continuous line, and the red underline is shown as black. Round trip: the underline styles are kept, but the red underline color is lost and becomes black. |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#euro-office) | Common | Wrong | Expanded 3 pt and condensed 1 pt take effect; scale 200% and 50% do not take effect and are shown at 100% |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#euro-office) | Common | Missing | Dot-type and comma-type emphasis marks are both not displayed; round trip: dot-type and comma-type emphasis marks are lost |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#euro-office) | Common | Wrong | Distributed alignment does not take effect: the last line of a multi-line paragraph and a single-line short paragraph are shown left-aligned; round trip: distributed alignment is changed to justified, and the last line and single-line short paragraph are no longer distributed |
| [C02-05 Tab stops](https://quirekit.github.io/docx-bench/en/probes/C02-05/index.md#euro-office) | Common | Wrong | The decimal tab stop does not take effect and the numbers sit right against the labels; left, center and right alignment and the leaders are correct. |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#euro-office) | Common | Wrong | Punctuation compression does not take effect; the full stop does not hang outside the line end; no space is added automatically between Asian and Latin text or between Chinese and digits; round trip: the document-level punctuation compression setting is lost; the paragraph-level settings that turn off line-start/line-end kinsoku, punctuation overflow and auto space between Asian and Latin text are lost, and the layout follows the defaults (on) |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#euro-office) | Common | Wrong | "切换属性示例" is shown as bold, while Word cancels the bold because of the toggle property; the Heading 1 line spacing is larger than in Word |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#euro-office) | Common | Wrong | Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •; round trip: picture bullets are lost and become dots |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#euro-office) | Common | Wrong | Odd-page and even-page section breaks are treated as next page: no blank page is inserted, section 3 lands on even page 6 and section 4 on odd page 7. |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#euro-office) | Common | Missing | The document grid does not take effect: character spacing and line spacing follow ordinary layout, and characters are not divided evenly into 28 per line and 22 lines per page |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#euro-office) | Common | Missing | Neither the top-left diagonal line nor the backslash diagonal line of the diagonal header is shown. Round trip: both cell diagonal lines (top-left and backslash) are lost. |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#euro-office) | Common | Wrong | The "vertical text" cell is shown horizontally; cell margins, vertical alignment and both rotation directions are correct |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#euro-office) | Common | Wrong | Linked text boxes do not flow: the second box is empty, and the text of the first box overflows and is cut off |
| [C11-01 Footnote number format and per-page restart](https://quirekit.github.io/docx-bench/en/probes/C11-01/index.md#euro-office) | Common | Wrong | Footnote numbers are shown as Arabic numerals 1, 2, 3 instead of circled numerals (per-page restart is correct); round trip: the punctuation compression setting (compressPunctuation) is lost, and line break positions in the long paragraph change slightly (not a downgrade) |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#euro-office) | Common | Missing | The base text with phonetic guides and the pinyin are not shown ("拼音指南", "长大、银行、重复" and "饕餮" all disappear); round trip: the pinyin is lost together with the base text. |
| [C02-03 Line spacing](https://quirekit.github.io/docx-bench/en/probes/C02-03/index.md#euro-office) | Common | Deviation | At least and exactly are correct, but single and multiple line spacing do not take the document grid (15.6 pt) as the base: single is about 14 pt and 2.5 lines about 34 pt (Word: about 15.6 pt and 39 pt) |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#euro-office) | Common | Deviation | Same-border merging is correct; between adjacent paragraphs with different red and blue borders there is no gap, and the bottom edge of the red box is not drawn but replaced by the top edge of the blue box. |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#euro-office) | Common | Deviation | The text watermark is correct; the picture watermark is not washed out, shows in the original dark colors, and gains a black border; round trip: the text watermark is preserved, the picture watermark's washout effect is lost and it shows in the original dark colors |
| [C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md#euro-office) | Common | Deviation | Header and footer distance from the edge and the footer single line are correct, but the header dark blue double-line bottom border is shown as a single thin line |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#euro-office) | Common | Deviation | The A2/A3 border conflict is shown as a blue line (Word shows a red double line); horizontal-stripe shading is shown as solid |
| [C08-02 Wrapping style](https://quirekit.github.io/docx-bench/en/probes/C08-02/index.md#euro-office) | Common | Deviation | All six wrapping types take effect, but there is a large blank gap in the middle of the first line of the through wrapping |
| [C08-05 Preset shapes with fill and line](https://quirekit.github.io/docx-bench/en/probes/C08-05/index.md#euro-office) | Common | Deviation | The 4.5 pt double-line border of the five-pointed star is shown as a thick single line; the diagonal-stripe pattern of the ellipse becomes a denser dark grid; the text in the triangle wraps onto two lines |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#euro-office) | Common | Deviation | The rectangular text box, triangle and floating rounded rectangle wrap correctly; the ellipse gradient is light at the top and dark at the bottom (Word: light on the left and dark on the right), and the arrowhead at the end of the dashed arrow is larger; round trip: the gray shadow of the floating rounded rectangle is lost |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#euro-office) | Common | Deviation | The data labels of pie slices 丙 and 丁 are placed outside the slices (inside in Word); the doughnut chart label positions are correct |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#euro-office) | Common | Deviation | Continuation across pages takes effect, but the “(continued on next page)” notice is missing, the continuation separator spans the full width, and an extra blank page (p03) appears before this probe; round trip: the punctuation compression setting (compressPunctuation) is lost, and line break positions in the long paragraph change slightly (not a downgrade) |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#euro-office) | Common | Deviation | Section-end endnotes i, ii and the document-end endnote iii are positioned correctly, but an extra blank page (p07) appears before this probe; round trip: the punctuation compression setting (compressPunctuation) is lost, and line break positions in the long paragraph change slightly (not a downgrade) |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#euro-office) | Common | Deviation | The line spacing of the three equations is compressed, and the cube root degree "3" is positioned too high and far from the radical sign |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#euro-office) | Common | Deviation | The line spacing of the equations is compressed, and the gap between the subscript D of the double integral and the integrand is clearly larger than in Word |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#euro-office) | Ordinary | Missing | Neither the character border nor the red double-line border is shown. Round trip: the character border and the red double-line border are lost. |
| [C01-10 Hidden text](https://quirekit.github.io/docx-bench/en/probes/C01-10/index.md#euro-office) | Ordinary | Wrong | The hidden text “这是一段隐藏文字” is displayed and takes up space |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#euro-office) | Ordinary | Missing | Shadow, outline, engrave and emboss are all not displayed and are drawn as ordinary text; round trip: shadow, outline, engrave and emboss are lost and become ordinary text |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#euro-office) | Ordinary | Missing | The content of both pages is top-aligned, and page vertical centering and bottom alignment do not take effect; round trip: page vertical centering and bottom alignment are lost, and the content of both pages is top-aligned |
| [C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md#euro-office) | Ordinary | Wrong | The row 2 set to not break across pages is split over two pages (rows 01–16 on page 4, the rest on page 5), instead of moving whole to the next page |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#euro-office) | Ordinary | Wrong | The text box centered relative to the column is misplaced to the left and overlaps the text box positioned relative to the paragraph; the other positioning bases are correct |
| [C14-02 Enclosed characters](https://quirekit.github.io/docx-bench/en/probes/C14-02/index.md#euro-office) | Ordinary | Missing | The enclosed characters are not shown at all. |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#euro-office) | Ordinary | Missing | Horizontal in vertical does not take effect; “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; round trip: horizontal in vertical is lost and exported as ordinary horizontal text |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#euro-office) | Ordinary | Missing | Combine characters (two lines in one) does not take effect: all four groups are shown as ordinary single-line text and the brackets disappear. Round trip: combine characters is lost, the brackets disappear, and the text becomes ordinary single-line text. |
| [C14-05 Combine characters (merged characters)](https://quirekit.github.io/docx-bench/en/probes/C14-05/index.md#euro-office) | Ordinary | Missing | The content of the combined characters is not shown. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#euro-office) | Ordinary | Wrong | The text inside the text box runs vertically but the Chinese glyphs lie sideways; whole-section vertical text (p07) is displayed as horizontal; round trip: the text box vertical text is preserved, the whole-section vertical text (textDirection tbRl) is lost and becomes horizontal |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#euro-office) | Ordinary | Missing | The result "乙方案" of the drop-down form field is not shown; the text and check box form fields are correct |
| [C02-08 Drop cap and in margin](https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md#euro-office) | Ordinary | Deviation | Drop cap and in margin both take effect; the dropped letter sits too high, and the indent of line 4 of the drop-cap paragraph differs from Word |
| [C05-06 Page border](https://quirekit.github.io/docx-bench/en/probes/C05-06/index.md#euro-office) | Ordinary | Deviation | Border position and color are correct, but the thick-thin double line is displayed as a single line |
| [C08-06 Freeform curve and arrow](https://quirekit.github.io/docx-bench/en/probes/C08-06/index.md#euro-office) | Ordinary | Deviation | Shapes and line styles are correct, but the line-end arrowheads are clearly larger than in Word. |
| [C08-07 Group object](https://quirekit.github.io/docx-bench/en/probes/C08-07/index.md#euro-office) | Ordinary | Deviation | The in-line group is correct, but the floating copy of the group is inserted after the first line of the paragraph, splitting the paragraph. |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#euro-office) | Ordinary | Deviation | Gradient and outline take effect but the glyphs are replaced by a light weight (font substitution); arch and wave are curved but clearly weaker than in Word |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#euro-office) | Ordinary | Deviation | Short separator correct, but footnote 4 fits whole on this page and is not continued, and the continuation separator and the “(continued on next page)” notice do not appear; round trip: the punctuation compression setting (compressPunctuation) is lost, and line break positions in the long paragraph change slightly (not a downgrade) |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#euro-office) | Ordinary | Deviation | Automatic spacing between Chinese and English does not take effect ("Word测试2026年版本v1.2" is the same as the line with automatic spacing turned off); Japanese uses a bold gothic glyph through font substitution; round trip: "turn off automatic spacing" (autoSpaceDE/DN) is lost, and spacing is added between Chinese and English on that line again |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md#euro-office) | Ordinary | Deviation | Table row heights are not adjusted by the compatibility rule (adjustLineHeightInTable), and each row is about 15% shorter than in Word |
| [C16-01 Right-to-left paragraphs and tables](https://quirekit.github.io/docx-bench/en/probes/C16-01/index.md#euro-office) | Rare | Wrong | In the mixed line, "Word 2016" displays as "2016 Word"; the right-to-left table's column order is reversed (first column at the far left), and the order of "第一列 1" inside the cell is reversed |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#euro-office) | Rare | Deviation | Objects inside the canvas are correct, but the canvas's light gray background and gray border are not displayed; round trip: the canvas's light gray background and gray border are lost |

### Screenshots of display deductions

*C01-03 Underline type · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C01/p03.webp)

*C01-06 Character spacing and scale · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C01/p06.webp)

*C01-09 Emphasis mark · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C01/p09.webp)

*C02-01 Alignment · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C02/p01.webp)

*C02-05 Tab stops · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C02/p05.webp)

*C02-09 Asian typography · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C02/p13.webp)

*C03-05 Direct formatting overriding styles · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C03/p05.webp)

*C04-06 Bullets · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C04/p06.webp)

*C05-03 Section break types · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C05/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C05/p06.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C05/p07.webp)

*C05-05 Document grid · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p10.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C05/p09.webp)

*C07-05 Diagonal header · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C07/p07.webp)

*C07-06 Cell margins, vertical alignment and text direction · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C07/p08.webp)

*C08-08 Text box and linked text boxes · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C08/p08.webp)

*C11-01 Footnote number format and per-page restart · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C11/p01.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C11/p02.webp)

*C14-01 Phonetic guide · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C14/p01.webp)

*C02-03 Line spacing · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C02/p03.webp)

*C02-06 Paragraph borders and shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C02/p06.webp)

*C05-09 Text watermark and picture watermark · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C05/p14.webp)
- ![Euro-Office p15](https://quirekit.github.io/docx-bench/img/euro-office/C05/p15.webp)

*C06-07 Header border line and distance from the edge · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C06/p14.webp)
- ![Euro-Office p14](https://quirekit.github.io/docx-bench/img/euro-office/C06/p14.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C07/p11.webp)

*C08-02 Wrapping style · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C08/p02.webp)

*C08-05 Preset shapes with fill and line · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C08/p05.webp)

*C08-12 VML legacy shapes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C08/p12.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C09/p03.webp)

*C11-02 Long footnote continued across pages · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C11/p04.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C11/p05.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C11/p06.webp)

*C11-03 Endnote position · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p06.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C11/p08.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C11/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C11/p10.webp)

*C13-03 Fraction, radical, superscript/subscript · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C13/p03.webp)

*C13-05 Integral, summation and limit · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C13/p05.webp)

*C01-08 Character border · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C01/p08.webp)

*C01-10 Hidden text · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p10.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C01/p10.webp)

*C01-12 Text effects · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C01/p12.webp)

*C05-08 Page vertical alignment · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C05/p12.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C05/p13.webp)

*C07-03 Rows breaking across pages and not breaking · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C07/p04.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C07/p05.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C08/p03.webp)

*C14-02 Enclosed characters · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C14/p02.webp)

*C14-03 Horizontal in vertical · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C14/p03.webp)

*C14-04 Combine characters (two lines in one) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C14/p04.webp)

*C14-05 Combine characters (merged characters) · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p05.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C14/p05.webp)

*C14-06 Vertical text · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C14/p06.webp)

*C15-03 Legacy form fields · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C15/p03.webp)

*C02-08 Drop cap and in margin · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C02/p12.webp)

*C05-06 Page border · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p11.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C05/p10.webp)

*C08-06 Freeform curve and arrow · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p06.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C08/p06.webp)

*C08-07 Group object · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p07.webp)
- ![Euro-Office p07](https://quirekit.github.io/docx-bench/img/euro-office/C08/p07.webp)

*C08-10 WordArt · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C08/p10.webp)

*C11-04 Footnote separator and continuation separator · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C11/p09.webp)
- ![Euro-Office p10](https://quirekit.github.io/docx-bench/img/euro-office/C11/p10.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C16/p02.webp)

*C17-02 Compatibility mode · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C17/p02.webp)

*C16-01 Right-to-left paragraphs and tables · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C16/p01.webp)

*C08-11 Drawing canvas · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C08/p11.webp)

## Editing deductions (0 below full marks, 0 full marks)

No deductions.

## Round trip deductions (20 below full marks, 97 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#euro-office) | Common | Lost | Dot-type and comma-type emphasis marks are both not displayed; round trip: dot-type and comma-type emphasis marks are lost |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#euro-office) | Common | Lost | Neither the top-left diagonal line nor the backslash diagonal line of the diagonal header is shown. Round trip: both cell diagonal lines (top-left and backslash) are lost. |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#euro-office) | Common | Lost | The base text with phonetic guides and the pinyin are not shown ("拼音指南", "长大、银行、重复" and "饕餮" all disappear); round trip: the pinyin is lost together with the base text. |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#euro-office) | Common | Partial | Double, thick, dotted, wavy, dashed and dot-dash are all drawn as plain single lines, words-only underline is drawn as a continuous line, and the red underline is shown as black. Round trip: the underline styles are kept, but the red underline color is lost and becomes black. |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#euro-office) | Common | Partial | Distributed alignment does not take effect: the last line of a multi-line paragraph and a single-line short paragraph are shown left-aligned; round trip: distributed alignment is changed to justified, and the last line and single-line short paragraph are no longer distributed |
| [C02-09 Asian typography](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md#euro-office) | Common | Partial | Punctuation compression does not take effect; the full stop does not hang outside the line end; no space is added automatically between Asian and Latin text or between Chinese and digits; round trip: the document-level punctuation compression setting is lost; the paragraph-level settings that turn off line-start/line-end kinsoku, punctuation overflow and auto space between Asian and Latin text are lost, and the layout follows the defaults (on) |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#euro-office) | Common | Partial | Symbol-font bullets are correct, but picture bullets are shown as an ordinary dot •; round trip: picture bullets are lost and become dots |
| [C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md#euro-office) | Common | Partial | The text watermark is correct; the picture watermark is not washed out, shows in the original dark colors, and gains a black border; round trip: the text watermark is preserved, the picture watermark's washout effect is lost and it shows in the original dark colors |
| [C08-12 VML legacy shapes](https://quirekit.github.io/docx-bench/en/probes/C08-12/index.md#euro-office) | Common | Partial | The rectangular text box, triangle and floating rounded rectangle wrap correctly; the ellipse gradient is light at the top and dark at the bottom (Word: light on the left and dark on the right), and the arrowhead at the end of the dashed arrow is larger; round trip: the gray shadow of the floating rounded rectangle is lost |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#euro-office) | Common | Partial | The converter PDF contains no tracked changes or comments, and they were not viewed in the interface; round trip: comment content and author are preserved, but reply relationships and resolved status are lost (all commentsExtended paraId values are written as 00000001), so replies become standalone comments and resolved comments are no longer grayed out |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#euro-office) | Common | Partial | The converter PDF contains no comments, and they were not viewed in the interface (tracked changes are colored by author in the PDF); round trip: each author’s tracked changes and comments are preserved, but 丁’s reply to 丙’s comment is lost and becomes a standalone comment |
| [C01-08 Character border](https://quirekit.github.io/docx-bench/en/probes/C01-08/index.md#euro-office) | Ordinary | Lost | Neither the character border nor the red double-line border is shown. Round trip: the character border and the red double-line border are lost. |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#euro-office) | Ordinary | Lost | Shadow, outline, engrave and emboss are all not displayed and are drawn as ordinary text; round trip: shadow, outline, engrave and emboss are lost and become ordinary text |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#euro-office) | Ordinary | Lost | The content of both pages is top-aligned, and page vertical centering and bottom alignment do not take effect; round trip: page vertical centering and bottom alignment are lost, and the content of both pages is top-aligned |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#euro-office) | Ordinary | Lost | Horizontal in vertical does not take effect; “12”, “05”, “AB” and “2026” are shown as ordinary horizontal text; round trip: horizontal in vertical is lost and exported as ordinary horizontal text |
| [C14-04 Combine characters (two lines in one)](https://quirekit.github.io/docx-bench/en/probes/C14-04/index.md#euro-office) | Ordinary | Lost | Combine characters (two lines in one) does not take effect: all four groups are shown as ordinary single-line text and the brackets disappear. Round trip: combine characters is lost, the brackets disappear, and the text becomes ordinary single-line text. |
| [C10-05 Date and document property fields](https://quirekit.github.io/docx-bench/en/probes/C10-05/index.md#euro-office) | Ordinary | Partial | Font substitution in the field code column. Round trip: document variables are lost, and DOCVARIABLE keeps only the cached result. |
| [C14-06 Vertical text](https://quirekit.github.io/docx-bench/en/probes/C14-06/index.md#euro-office) | Ordinary | Partial | The text inside the text box runs vertically but the Chinese glyphs lie sideways; whole-section vertical text (p07) is displayed as horizontal; round trip: the text box vertical text is preserved, the whole-section vertical text (textDirection tbRl) is lost and becomes horizontal |
| [C16-02 Mixed CJK, Latin and Arabic text](https://quirekit.github.io/docx-bench/en/probes/C16-02/index.md#euro-office) | Ordinary | Partial | Automatic spacing between Chinese and English does not take effect ("Word测试2026年版本v1.2" is the same as the line with automatic spacing turned off); Japanese uses a bold gothic glyph through font substitution; round trip: "turn off automatic spacing" (autoSpaceDE/DN) is lost, and spacing is added between Chinese and English on that line again |
| [C08-11 Drawing canvas](https://quirekit.github.io/docx-bench/en/probes/C08-11/index.md#euro-office) | Rare | Partial | Objects inside the canvas are correct, but the canvas's light gray background and gray border are not displayed; round trip: the canvas's light gray background and gray border are lost |

### Screenshots of round trip deductions

*C01-09 Emphasis mark · Round trip Lost · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p09.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p09.webp)

*C07-05 Diagonal header · Round trip Lost · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p08.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C07/reopen/export/p08.webp)

*C14-01 Phonetic guide · Round trip Lost · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p01.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p01.webp)

*C01-03 Underline type · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p03.webp)

*C02-01 Alignment · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p01.webp)

*C02-09 Asian typography · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p13.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C02/reopen/export/p13.webp)

*C04-06 Bullets · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C04/reopen/export/p06.webp)

*C05-09 Text watermark and picture watermark · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p15.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p15.webp)

*C08-12 VML legacy shapes · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p12.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p12.webp)

*C12-05 Comments, replies and resolved · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p05.webp)

*C12-06 Multiple authors · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C12/reopen/export/p06.webp)

*C01-08 Character border · Round trip Lost · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p08.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p08.webp)

*C01-12 Text effects · Round trip Lost · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C01/reopen/export/p12.webp)

*C05-08 Page vertical alignment · Round trip Lost · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C05/reopen/export/p13.webp)

*C14-03 Horizontal in vertical · Round trip Lost · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p03.webp)

*C14-04 Combine characters (two lines in one) · Round trip Lost · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p04.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p04.webp)

*C10-05 Date and document property fields · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C10/p05.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C10/reopen/export/p05.webp)

*C14-06 Vertical text · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C14/p06.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C14/reopen/export/p03.webp)

*C16-02 Mixed CJK, Latin and Arabic text · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C16/p02.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C16/reopen/export/p02.webp)

*C08-11 Drawing canvas · Round trip Partial · Round trip: Euro-Office's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C08/p11.webp)
- ![Word opening Euro-Office's as-opened export](https://quirekit.github.io/docx-bench/img/euro-office/C08/reopen/export/p11.webp)

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-euro-office/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/classic-vs-euro-office/index.md)[WPS Office (web)](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-euro-office/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/libreoffice-vs-euro-office/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-genoffice/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/onlyoffice-vs-euro-office/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/euro-office-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
