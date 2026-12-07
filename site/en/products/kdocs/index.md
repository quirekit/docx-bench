# WPS Office (web): DOCX compatibility results

> HTML: https://quirekit.github.io/docx-bench/en/products/kdocs/ · zh-CN: https://quirekit.github.io/docx-bench/products/kdocs/index.md · en: https://quirekit.github.io/docx-bench/en/products/kdocs/index.md

Benchmark · ranked #3 by total score

- **Version tested**: 2026-12 (tested 2026-12-05 to 2026-12-06)
- **Tested via**: Kdocs web app
- **DOCX read/write**: Native
- **Project**: [https://www.kdocs.cn/](https://www.kdocs.cn/)

| # | Editor | Total | Display | Editing | Round trip | Display · common | Display · ordinary | Display · rare | Version |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) | **82.2** | 85.0 | 67.1 | 97.7 | 87.5 | 78.6 | 83.3 | 2026-12 |

display is close to the desktop version, but a "continuous" section break is treated as next page, and the export lowers the compatibility mode to Word 2010, so after reopening the last line of justified paragraphs and the spacing between Asian and Latin text change. Editing lacks entry points for distributed alignment, phonetic guides and others.

Results reflect only the version tested. Later updates to WPS Office (web) are not covered; if you think a verdict is wrong, please report it in [GitHub Issues](https://github.com/quirekit/docx-bench/issues).

## Display deductions (31 below full marks, 86 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C01-03 Underline type](https://quirekit.github.io/docx-bench/en/probes/C01-03/index.md#kdocs) | Common | Wrong | Single, double, thick, dotted, wavy, dashed, dot-dash and red are correct; in the UI the "words-only underline" line has no underline at all (it does in the PDF exported by Kingsoft); the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#kdocs) | Common | Wrong | Judged by interface screenshots; the "continuous" section break is treated as next page, and section 2 starts on a new page; odd/even page section positions are correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#kdocs) | Common | Deviation | pct25 pattern shading is drawn as blue dots, while Word shows a solid light blue; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes |
| [C02-01 Alignment](https://quirekit.github.io/docx-bench/en/probes/C02-01/index.md#kdocs) | Common | Deviation | All alignments take effect; distributed alignment breaks English words into letters on the last line to stretch it (Word keeps words whole). Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe. |
| [C02-10 Outline level](https://quirekit.github.io/docx-bench/en/probes/C02-10/index.md#kdocs) | Common | Deviation | Indent and levels are correct; outline paragraphs are bold across the whole line in Word, but in the interface only the digits are bold and the Chinese is not; the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes |
| [C03-05 Direct formatting overriding styles](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md#kdocs) | Common | Deviation | Judged by interface screenshots (200% recheck); in "Heading 1 + direct formatting" and "Keep source formatting" the Chinese is not bold, and the KaiTi paragraph's bold is normal; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#kdocs) | Common | Deviation | Judged by interface screenshots; symbol font bullets are correct; the picture bullet (blue square) displays as a black dot; round trip: the picture bullet is clearly enlarged after reopening |
| [C05-04 Columns](https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md#kdocs) | Common | Deviation | Judged by interface screenshots; two columns, unequal three columns and the line between are correct, but the single-column heading and the column content are split across two pages (the continuous section break starts a new page); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md#kdocs) | Common | Deviation | Judged by interface screenshots; at the border conflict a blue single line is shown, while in Word the red double line wins; shading is correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C08-08 Text box and linked text boxes](https://quirekit.github.io/docx-bench/en/probes/C08-08/index.md#kdocs) | Common | Deviation | Judged by interface screenshots; floating, linked and borderless text boxes are all correct, and the first paragraph "浮动文本框" in the box is not bold; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#kdocs) | Common | Deviation | Judged by interface screenshots; the pie chart labels "产品丁" and "产品乙" move outside the slices with leader lines added (Word: inside the slices); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#kdocs) | Common | Deviation | Footnote continuation across pages takes effect, but the “(continued on next page)” continuation notice is missing; round trip: the “(continued on next page)” continuation notice is lost, and footnotes has no continuationNotice |
| [C12-01 Insertion and deletion tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-01/index.md#kdocs) | Common | Deviation | Judged in the interface (including a wide-screen screenshot with the comments sidebar): inserted underline and change bar are correct, but deleted content is not shown inline and is only listed in the right comments sidebar; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#kdocs) | Common | Deviation | The two comments and the reply are shown in the comment pane, but a resolved thread looks the same as an unresolved one (Word dims it); round trip: the comment author initials are lost, and [甲1] becomes [1] |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#kdocs) | Common | Deviation | The tracked changes and comments of all four authors are shown, but all tracked-change colors are red and are not distinguished by author. Round trip: some comment author initials are lost, and [丙3] becomes [3]. |
| [C15-01 Content controls](https://quirekit.github.io/docx-bench/en/probes/C15-01/index.md#kdocs) | Common | Deviation | The content of the six kinds of controls is correct, but the control title labels are always displayed on the page and cover the body text; "可含加粗" is not bold; the export lowers compatibility mode to 14 (Word 2010), and after reopening in Word, the last line of justified text, the spacing and line breaking between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced as it reflows with the columns; these changes are not counted in individual probes |
| [C01-12 Text effects](https://quirekit.github.io/docx-bench/en/probes/C01-12/index.md#kdocs) | Ordinary | Wrong | In the interface, shadow, hollow, engrave and emboss all display as ordinary text (in the exported PDF, hollow is drawn as bold, and engrave and emboss are likewise missing); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C05-08 Page vertical alignment](https://quirekit.github.io/docx-bench/en/probes/C05-08/index.md#kdocs) | Ordinary | Wrong | Judged by interface screenshots; the content of the vertically centered page and the bottom-aligned page both stays at the top; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C08-03 Positioning base](https://quirekit.github.io/docx-bench/en/probes/C08-03/index.md#kdocs) | Ordinary | Wrong | Judged by interface screenshots; the box centered relative to the column is misplaced into the left column and overlaps the paragraph-positioned box; the two-column continuous section starts on a new page; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C15-03 Legacy form fields](https://quirekit.github.io/docx-bench/en/probes/C15-03/index.md#kdocs) | Ordinary | Missing | Text and check box form fields are correct, and the drop-down form field result "乙方案" is not displayed; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md#kdocs) | Ordinary | Deviation | Judged by interface screenshots; the Chinese in the "emphasis character style (bold red)" is not bold, and underline and color are correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C03-04 Table styles and conditional formatting](https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md#kdocs) | Ordinary | Deviation | Judged by interface screenshots (200% recheck); the Chinese in the header row, first column and total row is not bold (digits are bold normally), and banded rows and columns are shaded correctly; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C08-10 WordArt](https://quirekit.github.io/docx-bench/en/probes/C08-10/index.md#kdocs) | Ordinary | Deviation | Judged by interface screenshots; gradient, shadow and wave are correct, and the arch text is clearly smaller with less curvature; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C09-04 Scatter chart](https://quirekit.github.io/docx-bench/en/probes/C09-04/index.md#kdocs) | Ordinary | Deviation | Judged by interface screenshots; the vertical axis maximum is 10 (Word: 12), and the points and trendline are correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#kdocs) | Ordinary | Deviation | Short separator and the continuation of footnote 4 across pages are correct, but the “(continued on next page)” continuation notice is missing; round trip: the “(continued on next page)” continuation notice is lost |
| [C12-03 Moved tracked change](https://quirekit.github.io/docx-bench/en/probes/C12-03/index.md#kdocs) | Ordinary | Deviation | The move is shown as an ordinary insertion; the deletion at the original position is not inline and is only listed in the comment pane, and that comment box is pushed to the next page; the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes |
| [C12-04 Table row insert and delete tracked changes](https://quirekit.github.io/docx-bench/en/probes/C12-04/index.md#kdocs) | Ordinary | Deviation | The inserted row displays correctly; the deleted row is not shown in the table and is only listed in the comments sidebar; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |
| [C14-03 Horizontal in vertical](https://quirekit.github.io/docx-bench/en/probes/C14-03/index.md#kdocs) | Ordinary | Deviation | Horizontal-in-vertical rotation takes effect, but “fit in line” does not compress 2026 to one character width, and the rotated text sits low and enlarges the line spacing; the export lowers compatibility mode to 14 (Word 2010); when reopened in Word, the last line of justified paragraphs, spacing and line wrapping between Asian and Latin text, and the table left margin change slightly, and the C08-03 text box is misplaced after text reflows with the columns; these changes are not counted against individual probes |
| [C17-02 Compatibility mode](https://quirekit.github.io/docx-bench/en/probes/C17-02/index.md#kdocs) | Ordinary | Deviation | Underlined trailing spaces and unstretched manual line breaks are correct, but table row heights are slightly taller than in Word; round trip: the document is protected, so there is no export after editing |
| [C17-04 Theme](https://quirekit.github.io/docx-bench/en/probes/C17-04/index.md#kdocs) | Ordinary | Deviation | Theme accent color, hyperlink color, Georgia/Verdana and the HeiTi/KaiTi theme fonts are correct, but the Chinese in the accent color line is not bold; round trip: the document is protected, so there is no export after editing |
| [C16-03 Complex scripts](https://quirekit.github.io/docx-bench/en/probes/C16-03/index.md#kdocs) | Rare | Deviation | Thai tone mark stacking and line breaking are correct; Devanagari consonant conjuncts are not combined (स्ते, न्दी, प्र display as separate glyphs with half-form marks); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe |

### Screenshots of display deductions

*C01-03 Underline type · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C01/p03.webp)

*C05-03 Section break types · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C05/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C05/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C05/p07.webp)
- ![WPS Office (web) p08](https://quirekit.github.io/docx-bench/img/kdocs/C05/p08.webp)

*C01-07 Highlight and character shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C01/p07.webp)

*C02-01 Alignment · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C02/p01.webp)

*C02-10 Outline level · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C02/p14.webp)

*C03-05 Direct formatting overriding styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C03/p06.webp)

*C04-06 Bullets · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C04/p07.webp)

*C05-04 Columns · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C05/p09.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C05/p10.webp)

*C07-09 Border conflicts and cell shading · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C07/p12.webp)

*C08-08 Text box and linked text boxes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p08.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C08/p09.webp)

*C09-03 Pie and doughnut charts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C09/p03.webp)

*C11-02 Long footnote continued across pages · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C11/p03.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C11/p04.webp)

*C12-01 Insertion and deletion tracked changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C12/p01.webp)

*C12-05 Comments, replies and resolved · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C12/p05.webp)

*C12-06 Multiple authors · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C12/p06.webp)

*C15-01 Content controls · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C15/p01.webp)

