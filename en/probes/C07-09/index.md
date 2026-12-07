# C07-09 Border conflicts and cell shading

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-09/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-09/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md

C07 Table · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change cell borders and shading
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-09.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | Editable | Preserved | — |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Deviation | Damaged | Preserved | — |
| [GenOffice](#genoffice) | Deviation | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | Editable | Partial | Partial |
| [docx-editor](#docx-editor) | Deviation | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Deviation | Partial | Partial | Partial |
| [JitWord](#jitword) | Deviation | Partial | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The A2/A3 border conflict is shown as a thin blue line (Word shows a red double line), and the green 3 pt border is too thin; shading is correct; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C07/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The A2/A3 border conflict is shown in blue (in Word the red double line wins); horizontal-stripe shading is shown as solid

**Editing** (UI verdict: Editable): After selecting cells, “Select border position” changed the border color and applied it to all borders, and “Cell background” was changed to yellow; the result is correct.

**Export check** (Preserved): Cells with changed borders: 4, changed shading: 1; no table-level border change

*QuireKit Classic display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C07/p12.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-09-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; at the border conflict a blue single line is shown, while in Word the red double line wins; shading is correct; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): After selecting cells, the floating toolbar “Borders” can choose a 3 pt line width and add four borders, and “Fill color” changed to green shading; the export tcBorders and shd are correct

**Export check** (Preserved): Cells with changed borders: 5, changed shading: 2; no table-level border change

*WPS Office (web) display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C07/p12.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-09-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Border conflicts are correct, and the horizontal stripe shading is shown as solid color

**Editing** (UI verdict: Editable): After Table → Select → Cell, Table → Properties → Borders set a red 1.5 pt outer border and a light yellow background; without selecting a cell first the border applies to the whole table

**Export check** (Preserved): Cells with changed borders: 12, changed shading: 1; table-level border changed

*LibreOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p12.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-09-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The red double line wins, and horizontal stripe and pattern shading are correct, but for the “no border on four sides” cell, the top and left edges it shares with adjacent cells are removed as well (Word keeps the adjacent cells’ lines)

**Editing** (UI verdict: Editable): Table Design → Table Borders → Outside Borders added four borders to the “no border on four sides” cell, and cell shading was set to standard yellow; the export has tcBorders and shd FFFF00

**Export check** (Preserved): Cells with changed borders: 4, changed shading: 1; no table-level border change

*MROffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C07/p12.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-09-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The A2/A3 border conflict is shown as a blue line (Word shows a red double line), the 25% pattern shading is missing and shown as a white background, and horizontal-stripe shading is shown as solid

**Editing** (UI verdict: Damaged): Table Design → Shading can change a cell’s color; Table Design → Borders applies to the whole table even after first choosing “Select cells”, and the original red double line, green 3 pt and blue dashed cell borders are all unified into a thin black line (the border change was undone)

**Export check** (Partial): Cells with changed borders: 0, changed shading: 1; no table-level border change; reflected: cell shading, missing: cell borders

*WordCraft display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p12.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-09-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The red border at the A2/A3 conflict is correct but shown as a thin single line (Word shows a thick red double line); the 1.5 pt outer border is too thin; horizontal-stripe shading is shown as solid; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Table Design → Shading, Pen weight, Pen color and Borders can add light green shading and a 3 pt red outer border to a cell (first use Table Layout → Select → Select Cell, otherwise the outer border is added to the whole table); after undoing one whole-table outer border, the original 1.5 pt table outer border becomes thinner

**Export check** (Preserved): Cells with changed borders: 10, changed shading: 3; no table-level border change

*GenOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C07/p12.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-09-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The A2/A3 border conflict is shown as a blue line (Word shows a red double line); horizontal-stripe shading is shown as solid

*Euro-Office display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Euro-Office p11](https://quirekit.github.io/docx-bench/img/euro-office/C07/p11.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The A2/A3 border conflict is shown in blue (Word shows a red double line); horizontal-stripe shading is shown as solid; round trip: the red double bottom border is lost, while the green line and the shading are kept

**Editing** (UI verdict: Editable): Table settings on the right: add a 1.5 pt red outer border to the "no borders on all four sides" cell and set the shading to yellow.

**Export check** (Preserved): Cells with changed borders: 5, changed shading: 1; no table-level border change

*ONLYOFFICE display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p12.webp)

*Round trip: ONLYOFFICE's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening ONLYOFFICE's as-opened export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export/p12.webp)
- ![Word opening ONLYOFFICE's edited export](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/reopen/export-edited/p12.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-09-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Border conflict with the red double line winning is correct, but the horizontal stripe shading is shown as solid color

**Editing** (UI verdict: Editable): In the table items under "More", set All borders, Double line style and a red border on the "no borders on all four sides" cell, and change the shading to yellow with Cell Fill Color (border succeeded, line style succeeded, color succeeded, shading succeeded).

**Export check** (Preserved): Cells with changed borders: 1, changed shading: 1; no table-level border change

*docx-editor display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p12.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-09-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The red double line at the A2/A3 conflict is shown as a thin single line, the 25% pattern shading is not shown, and horizontal stripes are shown as solid

**Editing** (UI verdict: Editable): set cell border.all=double;12;C00000 and fill=C6E0B4 change the cell border and shading

**Export check** (Preserved): Cells with changed borders: 1, changed shading: 1; no table-level border change

*OfficeCLI display (p14)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![OfficeCLI p14](https://quirekit.github.io/docx-bench/img/officecli/C07/p14.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-09-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The red double line at the A2/A3 conflict is shown as a thin single line, the 25% pattern shading is not shown, and horizontal stripes are shown as solid; after export the conflict becomes a blue line, and the pattern shading and stripes are lost

**Editing** (UI verdict: Partial): In the Table tab the shading of the “solid shading” cell was changed to blue and takes effect, but the border color, Dashed 1.5pt and outer border settings do not apply to the table, and the exported borders are unchanged

**Export check** (Preserved): Cells with changed borders: 4, changed shading: 1; no table-level border change

*Univer display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C07/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p12.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-09-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Partial · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: The A2/A3 conflict is shown as a blue single line instead of a red double line, and horizontal-stripe shading is shown as solid; in the export the red double line at the conflict is kept, but the 25% pattern shading and the horizontal stripes are lost and become solid

**Editing** (UI verdict: Partial): Cell borders offer line width, line style and border position, and the cell background color can be changed (exported shd 8CE99A); there is no border color option, and after choosing "All borders" the line width returns to the default 1px, and the exported border is 0.75 pt

**Export check** (Preserved): Cells with changed borders: 12, changed shading: 3; no table-level border change

*JitWord display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p06.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p06.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-09-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-09-after.webp)

[← C07-08 Floating tables and text wrapping](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md) · [C07-10 Table alignment and indent →](https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
