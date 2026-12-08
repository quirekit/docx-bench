# C07-10 Table alignment and indent

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-10/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-10/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-10/index.md

C07 Table · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Change table alignment from centered to right-aligned and change the left indent
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-10.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Partial | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Partial | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Partial | — |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Partial | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Correct | Preserved only | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WPS Office (desktop) p13](https://quirekit.github.io/docx-bench/img/wps/C07/p13.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left indent, centered, right-aligned and a negative indent extending into the left page margin all match Word.

**Editing** (UI verdict: Editable): "Table alignment" is changed to right-aligned and "Table settings → Table → Left indent" to 2 cm; the result is correct.

**Export check** (Partial): Centered table jc center→right (row level ['center']); left indent 840→1134; the row-level jc still conflicts with the table level.

*QuireKit Classic display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![QuireKit Classic p13](https://quirekit.github.io/docx-bench/img/classic/C07/p13.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-10-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Partial): Table handle menu → Alignment changed the whole table to right-aligned (export jc=right), but there is no entry for table left indent

**Export check** (Partial): Centered table jc center→right (row level ['right']); left indent 840→840; reflected: change to right alignment; missing: change left indent.

*WPS Office (web) display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WPS Office (web) p13](https://quirekit.github.io/docx-bench/img/kdocs/C07/p13.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-10-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left indent, centered, right-aligned and negative indent are all correct.

**Editing** (UI verdict: Editable): Table Properties → Table: changed the centered table to right-aligned and the indent of the indented table from 1.48 to 2 cm; the export has jc right and tblInd 1140

**Export check** (Preserved): Centered table jc center→right (row level none); left indent 840→1140.

*MROffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![MROffice p13](https://quirekit.github.io/docx-bench/img/mroffice/C07/p13.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-10-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: Display is correct; after the round trip the right-aligned table extends about 9 pixels past the right margin

**Editing** (UI verdict: Editable): Table → Properties → Table: the centered table was changed to right-aligned, and the left spacing of the left-indented table was changed from 1.49 cm to 3 cm

**Export check** (Preserved): Centered table jc center→end (row level none); left indent 840→1696.

*LibreOffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![LibreOffice p13](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p13.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C07/reopen/export/p13.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-10-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Left indent, centered, right-aligned and negative indent are all correct.

**Editing** (UI verdict: Editable): Right-click → Table Properties: change the centered table to right-aligned; change the left indent of the left-aligned table from 1.48 cm to 3 cm.

**Export check** (Preserved): Centered table jc center→right (row level none); left indent 840→1701.

*WordCraft display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![WordCraft p13](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p13.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-10-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left indent, centered, right-aligned and a negative indent extending into the left page margin all match Word. Round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original file; a local edit changes only the target paragraph, and Word opens it normally.

**Editing** (UI verdict: Partial): Table → Table Properties… → Table alignment: changed the centered table to right-aligned, which takes effect and is preserved; neither the properties dialog nor the ribbon has an input for table left indent, so the left indent cannot be changed

**Export check** (Partial): Centered table jc center→right (row level ['center']); left indent 840→840; reflected: change to right alignment; missing: change left indent.

*GenOffice display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![GenOffice p13](https://quirekit.github.io/docx-bench/img/genoffice/C07/p13.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-10-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The four alignments and indents match Word.

*Euro-Office display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C07/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The four alignments and indents match Word. Judged by the web editor's "Download as DOCX": export loses docGrid (lines/312) in sectPr, so the whole document's line spacing becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts.

**Editing** (UI verdict: Editable): Right-click the centered table → Advanced Table Settings → Text Wrapping → Alignment right, and the table moves to the right; on the left-indented table, the same place changes "Indent from left" from 1.48 cm to 70 pt, and the table moves right accordingly.

**Export check** (Partial): Centered table jc center→right (row level ['center']); left indent 840→1400; the row-level jc still conflicts with the table level.

*ONLYOFFICE display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![ONLYOFFICE p13](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p13.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-10-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left indent, centered, right-aligned and negative indent are all correct.

**Editing** (UI verdict: Preserved only): After selecting the whole table, the toolbar “Align right” changes only the cell text alignment, and the table position is unchanged (cell displacement 0px); there is no entry for table alignment or left indent (no table properties)

**Export check** (Not reflected): Centered table jc center→center (row level ['center']); left indent 840→840.

*docx-editor display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![docx-editor p13](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p13.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-10-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left indent, centered and right-aligned are correct; the negative indent does not take effect and the table does not extend into the left page margin.

**Editing** (UI verdict: Partial): set table align=right changes only tblPr, and the w:jc=center carried by each row still takes effect; only set tr rowAlign=right row by row (not listed as settable in help) really right-aligns; set table indent=1200 changes the left indent

**Export check** (Preserved): Centered table jc center→right (row level ['right']); left indent 840→1200.

*OfficeCLI display (p15)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![OfficeCLI p15](https://quirekit.github.io/docx-bench/img/officecli/C07/p15.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-10-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left indent, centered, right-aligned and negative indent are all correct.

**Editing** (UI verdict: Partial): Table alignment in the Table tab changed the centered table to Align Right, and the export has jc=right; there is no entry for table left indent or wrapping position

**Export check** (Partial): Centered table jc center→right (row level none); left indent 840→840; reflected: change to right alignment; missing: change left indent.

*Univer display (p13)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![Univer p13](https://quirekit.github.io/docx-bench/img/univer/C07/p13.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-10-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Left indent, centered, right-aligned and negative indent are all correct.

**Editing** (UI verdict: Preserved only): Table alignment and indent are displayed correctly; neither the table floating toolbar, the block handle nor right-click has a table alignment or indent entry, and “Home → Text alignment” changes only cell text

**Export check** (Not reflected): Centered table jc center→center (row level none); left indent 840→840.

*JitWord display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p13.webp)
- ![JitWord p05](https://quirekit.github.io/docx-bench/img/jitword/C07/p05.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-10-after.webp)

[← C07-09 Border conflicts and cell shading](https://quirekit.github.io/docx-bench/en/probes/C07-09/index.md) · [C07-11 Irregular table →](https://quirekit.github.io/docx-bench/en/probes/C07-11/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