*C01-12 Text effects · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C01/p12.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C01/p12.webp)

*C05-08 Page vertical alignment · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p13.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C05/p14.webp)
- ![WPS Office (web) p15](https://quirekit.github.io/docx-bench/img/kdocs/C05/p15.webp)

*C08-03 Positioning base · Display Wrong*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C08/p03.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C08/p04.webp)

*C15-03 Legacy form fields · Display Missing*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C15/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C15/p03.webp)

*C03-03 Character styles and linked styles · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p03.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C03/p04.webp)

*C03-04 Table styles and conditional formatting · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C03/p05.webp)

*C08-10 WordArt · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C08/p10.webp)
- ![WPS Office (web) p11](https://quirekit.github.io/docx-bench/img/kdocs/C08/p11.webp)

*C09-04 Scatter chart · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C09/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C09/p04.webp)

*C11-04 Footnote separator and continuation separator · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C11/p06.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C11/p07.webp)

*C12-03 Moved tracked change · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C12/p03.webp)

*C12-04 Table row insert and delete tracked changes · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C12/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C12/p04.webp)

*C14-03 Horizontal in vertical · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C14/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C14/p03.webp)

*C17-02 Compatibility mode · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C17/p02.webp)

*C17-04 Theme · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C17/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C17/p04.webp)

