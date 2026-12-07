# C13-04 Matrix and piecewise function

> HTML: https://quirekit.github.io/docx-bench/en/probes/C13-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C13-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C13-04/index.md

C13 Equation · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change one element in a matrix and add a row to a piecewise function
- **Test file**: [documents/probes/docx/C13-公式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C13-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Deviation | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Damaged | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | Editable | Partial | — |
| [MROffice](#mroffice) | Deviation | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Wrong | Damaged | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Wrong | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Editable | Preserved | Preserved |
| [Univer](#univer) | Wrong | Partial | Lost | Lost |
| [JitWord](#jitword) | Wrong | Partial | Corrupted | Corrupted |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Deviation · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The interface structure is correct, the math font falls back, and digits and superscripts display as italic with slightly loose spacing (garbled text in the PDF appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C13/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The bracket matrix and the piecewise function with a left brace are correct, aligned by &

**Editing** (UI verdict: Partial): The matrix can be edited in the equation editor (element 0 changed to 5), but double-clicking the piecewise function shows “This equation is not compatible with the current editing scheme”, so a row cannot be added to the piecewise function.

**Export check** (Partial): Matrix elements changed (9→9 cells); piecewise function rows 2→2 (eqArr or matrix notation both counted)

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C13/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C13/edit/C13-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The bracket matrix and piecewise function are correct; the digits are italic (not a checkpoint); the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Damaged): Selected one element in the matrix and typed 5; the whole matrix was replaced by [5] (undone to restore), and there is no entry to add rows to the piecewise function

**Export check** (Partial): Matrix elements changed (9→9 cells); piecewise function rows 2→2 (eqArr or matrix notation both counted)

*WPS Office (web) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C13/p04.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C13/edit/C13-04-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The alignment mark "&" in the piecewise function is shown as a literal character; after the round trip the alignment is lost and becomes left-aligned

**Editing** (UI verdict: Editable): In the equation editor, the middle element of the matrix is changed to 5 and a third row is added to the piecewise function stack; on import the alignment mark & is shown as a literal character (a display problem)

**Export check** (Preserved): Matrix elements changed (9→9 cells); piecewise function rows 2→3 (eqArr or matrix notation both counted)

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C13/p04.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C13/reopen/export/p04.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C13/edit/C13-04-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The bracket matrix is correct; a visible gap is inserted between the two columns of the piecewise function (Word sets "x,x ≥ 0" tight)

**Editing** (UI verdict: Editable): Matrix element 2 is changed to 5; in the piecewise function, Ctrl+Enter on the second row adds a row, and after double-clicking again "0, x=0" is entered in the new row; the exported cases has three rows, correct

**Export check** (Preserved): Matrix elements changed (9→9 cells); piecewise function rows 2→3 (eqArr or matrix notation both counted)

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C13/p04.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C13/edit/C13-04-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

**Editing** (UI verdict: Editable): The matrix middle element 3 is changed to 5 after Backspace (the cursor must be placed to the right of the element; on the left, Backspace merges into the previous cell); piecewise function right-click → Insert Equation After adds a row and 0 is entered

**Export check** (Preserved): Matrix elements changed (9→9 cells); piecewise function rows 2→3 (eqArr or matrix notation both counted)

*WordCraft display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C13/p04.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C13/edit/C13-04-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: Damaged · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The bracket matrix is correct; the alignment mark & in the piecewise function is shown as text, "x,&x≥0" and "−x,&x<0"; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Damaged): After opening the edit box for the matrix and the piecewise function, the LaTeX is reduced to just “A” and “f” and cannot be edited; after rewriting in full LaTeX, the original matrix/system of equations is not replaced and the LaTeX source is placed as ordinary characters in front of the equation, so display and export both become garbled

**Export check** (Not reflected): Matrix elements unchanged (9→9 cells); piecewise function rows 2→None (eqArr or matrix notation both counted)

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C13/p04.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C13/edit/C13-04-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The matrix and piecewise function structure and alignment are correct (brackets slightly tight, line spacing tight)

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C13/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word (matrix brackets slightly tight); judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Changed the top-left matrix element 1 to 5; right-clicked the first row of the piecewise function → Insert equation after, typed “0,x=0” in the new empty row, and the brace grew to three rows

**Export check** (Preserved): Matrix elements changed (9→9 cells); piecewise function rows 2→3 (eqArr or matrix notation both counted)

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/p04.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C13/edit/C13-04-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Wrong · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matrix correct; the piecewise function degrades to a single line “{x,&x≥0-x,&x<0”, the brace is not stretched and & is shown as a literal character

**Editing** (UI verdict: Preserved only): The matrix and piecewise function are whole equation objects (after double-click the selection shows no text, and the font box shows Cambria Math), with no equation editing entry, so matrix elements cannot be changed nor rows added to the piecewise function; typing next to it is possible (not in the menu: Insert → Equation)

**Export check** (Not reflected): Matrix elements unchanged (9→9 cells); piecewise function rows 2→2 (eqArr or matrix notation both counted)

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C13/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C13/edit/C13-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matrix correct; the left brace of the piecewise function is not stretched to two lines and stays single-line size

**Editing** (UI verdict: Editable): set formula rewrites the matrix to change 0 to 5, and adds a row "0, x=0" to the piecewise function; the piecewise function is rewritten from a system of equations (eqArr) into a matrix structure, with the same display

**Export check** (Preserved): Matrix elements changed (9→9 cells); piecewise function rows 2→3 (eqArr or matrix notation both counted)

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C13/p04.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C13/edit/C13-04-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: Partial · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Matrix correct; the piecewise function degrades to plain text “fx=x, &x≥0−x, &x<0” with the alignment marker & shown as a literal character; after the round trip the piecewise function is likewise plain text

**Editing** (UI verdict: Partial): The matrix can be edited in the LaTeX edit box (−1 changed to −5) and the change is kept on export, but the piecewise function is shown as plain text and clicking it opens no equation edit box

**Export check** (Partial): Matrix elements changed (9→9 cells); piecewise function rows 2→None (eqArr or matrix notation both counted)

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C13/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C13/reopen/export-edited/p04.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C13/edit/C13-04-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: Partial · Round trip · as opened: Corrupted · Round trip · after editing: Corrupted

**Display and round trip**: The matrix is displayed as one line “[102 − 131420]”; the piecewise function is not split into rows and shows the alignment markers as literal “&amp;” and “&lt;”; the export cannot be opened because “&” is not escaped

**Editing** (UI verdict: Partial): After import the matrix has lost its rows and columns; it can only be rewritten as a bmatrix in the LaTeX equation editor with one element changed, and the piecewise function rewritten as a three-row cases, which the editor displays correctly; on export it becomes “$$…$$” text and the equations are lost

**Export check** (Not reflected): There is no OMML equation in the export (originally 2).

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C13/p04.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C13/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C13/edit/C13-04-after.webp)

[← C13-03 Fraction, radical, superscript/subscript](https://quirekit.github.io/docx-bench/en/probes/C13-03/index.md) · [C13-05 Integral, summation and limit →](https://quirekit.github.io/docx-bench/en/probes/C13-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
