# C07-06 Cell margins, vertical alignment and text direction

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-06/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-06/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md

C07 Table · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change cell margins, vertical alignment and text direction
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-06.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Partial | — |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Wrong | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Deviation | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WPS Office (desktop) p10](https://quirekit.github.io/docx-bench/img/wps/C07/p10.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins, vertical alignment and the three text directions match Word

**Editing** (UI verdict: Editable): "Table settings → Cell" changes the left margin to 1 cm, and the "Cell vertical alignment" menu changes to bottom alignment and vertical text; the result is correct.

**Export check** (Preserved): Cells changed: margins 1, vertical alignment 1, text direction 1.

*QuireKit Classic display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![QuireKit Classic p09](https://quirekit.github.io/docx-bench/img/classic/C07/p09.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-06-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): The cell floating toolbar changes vertical alignment to bottom (exported as vAlign=bottom), but the handle menu, right-click and text layout have no entry for cell margins or text direction

**Export check** (Partial): Cells changed: margins 0, vertical alignment 1, text direction 0; reflected: vertical alignment; missing: margins, text direction.

*WPS Office (web) display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WPS Office (web) p09](https://quirekit.github.io/docx-bench/img/kdocs/C07/p09.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-06-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: In "Rotate 90 degrees", Chinese characters stack upright instead of lying on their side; after the round trip, "vertical text" becomes a whole rotation

**Editing** (UI verdict: Editable): Table → Properties: on the Borders page the cell padding is changed to 0.5 cm; on the Text Flow page, vertical centering is set and the text direction is changed to vertical (top to bottom)

**Export check** (Preserved): Cells changed: margins 6, vertical alignment 1, text direction 2.

*LibreOffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![LibreOffice p09](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p09.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p09.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-06-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins, vertical alignment and rotate 90°/270° take effect, but the “vertical text” cell is displayed horizontally, and “rotate 90 degrees” wraps into two columns

**Editing** (UI verdict: Editable): In the Table Layout tab the alignment button was changed to bottom-aligned, the text direction drop-down was set to “Rotate 90°”, and Table Properties → Cell → Options… changed the individually set left margin to 0.5 cm; the export has vAlign bottom, textDirection tbRl, tcMar left 283

**Export check** (Preserved): Cells changed: margins 1, vertical alignment 1, text direction 2.

*MROffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![MROffice p09](https://quirekit.github.io/docx-bench/img/mroffice/C07/p09.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-06-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Cell margins and vertical alignment are correct, and in "Rotate 90 degrees" the digits "90" are shown upside down as "06"

**Editing** (UI verdict: Editable): Table layout: alignment changed to vertically centered, text direction changed to vertical, cell margin left changed to 0.5 cm (applies to the whole table)

**Export check** (Preserved): Cells changed: margins 6, vertical alignment 1, text direction 2.

*WordCraft display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![WordCraft p09](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p09.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-06-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins, vertical alignment and the three text directions match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Table → Table Properties… → Cell: changed the “top-aligned” cell to bottom-aligned; Table Layout → Text Direction changed the vertical-text cell to horizontal; Table Layout → Cell Margins changed this table’s default margins to 0.2 cm top and 0.5 cm left; all take effect and are preserved

**Export check** (Preserved): Cells changed: margins 6, vertical alignment 1, text direction 1.

*GenOffice display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![GenOffice p09](https://quirekit.github.io/docx-bench/img/genoffice/C07/p09.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-06-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The "vertical text" cell is shown horizontally; cell margins, vertical alignment and both rotation directions are correct

*Euro-Office display (p08)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Euro-Office p08](https://quirekit.github.io/docx-bench/img/euro-office/C07/p08.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Wrong · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The "vertical text" cell is shown horizontally, and the other directions and alignments are correct; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click cell → Advanced Table Settings → Cell: clear "use default margins" and set the left margin to 1 cm; right-click → Text Alignment changes one cell to vertical center and the "top align" cell to bottom; right-click → Text Direction changes the vertical-text cell to rotate upward. All take effect immediately.

**Export check** (Preserved): Cells changed: margins 1, vertical alignment 2, text direction 1.

*ONLYOFFICE display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![ONLYOFFICE p09](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p09.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-06-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins and vertical alignment are correct and rotate 270° is correct, but the vertical text and rotate 90° cells are displayed horizontally

**Editing** (UI verdict: Partial): The right-click menu "Vertical alignment" can change a cell to bottom alignment; there are no cell margin or text direction settings.

**Export check** (Partial): Cells changed: margins 0, vertical alignment 1, text direction 0; reflected: vertical alignment; missing: margins, text direction.

*docx-editor display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![docx-editor p09](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p09.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-06-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins and vertical alignment are correct, but vertical text is displayed horizontally, rotate 270° has the same direction as 90°, and the column width also differs from Word

**Editing** (UI verdict: Editable): set cell padding.top=200, padding.left=400 changes the margins, valign=bottom changes vertical alignment, and textDirection=tbrl changes the text direction

**Export check** (Preserved): Cells changed: margins 1, vertical alignment 1, text direction 1.

*OfficeCLI display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![OfficeCLI p11](https://quirekit.github.io/docx-bench/img/officecli/C07/p11.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-06-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Margins and vertical alignment are correct and vertical text is correct, but the rotate 90° and 270° cells are displayed horizontally

**Editing** (UI verdict: Preserved only): Cell margins, vertical alignment and text direction can be kept, but the table tab has only shading, borders, insert/delete, merge, distribute, table alignment, sort and so on, with no corresponding entry

**Export check** (Not reflected): Cells changed: margins 0, vertical alignment 0, text direction 0.

*Univer display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Univer p09](https://quirekit.github.io/docx-bench/img/univer/C07/p09.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-06-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Cell margins, row height and vertical alignment are correct, but the three cells with vertical text, rotate 90° and rotate 270° are shown horizontally; the export loses the text direction, and in Word the three cells become horizontal

**Editing** (UI verdict: Partial): The table floating toolbar “Vertical alignment” can change the “top-aligned” cell to bottom, and the export has vAlign=bottom; there is no entry for cell margins and text direction (all three text directions are also displayed horizontally)

**Export check** (Partial): Cells changed: margins 0, vertical alignment 1, text direction 3; reflected: vertical alignment, text direction; missing: margins.

*JitWord display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p09.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p05.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p05.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-06-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-06-after.webp)

[← C07-05 Diagonal header](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md) · [C07-07 Fixed column width and autofit to contents. →](https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