*C16-03 Complex scripts · Display Deviation*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C16/p03.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C16/p03.webp)

## Editing deductions (33 below full marks, 41 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C02-06 Paragraph borders and shading](https://quirekit.github.io/docx-bench/en/probes/C02-06/index.md#kdocs) | Common | Preserved only | The Home, Page and Insert tabs, the paragraph panel on the right and the right-click menu have no paragraph border and shading entry, so they cannot be changed; export keeps the original settings.; Export check: Border line style not changed, color not changed, shading color not changed |
| [C04-02 Chinese numbering](https://quirekit.github.io/docx-bench/en/probes/C04-02/index.md#kdocs) | Common | Preserved only | Chinese numbering is displayed correctly; the Home → Numbering drop-down has only preset numberings, and right-click offers only restart numbering/continue numbering/undo auto numbering, with no entry point for custom numbering format and start value; Export check: Level 1 numbering chineseCounting "%1、", start value 1 |
| [C04-05 Legal-style numbering](https://quirekit.github.io/docx-bench/en/probes/C04-05/index.md#kdocs) | Common | Preserved only | The numbering drop-down has only preset styles, right-click has only renumber/continue numbering, there is no entry for legal-form numbering settings, and the export keeps the original settings; Export check: Level 2 is still in legal form (isLgl) |
| [C05-05 Document grid](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md#kdocs) | Common | Preserved only | Neither margins, paper nor Page Setup “More settings” has a document grid entry, so it cannot be changed, and the export keeps docGrid; Export check: Converted to 28 characters per line and 22 lines per page, same as the original file |
| [C06-03 Link to previous section and unlink](https://quirekit.github.io/docx-bench/en/probes/C06-03/index.md#kdocs) | Common | Preserved only | In header editing state only a static “Same as previous” label is shown, with no entry to unlink or relink, and the link relationship is preserved in the export |
| [C06-04 Page number format and restart](https://quirekit.github.io/docx-bench/en/probes/C06-04/index.md#kdocs) | Common | Damaged | The page number dialog can change this section to 1,2,3 starting at 3, but after applying “this section” the next section’s “restart at 1” is cleared (the body becomes 5, 6), and the footer is also converted into a text box; the next section has to be set again and the page number mistakenly inserted into the header deleted |
| [C09-01 Column chart and bar chart](https://quirekit.github.io/docx-bench/en/probes/C09-01/index.md#kdocs) | Common | Preserved only | The chart is treated as a picture; the toolbar has only "More picture features", double-click does nothing, and right-click has no entry for editing data; the exported chart is kept.; Export check: Charts with changed data none, charts with changed title none (cached values only; the embedded workbook was not checked) |
| [C09-02 Line chart and combo chart](https://quirekit.github.io/docx-bench/en/probes/C09-02/index.md#kdocs) | Common | Preserved only | The chart is treated as a picture; the toolbar, double-click and right-click have no entry for changing the chart title or axes; the exported chart is kept.; Export check: Lines with changed color none, lines with changed markers none |
| [C09-03 Pie and doughnut charts](https://quirekit.github.io/docx-bench/en/probes/C09-03/index.md#kdocs) | Common | Preserved only | The chart is treated as a picture; the toolbar, double-click and right-click have no entry for changing the series color or sectors; the exported chart is kept.; Export check: Series with changed values: none, series with changed data labels ['占比'] |
| [C10-02 Caption](https://quirekit.github.io/docx-bench/en/probes/C10-02/index.md#kdocs) | Common | Preserved only | Neither the Insert tab (including overflow items), the right-click menu nor the Efficiency tab has a caption entry, and the built-in browser clipboard is unavailable so a caption cannot be copied; the exported SEQ field is preserved; Export check: Captions 4→4, no new caption |
| [C10-03 Cross-reference](https://quirekit.github.io/docx-bench/en/probes/C10-03/index.md#kdocs) | Common | Preserved only | Neither the Insert tab nor the right-click menu has a cross-reference entry, the right-click menu has no update field either, and the exported REF field is preserved; Export check: Reference fields 7→7; bookmarks whose heading was changed: 0, of which text-type references updated: 0, still the old result: 0. |
| [C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md#kdocs) | Common | Unavailable | Characters typed in the numerator of a fraction are not shown and the original character is deleted (restored by undo); neither the right-click menu nor the toolbar inside the equation has an entry for the radical degree.; Export check: New numerators appear: none; radicals with a degree 1→1 |
| [C13-04 Matrix and piecewise function](https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md#kdocs) | Common | Damaged | Selected one element in the matrix and typed 5; the whole matrix was replaced by [5] (undone to restore), and there is no entry to add rows to the piecewise function; Export check: Matrix elements changed (9→9 cells); piecewise function rows 2→2 (eqArr or matrix notation both counted) |
| [C13-05 Integral, summation and limit](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md#kdocs) | Common | Damaged | Selected the integral upper limit and typed 2; the whole integral was replaced with “2” (undone to restore), so only the limits cannot be changed; Export check: n-ary operators 3→3; new upper and lower limits: none |
| [C14-01 Phonetic guide](https://quirekit.github.io/docx-bench/en/probes/C14-01/index.md#kdocs) | Common | Preserved only | The Home tab (including overflow items), the text effects drop-down and right-click have no phonetic guide entry; the exported EQ phonetic fields are kept. |
| [C01-05 Superscript and subscript, raised and lowered position](https://quirekit.github.io/docx-bench/en/probes/C01-05/index.md#kdocs) | Common | Partial | The subscript button in the text panel on the right changes the superscript of m² to subscript; neither the text panel nor the Home tab has a character position (raise/lower) setting, so raising by 3 pt is not possible; existing raise/lower is kept.; Export check: Superscript 1→0, subscript 1→2; new text raised 3 pt: none |
| [C01-06 Character spacing and scale](https://quirekit.github.io/docx-bench/en/probes/C01-06/index.md#kdocs) | Common | Partial | In the text panel on the right, the scale drop-down 200%→150% is correct, but condensed character spacing can only be entered in centimeters with two decimals; the minimum 0.04 cm exports as condensed by 1.15 pt rather than 1 pt.; Export check: Expanded line spacing ['-23'] (expected -20), scale line ['150'] (expected 150) |
| [C01-07 Highlight and character shading](https://quirekit.github.io/docx-bench/en/probes/C01-07/index.md#kdocs) | Common | Partial | Home → Highlight drop-down changes yellow to green: succeeded; neither the Home or Page tabs nor the text/paragraph panels on the right have a character shading entry, so character shading cannot be added.; Export check: The yellow line sample became green; text newly given character shading: none |
| [C01-09 Emphasis mark](https://quirekit.github.io/docx-bench/en/probes/C01-09/index.md#kdocs) | Common | Partial | The Home tab, the right-click → Font panel and the underline styles have no emphasis mark entry; it can only be copied with Format Painter from existing emphasis-mark text, and export is em=dot. |
| [C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md#kdocs) | Common | Partial | In the paragraph panel on the right, clear "Keep with next" and check "Keep lines together" and "Page break before"; export has keepLines and pageBreakBefore in effect.; Export check: Keep with next toggled in 0 places, keep lines together toggled in 1 place, page break before added in 1 place |
| [C05-02 Margins and gutter](https://quirekit.github.io/docx-bench/en/probes/C05-02/index.md#kdocs) | Common | Partial | Page → Margins → More settings changed this section’s top margin to 3 cm and left margin to 3.5 cm, which takes effect; the margins dialog has no gutter option, so the gutter position cannot be changed (the original 1 cm gutter is kept); Export check: Margin changed: top, left; gutter width 567→567, gutter at top=False (gutter position not changed) |
| [C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md#kdocs) | Common | Partial | Insert → Break dropdown → odd-page section break is newly inserted successfully (export oddPage); there is no entry to change the type of an existing section break, and Backspace to delete a next-page section break merges paragraphs and makes the previous section lose its page setup, so it cannot be changed to continuous |
| [C06-01 Different first page](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md#kdocs) | Common | Partial | The first-page header can be edited directly; “Different first page” is only in the “Page number → More settings” dialog, and clearing it also inserts a page number into this section, which then has to be deleted manually, a detour |
| [C06-05 Page X of Y](https://quirekit.github.io/docx-bench/en/probes/C06-05/index.md#kdocs) | Common | Partial | In footer editing state the page number menu is unavailable, so PAGE/NUMPAGES cannot be inserted at the cursor; only the “第 1 页 共 x 页” preset in the page number dialog can be used, which moves the whole existing footer as a page number and does not allow free insertion |
| [C06-06 Pictures, tables and floating objects in headers](https://quirekit.github.io/docx-bench/en/probes/C06-06/index.md#kdocs) | Common | Partial | The header table cell can be typed in directly (the export contains “已修改”), but the header floating picture can only be selected, and dragging only brings up the right-click menu, so its position cannot be moved; Export check: Floating picture position unchanged; table cell text changed |
| [C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md#kdocs) | Common | Partial | Text can be entered in a diagonal-line cell and is preserved in the export, but neither the cell floating toolbar's border dropdown nor the table handle menu has a diagonal line option, so the diagonal line cannot be removed; Export check: The text of the first cell was changed; the upper-left diagonal line is still there and the upper-right diagonal line is still there; reflected: header text changed, missing: diagonal line deleted |
| [C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md#kdocs) | Common | Partial | The cell floating toolbar changes vertical alignment to bottom (exported as vAlign=bottom), but the handle menu, right-click and text layout have no entry for cell margins or text direction; Export check: Cells changed: margins 0, vertical alignment 1, text direction 0; reflected: vertical alignment; missing: margins, text direction. |
| [C07-07 Fixed column width and autofit to contents.](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md#kdocs) | Common | Partial | The column border shows a drag cursor but the automated drag did not take effect, so the right-click "Column width" input was used to widen column 2; "AutoFit" has only fit to page width and distribute rows/columns evenly, with no "autofit to contents"; Export check: Column widths [1200, 3000, 4826]→[1200, 3600, 4826]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents |
| [C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md#kdocs) | Common | Partial | Table handle menu → Alignment changed the whole table to right-aligned (export jc=right), but there is no entry for table left indent; Export check: Centered table jc center→right (row level ['right']); left indent 840→840; reflected: change to right alignment; missing: change left indent. |
| [C07-11 Irregular table](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md#kdocs) | Common | Partial | Right-click → Insert rows/columns → Insert 1 column to the right succeeds (export has a 7-column grid, gridBefore/gridAfter kept), but right-click and the floating toolbar offer only delete row/column/table, with no delete cell.; Export check: Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted |
| [C08-01 In-line pictures](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md#kdocs) | Common | Partial | Dragging the bottom-right handle resizes an inline picture; the right-click menu has a "Change picture" entry, but clicking it only opens the system file picker; the test environment cannot select a file, so the replacement was not verified; Export check: The picture was resized, but the picture content was not replaced. |
| [C10-01 Table of contents](https://quirekit.github.io/docx-bench/en/probes/C10-01/index.md#kdocs) | Common | Partial | After applying "Heading 2" to a new paragraph, the TOC tool's "Update entire table" shows the new entry; but the new heading is pushed alone to the next page in WPS Office (web), and the TOC page number still reads 1, so the display and the TOC disagree |
| [C11-03 Endnote position](https://quirekit.github.io/docx-bench/en/probes/C11-03/index.md#kdocs) | Common | Partial | Insert → Footnote/Endnote dropdown → Insert Endnote adds the iii-th endnote and the export preserves it, but the endnote settings dialog has only number format, numbering method and apply-to scope, and no position (end of section / end of document) option |

### Screenshots of editing deductions

*C02-06 Paragraph borders and shading · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-06-after.webp)

*C04-02 Chinese numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-02-after.webp)

*C04-05 Legal-style numbering · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C04/edit/C04-05-after.webp)

*C05-05 Document grid · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-05-after.webp)

*C06-03 Link to previous section and unlink · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-03-after.webp)

*C06-04 Page number format and restart · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-04-after.webp)

*C09-01 Column chart and bar chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-01-after.webp)

*C09-02 Line chart and combo chart · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-02-after.webp)

*C09-03 Pie and doughnut charts · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C09/edit/C09-03-after.webp)

*C10-02 Caption · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-02-after.webp)

*C10-03 Cross-reference · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-03-after.webp)

*C13-03 Fraction, radical, superscript/subscript · Editing Unavailable: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-03-after.webp)

*C13-04 Matrix and piecewise function · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-after.webp)

*C13-05 Integral, summation and limit · Editing Damaged: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-05-after.webp)

*C14-01 Phonetic guide · Editing Preserved only: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C14/edit/C14-01-after.webp)

*C01-05 Superscript and subscript, raised and lowered position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-05-after.webp)

*C01-06 Character spacing and scale · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-06-after.webp)

*C01-07 Highlight and character shading · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-07-after.webp)

*C01-09 Emphasis mark · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C01/edit/C01-09-after.webp)

*C02-07 Pagination control · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C02/edit/C02-07-after.webp)

*C05-02 Margins and gutter · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-02-after.webp)

*C05-03 Section break types · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-03-after.webp)

*C06-01 Different first page · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-01-after.webp)

*C06-05 Page X of Y · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-05-after.webp)

*C06-06 Pictures, tables and floating objects in headers · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C06/edit/C06-06-after.webp)

*C07-05 Diagonal header · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-05-after.webp)

*C07-06 Cell margins, vertical alignment and text direction · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-after.webp)

*C07-07 Fixed column width and autofit to contents. · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-after.webp)

*C07-10 Table alignment and indent · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-after.webp)

*C07-11 Irregular table · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-after.webp)

*C08-01 In-line pictures · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C08/edit/C08-01-after.webp)

*C10-01 Table of contents · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C10/edit/C10-01-after.webp)

