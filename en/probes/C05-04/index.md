# C05-04 Columns

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-04/index.md

C05 Pages and sections · Common

- **Display check**: Two columns, unequal three columns, line between, column break within a column
- **Edit operation**: Change two columns to three columns, toggle the line between, and insert a column break
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C05-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Partial | Preserved | — |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Editable | Preserved | Preserved |
| [Univer](#univer) | Pending review | Partial | Partial | Partial |
| [JitWord](#jitword) | Missing | Unavailable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Column width, line between and column break are correct, and the three-column section fits entirely on one page in the interface; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p09-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS Office (desktop) p09](https://quirekit.github.io/docx-bench/img/wps/C05/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C05/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Two columns, line between and column break take effect, but in the unequal three columns the text of the second column wraps at about 3.5 cm (the width of the first column) instead of 4.59 cm, so the text overflows into the third column

**Editing** (UI verdict: Editable): Page → Columns: changed two columns to three and removed the line between; Insert → Column Break inserted a column break in a column

**Export check** (Preserved): Columns 2→3, line between True→False, column breaks 1→2

*QuireKit Classic display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C05/p09.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; two columns, unequal three columns and the line between are correct, but the single-column heading and the column content are split across two pages (the continuous section break starts a new page); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Page → Columns → More settings changed two columns to three and removed the line between, and Insert → Page Break → Column Break inserted a column break; the export has num=3 and column break

**Export check** (Preserved): Columns 2→3, line between True→False, column breaks 1→2

*WPS Office (web) display (p09-p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C05/p09.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C05/p10.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C05/edit/C05-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Column width and column break are correct, but the spread line numbers overlap the text between the two columns, and an extra line between is drawn before the empty third column

**Editing** (UI verdict: Editable): Format → Columns changes two columns to three and sets the line between to a solid line; cmd+shift+Enter inserts a column break, and the following text moves to the next column

**Export check** (Partial): Columns 2→3, line between True→True, column breaks 1→2; three columns and column break reflected

*LibreOffice display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![LibreOffice p08](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p08.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C05/edit/C05-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The column widths of the two columns and the unequal three columns and the column break are correct, but the line between is not shown for either column group

**Editing** (UI verdict: Editable): Layout → Columns → More Columns dialog: choose three columns and clear the line between, and Layout → Breaks → Column inserts a column break; export has cols num=3 with no sep, plus one new column break (inserted at the start of the line where the cursor is, in the middle of the two-column paragraph).

**Export check** (Preserved): Columns 2→3, line between True→False, column breaks 1→2

*MROffice display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![MROffice p08](https://quirekit.github.io/docx-bench/img/mroffice/C05/p08.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C05/edit/C05-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Two columns, unequal three columns and column break are correct, but an extra line between is drawn before the empty third column

**Editing** (UI verdict: Editable): Layout → Columns → More Columns: change two columns to three and clear the line between; Layout → Breaks → Column inserts a column break in the first column, and the following text moves to the next column.

**Export check** (Preserved): Columns 2→3, line between True→False, column breaks 1→2

*WordCraft display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p09.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C05/edit/C05-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two-column section is not balanced and the start of the right column moves down, so the last two lines of the left column overlap the text "【三栏】第一栏宽…" of the three-column section below; the line between of the three columns extends up into the two-column area; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Format → Columns…: change the two-column section to three columns and turn off "Line between"; Layout → Breaks → Column Break inserts a column break in the second paragraph of that section; all take effect, and the export is cols num=3 (no sep) and a column-type break (the ribbon "Columns" dropdown has only one/two/three columns, and the line between must be changed from the menu bar dialog)

**Export check** (Preserved): Columns 2→3, line between True→False, column breaks 1→2

*GenOffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C05/p09.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C05/edit/C05-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Two columns, unequal three columns, line between and column break within a column match (the line between in the three-column section is slightly long)

*Euro-Office display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C05/p08.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Two columns, unequal three columns, line between and column break match; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Layout → Columns → Custom Columns: change two columns to three and clear the line between; before "第三栏宽 6.33 cm", insert a column break with Layout → Breaks → Insert Column Break, and the following text moves to the next column.

**Export check** (Preserved): Columns 2→3, line between True→False, column breaks 1→2

*ONLYOFFICE display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![ONLYOFFICE p08](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p08.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/edit/C05-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Two columns, unequal three columns, line between and column break match Word

**Editing** (UI verdict: Preserved only): There is no column setting entry (neither Page Setup nor the Format menu has one), and "Insert → Break" has no column break either, so it cannot be changed to three columns, the line between cannot be toggled, and a column break cannot be inserted

**Export check** (Not reflected): Columns 2→2, line between True→True, column breaks 1→1

*docx-editor display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p09.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The column range is scrambled: the heading and caption paragraphs are placed in the first column, the equal-width two columns are nested on the right side of the page and then split again; the unequal three columns start on a new page

**Editing** (UI verdict: Editable): set /section[11] columns=3 changes two columns to three, set sep=false turns off the line between (sep is not listed in help, and columns.separator is read-only), and add --type pagebreak type=column inserts a column break at the end of the two-column paragraph

**Export check** (Preserved): Columns 2→3, line between True→False, column breaks 1→2

*OfficeCLI display (p12-p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C05/p12.webp)
- ![OfficeCLI p13](https://quirekit.github.io/docx-bench/img/officecli/C05/p13.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C05/edit/C05-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Pending review · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The product page screenshot is cut off and shows only a narrow column about one character wide, so it cannot be judged; after export the column widths are kept but the lines between at both places are lost

**Editing** (UI verdict: Partial): Right-click Section Settings and change two columns to 3 columns, and insert a column break with Insert → Breaks → Column Break; export is still 2 columns with no added column break. The line-between drop-down has no options, and export also lost the original line between.

**Export check** (Partial): Columns 2→2, line between True→False, column breaks 1→2; column break reflected

*Univer display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C05/p09.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export/p09.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C05/reopen/export-edited/p09.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C05/edit/C05-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Two columns, unequal three columns, line between and column break within a column are all not shown, and everything is laid out as a single column; the columns are kept in the round trip

**Editing** (UI verdict: Unavailable): Two columns, three columns and the line between are all shown as a single column; "Insert → Columns" only inserts a new column layout block (undone) and cannot change the number of columns of this section, turn the line between on or off, or insert a column break

**Export check** (Not reflected): Columns 2→2, line between True→True, column breaks 1→1

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p09.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C05/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C05/p02.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C05/edit/C05-04-after.webp)

[← C05-03 Section break types](https://quirekit.github.io/docx-bench/en/probes/C05-03/index.md) · [C05-05 Document grid →](https://quirekit.github.io/docx-bench/en/probes/C05-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
