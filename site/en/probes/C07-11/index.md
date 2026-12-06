# C07-11 Irregular table

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-11/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-11/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md

C07 Table · Common

- **Display check**: Rows with different column counts, gridBefore and gridAfter.
- **Edit operation**: Insert a column in the irregular table and delete a cell.
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-11.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [MROffice](#mroffice) | Correct | Partial | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Partial | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Partial | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WPS Office (desktop) p15](https://quirekit.github.io/docx-bench/img/wps/C07/p15.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Column counts of each row and gridBefore/gridAfter match Word.

**Editing** (UI verdict: Partial): Right-click "Insert column to the right" can insert a column into the irregular table, but there is no entry for deleting a single cell (only rows, columns or the whole table can be deleted).

**Export check** (Partial): Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted

*QuireKit Classic display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![QuireKit Classic p14](https://quirekit.github.io/docx-bench/img/classic/C07/p14.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-11-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): Right-click → Insert rows/columns → Insert 1 column to the right succeeds (export has a 7-column grid, gridBefore/gridAfter kept), but right-click and the floating toolbar offer only delete row/column/table, with no delete cell.

**Export check** (Partial): Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted

*WPS Office (web) display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WPS Office (web) p14](https://quirekit.github.io/docx-bench/img/kdocs/C07/p14.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-11-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

**Editing** (UI verdict: Partial): Table → Insert → Insert column after works, but the new cells are not aligned across rows; the table menu and right-click “Delete” offer only row, column and table, with no delete cell

**Export check** (Partial): Grid columns 6→8; disappeared cells: none; reflected: a column inserted, missing: a cell deleted

*LibreOffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![LibreOffice p14](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p14.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-11-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Column counts of each row and gridBefore/gridAfter match Word.

**Editing** (UI verdict: Partial): Table Layout → Insert → Insert Right works, but spans in irregular rows are widened (3-2 and 4-1 span 3 columns, 5-2 spans 4 columns); the Delete Cells dialog says “The table has merged cells, so cells cannot be moved”, and neither shift left nor shift up can be selected, so only a whole row or column can be deleted, not a single cell

**Export check** (Partial): Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted

*MROffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![MROffice p14](https://quirekit.github.io/docx-bench/img/mroffice/C07/p14.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-11-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Column counts of each row and gridBefore/gridAfter are structurally correct, but the 6 columns are not evenly divided (first and last columns too wide, middle columns too narrow).

**Editing** (UI verdict: Partial): Right-click → Insert → Insert Column to the Right and Delete → Delete Cells both run, but the inserted column is misaligned by one cell in row 2, which has leading spaces, and after deleting 2-4, the column widths of columns 1-5 in row 1 also change.

**Export check** (Preserved): Grid columns 6→7; disappeared cells: ['2-4']

*WordCraft display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![WordCraft p14](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p14.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-11-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Column counts of each row and gridBefore/gridAfter match Word. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): Table Layout → Insert Right inserted a column in the irregular table (gridBefore/gridAfter and spans of each row adjusted accordingly); Table Layout → Delete → Delete Cells… with “Shift cells left” deleted 1-6, and the export has gridAfter=1; all correct

**Export check** (Preserved): Grid columns 6→7; disappeared cells: ['1-6']

*GenOffice display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![GenOffice p14](https://quirekit.github.io/docx-bench/img/genoffice/C07/p14.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-11-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Rows with different column counts, gridBefore and gridAfter match Word.

*Euro-Office display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![Euro-Office p13](https://quirekit.github.io/docx-bench/img/euro-office/C07/p13.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Partial): Right-click "1-3" → Insert → Right column adds a column to each row; right-click "2-3" → Delete → Cell (shift left) deletes that cell. When the column is inserted, rows 3 and 5 gain an extra space before the cell that spans columns, and the spanning position of 3-2 and 5-2 shifts right by one cell, misaligned with the columns above.

**Export check** (Preserved): Grid columns 6→9; disappeared cells: ['2-3']

*ONLYOFFICE display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![ONLYOFFICE p14](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p14.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-11-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Column counts of each row and the positions of gridBefore/gridAfter are correct, but the top borders of 3-1 and 3-3 above the empty grid are missing.

**Editing** (UI verdict: Preserved only): In the irregular table, "Insert column left/right" in the right-click menu is grayed out and unavailable, so columns cannot be inserted; the right-click menu has only Delete row/Delete column/Delete table, and no way to delete a single cell

**Export check** (Not reflected): Grid columns 6→6; disappeared cells: none

*docx-editor display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![docx-editor p14](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p14.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-11-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: gridBefore is ignored: rows 2 and 4 are left-aligned to the first column, and the cells are misplaced as a whole

**Editing** (UI verdict: Partial): remove tc deletes one cell in row 2 successfully; add --type column can only append a column at the end (inserting in the middle is rejected because of cells spanning columns), the new cells in rows 2 and 5 with gridAfter are placed before the trailing blank cell, so column positions are scrambled and widths are uneven

**Export check** (Preserved): Grid columns 6→7; disappeared cells: ['2-2']

*OfficeCLI display (p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![OfficeCLI p16](https://quirekit.github.io/docx-bench/img/officecli/C07/p16.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-11-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Column counts of each row and gridBefore/gridAfter match Word.

**Editing** (UI verdict: Partial): Insert column right in the Table tab inserts a column, and the export has 7 columns; the Delete menu has only delete row, column and table, with no delete cell

**Export check** (Partial): Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted

*Univer display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![Univer p14](https://quirekit.github.io/docx-bench/img/univer/C07/p14.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-11-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Column counts of each row and gridBefore/gridAfter match Word.

**Editing** (UI verdict: Partial): After selecting cells 1-3 and 2-2, the table floating toolbar “Add column right” adjusts spans and gridBefore/After correctly; there is no entry to delete a single cell, and after export all column widths of the table are lost (every gridCol is 100)

**Export check** (Partial): Grid columns 6→7; disappeared cells: none; reflected: a column inserted, missing: a cell deleted

*JitWord display (p05-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p14.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C07/p06.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-11-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-11-after.webp)

[← C07-10 Table alignment and indent](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md) · [C08-01 In-line pictures →](https://quirekit.github.io/docx-bench/en/probes/C08-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
