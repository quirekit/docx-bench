# C07-07 Fixed column width and autofit to contents.

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-07/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-07/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-07/index.md

C07 Table · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Dragging the column border changes the column width; switched to "AutoFit to contents"
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-07.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Partial | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Preserved only | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Partial | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p11)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WPS Office (desktop) p11](https://quirekit.github.io/docx-bench/img/wps/C07/p11.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three tables with fixed column width, autofit to contents and autofit to window match Word (spell-check squiggles appear on screen).

**Editing** (UI verdict: Partial): A handle appears when hovering over a column boundary and can be dragged to change the column width, but table settings and menus have no "AutoFit to contents" entry.

**Export check** (Partial): Column widths [1200, 3000, 4826]→[1200, 2100, 4826]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents

*QuireKit Classic display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![QuireKit Classic p10](https://quirekit.github.io/docx-bench/img/classic/C07/p10.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-07-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): The column border shows a drag cursor but the automated drag did not take effect, so the right-click "Column width" input was used to widen column 2; "AutoFit" has only fit to page width and distribute rows/columns evenly, with no "autofit to contents"

**Export check** (Partial): Column widths [1200, 3000, 4826]→[1200, 3600, 4826]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents

*WPS Office (web) display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WPS Office (web) p10](https://quirekit.github.io/docx-bench/img/kdocs/C07/p10.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-07-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

**Editing** (UI verdict: Partial): Table → Properties → Column: changing the width of column 1 works, dragging the column border does not take effect; Table → Size → AutoFit to contents widens columns once based on content, there is no persistent “adjust to contents” switch, and the export is still tblLayout fixed

**Export check** (Partial): Column widths [1200, 3000, 4826]→[3059, 2068, 3899]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents

*LibreOffice display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![LibreOffice p10](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p10.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-07-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three tables with fixed column width, autofit to contents and autofit to window match Word.

**Editing** (UI verdict: Editable): Dragged the right border of column 1 with the mouse to widen the column, then right-click → AutoFit → AutoFit to Contents; the exported table width and cell widths become auto and the fixed layout is canceled

**Export check** (Preserved): Column widths [1200, 3000, 4826]→[4320, 2400, 4560]; layout fixed→autofit

*MROffice display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![MROffice p10](https://quirekit.github.io/docx-bench/img/mroffice/C07/p10.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-07-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Fixed column width, autofit to contents and autofit to window all match Word.

**Editing** (UI verdict: Editable): Dragging the right border of the first column widens it; Table Layout → AutoFit → AutoFit to contents, and the column with a long word widens with its content

**Export check** (Preserved): Column widths [1200, 3000, 4826]→[3038, 1994, 3994]; layout fixed→autofit

*WordCraft display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![WordCraft p10](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p10.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-07-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three tables with fixed column width, autofit to contents and autofit to window match Word. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Editable): Dragging the column border changes the column width; Table Layout → AutoFit → AutoFit Contents changes the fixed-column-width table to fit contents, and the column with a long word widens accordingly

**Export check** (Preserved): Column widths [1200, 3000, 4826]→[3045, 1995, 3990]; layout fixed→autofit

*GenOffice display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![GenOffice p10](https://quirekit.github.io/docx-bench/img/genoffice/C07/p10.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-07-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Fixed column width, autofit to contents and autofit to window all match Word.

*Euro-Office display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![Euro-Office p09](https://quirekit.github.io/docx-bench/img/euro-office/C07/p09.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Dragged the border between columns 1 and 2 with the mouse to widen column 1; in the table settings on the right, checked “Resize to fit contents”, and the fixed-width table changes to fit contents

**Export check** (Preserved): Column widths [1200, 3000, 4826]→[1962, 2238, 4826]; layout fixed→autofit

*ONLYOFFICE display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![ONLYOFFICE p10](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p10.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-07-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three tables with fixed column width, autofit to contents and autofit to window match Word.

**Editing** (UI verdict: Partial): Dragging the right border of the first column changes the column width (80→120px); neither the right-click menu nor "More" has "AutoFit to contents"

**Export check** (Partial): Column widths [1200, 3000, 4826]→[1800, 2400, 4826]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents

*docx-editor display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![docx-editor p10](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p10.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-07-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three tables with fixed column width, autofit to contents and autofit to window match Word.

**Editing** (UI verdict: Partial): set each cell's width changes the column widths (tblGrid is synchronized), and set table layout=autofit switches to autofit to contents; the table width does not accept auto and can only be written as width=0, and the column widths still keep their original values

**Export check** (Preserved): Column widths [1200, 3000, 4826]→[1200, 4200, 3626]; layout fixed→autofit

*OfficeCLI display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C07/p12.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-07-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three tables with fixed column width, autofit to contents and autofit to window match Word.

**Editing** (UI verdict: Preserved only): Fixed column width is displayed, but dragging a column border does not change the column width; the Table tab has only distribute evenly and column type, with no "autofit to contents" or column width value entry.

**Export check** (Not reflected): Column widths [1200, 3000, 4826]→[1200, 3000, 4826]; layout fixed→fixed

*Univer display (p10)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![Univer p10](https://quirekit.github.io/docx-bench/img/univer/C07/p10.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-07-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The three tables with fixed column width, autofit to contents and autofit to window match Word.

**Editing** (UI verdict: Partial): Dragging the column border changes the column width (first column 2.12→3.7 cm, and the exported gridCol changes accordingly); the interface has no AutoFit to contents / AutoFit entry

**Export check** (Partial): Column widths [1200, 3000, 4826]→[2100, 3000, 4830]; layout fixed→fixed; reflected: changed column width; missing: changed to autofit to contents

*JitWord display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p10.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-07-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-07-after.webp)

[← C07-06 Cell margins, vertical alignment and text direction](https://quirekit.github.io/docx-bench/en/probes/C07-06/index.md) · [C07-08 Floating tables and text wrapping →](https://quirekit.github.io/docx-bench/en/probes/C07-08/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
