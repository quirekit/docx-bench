# C07-04 Nested tables

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md

C07 Table · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the text of a nested table cell and insert a row in the nested table
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Correct | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Partial |
| [JitWord](#jitword) | Deviation | — | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C07/p07.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two nested tables match Word

**Editing** (UI verdict: Editable): Type text in a nested table cell and add a row to the nested table with right-click "Insert row below"; the outer table is not affected.

*QuireKit Classic display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![QuireKit Classic p07](https://quirekit.github.io/docx-bench/img/classic/C07/p07.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![WPS Office (web) p07](https://quirekit.github.io/docx-bench/img/kdocs/C07/p07.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two nested tables match Word

*MROffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![MROffice p07](https://quirekit.github.io/docx-bench/img/mroffice/C07/p07.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word

*LibreOffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![LibreOffice p07](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p07.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Nested tables match Word.

*WordCraft display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![WordCraft p07](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p07.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two nested tables match Word; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![GenOffice p07](https://quirekit.github.io/docx-bench/img/genoffice/C07/p07.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Nested tables match Word.

*Euro-Office display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Euro-Office p06](https://quirekit.github.io/docx-bench/img/euro-office/C07/p06.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![ONLYOFFICE p07](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p07.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two nested tables match Word

**Editing** (UI verdict: Editable): Change the text of the nested table cell "内 5", and right-click in the nested table to "Insert row below" to insert a row

*docx-editor display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![docx-editor p07](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p07.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two nested tables match Word

*OfficeCLI display (p09)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![OfficeCLI p09](https://quirekit.github.io/docx-bench/img/officecli/C07/p09.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Partial

**Display and round trip**: The two nested tables match Word; in the edited export, the font of "×" in "3 × 3" is changed

*Univer display (p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Univer p07](https://quirekit.github.io/docx-bench/img/univer/C07/p07.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p07.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two nested tables are correct, but the left column of the outer table with two equal-width columns is clearly too wide; kept in the round trip

*JitWord display (p03-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p07.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C07/p03.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C07/p04.webp)

[← C07-03 Rows breaking across pages and not breaking](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md) · [C07-05 Diagonal header →](https://quirekit.github.io/docx-bench/en/probes/C07-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