*C11-03 Endnote position · Editing Partial: before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C11/edit/C11-03-after.webp)

## Round trip deductions (5 below full marks, 116 full marks)

| Probe | Tier | Verdict | Reason |
| --- | --- | --- | --- |
| [C04-06 Bullets](https://quirekit.github.io/docx-bench/en/probes/C04-06/index.md#kdocs) | Common | Partial | Judged by interface screenshots; symbol font bullets are correct; the picture bullet (blue square) displays as a black dot; round trip: the picture bullet is clearly enlarged after reopening |
| [C11-02 Long footnote continued across pages](https://quirekit.github.io/docx-bench/en/probes/C11-02/index.md#kdocs) | Common | Partial | Footnote continuation across pages takes effect, but the “(continued on next page)” continuation notice is missing; round trip: the “(continued on next page)” continuation notice is lost, and footnotes has no continuationNotice |
| [C12-05 Comments, replies and resolved](https://quirekit.github.io/docx-bench/en/probes/C12-05/index.md#kdocs) | Common | Partial | The two comments and the reply are shown in the comment pane, but a resolved thread looks the same as an unresolved one (Word dims it); round trip: the comment author initials are lost, and [甲1] becomes [1] |
| [C12-06 Multiple authors](https://quirekit.github.io/docx-bench/en/probes/C12-06/index.md#kdocs) | Common | Partial | The tracked changes and comments of all four authors are shown, but all tracked-change colors are red and are not distinguished by author. Round trip: some comment author initials are lost, and [丙3] becomes [3]. |
| [C11-04 Footnote separator and continuation separator](https://quirekit.github.io/docx-bench/en/probes/C11-04/index.md#kdocs) | Ordinary | Partial | Short separator and the continuation of footnote 4 across pages are correct, but the “(continued on next page)” continuation notice is missing; round trip: the “(continued on next page)” continuation notice is lost |

### Screenshots of round trip deductions

*C04-06 Bullets · Round trip Partial · Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C04/p06.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export/p06.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C04/reopen/export-edited/p06.webp)

*C11-02 Long footnote continued across pages · Round trip Partial · Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p03.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p03.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p03.webp)

*C12-05 Comments, replies and resolved · Round trip Partial · Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p05.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p05.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p05.webp)

*C12-06 Multiple authors · Round trip Partial · Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C12/p06.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export/p06.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C12/reopen/export-edited/p06.webp)

*C11-04 Footnote separator and continuation separator · Round trip Partial · Round trip: WPS Office (web)'s saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C11/p07.webp)
- ![Word opening WPS Office (web)'s as-opened export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export/p07.webp)
- ![Word opening WPS Office (web)'s edited export](https://quirekit.github.io/docx-bench/img/kdocs/C11/reopen/export-edited/p07.webp)

## Compare with another editor

[WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/compare/wps-vs-kdocs/index.md)[QuireKit Classic](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-classic/index.md)[LibreOffice](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-libreoffice/index.md)[MROffice](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-mroffice/index.md)[WordCraft](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-wordcraft/index.md)[GenOffice](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-genoffice/index.md)[Euro-Office](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-euro-office/index.md)[ONLYOFFICE](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-onlyoffice/index.md)[docx-editor](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-docx-editor/index.md)[OfficeCLI](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-officecli/index.md)[Univer](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-univer/index.md)[JitWord](https://quirekit.github.io/docx-bench/en/compare/kdocs-vs-jitword/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
