# C07-02 Repeat header rows across pages

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-02/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-02/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md

C07 Table · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Insert a row below the header row and toggle "Repeat header rows".
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-02.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Editable | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Partial | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Editable | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Preserved |
| [JitWord](#jitword) | Missing | Editable | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two heading rows repeat on the continuation page; round trip: after WPS saves, Word opens it page for page identical, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p02-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![WPS Office (desktop) p02](https://quirekit.github.io/docx-bench/img/wps/C07/p02.webp)
- ![WPS Office (desktop) p03](https://quirekit.github.io/docx-bench/img/wps/C07/p03.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C07/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two heading rows repeat on the continuation page

**Editing** (UI verdict: Editable): Right-click "Insert row or column → Insert row below" inserts a new row under the header row; after selecting the first row, "More table operations → Repeat header row" can toggle it.

**Export check** (Preserved): Rows 74→75; header rows repeated 2→0, turned off

*QuireKit Classic display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![QuireKit Classic p02](https://quirekit.github.io/docx-bench/img/classic/C07/p02.webp)
- ![QuireKit Classic p03](https://quirekit.github.io/docx-bench/img/classic/C07/p03.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-02-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Right-click "Insert rows/columns → Insert below" adds a row under the header row; right-click "Cancel header row repeat / Header row repeat" toggles back and forth, and the repetition across pages changes accordingly.

**Export check** (Preserved): Rows 74→75; header rows repeated 2→2, finally still on (a round trip of turning off and on again cannot be distinguished in XML)

*WPS Office (web) display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![WPS Office (web) p02](https://quirekit.github.io/docx-bench/img/kdocs/C07/p02.webp)
- ![WPS Office (web) p03](https://quirekit.github.io/docx-bench/img/kdocs/C07/p03.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-02-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The two heading rows repeat on the continuation page

**Editing** (UI verdict: Editable): Table → Insert → Rows Below inserts a row below the header row; after Table → Header Rows Repeat is turned off, page 2 no longer repeats it, and it is restored by checking repeat for the first 2 rows in Table Properties → Text Flow

**Export check** (Preserved): Rows 74→75; header rows repeated 2→2, finally still on (a round trip of turning off and on again cannot be distinguished in XML)

*LibreOffice display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![LibreOffice p02](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p02.webp)
- ![LibreOffice p03](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p03.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-02-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two heading rows repeat on the continuation page

**Editing** (UI verdict: Editable): Table Layout → Insert → Insert Below added a row under the header row; in Table Properties → Row, clearing and then re-checking “Repeat as header row at the top of each page” works; after re-checking from the first row only the first row has tblHeader, and the second row has to be checked separately

**Export check** (Preserved): Rows 74→75; header rows repeated 2→1, turned off

*MROffice display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![MROffice p02](https://quirekit.github.io/docx-bench/img/mroffice/C07/p02.webp)
- ![MROffice p03](https://quirekit.github.io/docx-bench/img/mroffice/C07/p03.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-02-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The two heading rows repeat on the continuation page (row height too large, page break position differs)

**Editing** (UI verdict: Editable): Right-click → Insert → Insert Below adds a row under the header row; after turning off Table Layout → Repeat Header Rows, page 3 no longer repeats it, and turning it on again restores it.

**Export check** (Preserved): Rows 74→75; header rows repeated 2→2, finally still on (a round trip of turning off and on again cannot be distinguished in XML)

*WordCraft display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![WordCraft p02](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p02.webp)
- ![WordCraft p03](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p03.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-02-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two heading rows repeat on the continuation page; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-for-byte identical to the original; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Editable): Table Layout → Insert Below added a row under the header row; the Repeat Header Rows button can turn header repeat off and on again, and page 3 disappears and returns accordingly

**Export check** (Preserved): Rows 74→75; header rows repeated 2→2, finally still on (a round trip of turning off and on again cannot be distinguished in XML)

*GenOffice display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C07/p02.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C07/p03.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-02-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The two heading rows repeat on the continuation page

*Euro-Office display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![Euro-Office p02](https://quirekit.github.io/docx-bench/img/euro-office/C07/p02.webp)
- ![Euro-Office p03](https://quirekit.github.io/docx-bench/img/euro-office/C07/p03.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two heading rows repeat on the continuation page; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click → Insert → Row Below adds a row under the header row; "Repeat header row at the top of each page" in the table settings on the right can be turned off and on, and the page 2 header row disappears and reappears accordingly.

**Export check** (Preserved): Rows 74→75; header rows repeated 2→2, finally still on (a round trip of turning off and on again cannot be distinguished in XML)

*ONLYOFFICE display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![ONLYOFFICE p02](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p02.webp)
- ![ONLYOFFICE p03](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p03.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-02-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two heading rows repeat on the continuation page

**Editing** (UI verdict: Partial): Right-click "Insert row below" inserts a row below the header row: succeeded. Neither the right-click menu nor "More" has a "Repeat header row" switch (no table properties).

**Export check** (Preserved): Rows 74→75; header rows repeated 2→3, finally still on (a round trip of turning off and on again cannot be distinguished in XML)

*docx-editor display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![docx-editor p02](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p02.webp)
- ![docx-editor p03](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p03.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-02-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two heading rows repeat on the continuation page; the whole table moves to the next page, and the heading page keeps only the probe title

**Editing** (UI verdict: Editable): add --type row --after inserts a row after the header row, and set tr header=false turns off "Repeat header rows" for both rows (header=true turns it back on)

**Export check** (Preserved): Rows 74→75; header rows repeated 2→0, turned off

*OfficeCLI display (p02-p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![OfficeCLI p02](https://quirekit.github.io/docx-bench/img/officecli/C07/p02.webp)
- ![OfficeCLI p03](https://quirekit.github.io/docx-bench/img/officecli/C07/p03.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C07/p04.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-02-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The two heading rows repeat on the continuation page

**Editing** (UI verdict: Editable): Right-click Insert → Insert row below inserts a new row under the header row; on the Table tab, Pin header up to this row sets the repeated header row, and export has tblHeader.

**Export check** (Partial): Rows 74→75; header rows repeated 2→75; nearly all rows are marked as header rows, and the repeat header rows setting is abnormal

*Univer display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![Univer p02](https://quirekit.github.io/docx-bench/img/univer/C07/p02.webp)
- ![Univer p03](https://quirekit.github.io/docx-bench/img/univer/C07/p03.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-02-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: Editable · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Continuous paper does not paginate, so repeat header rows cannot be shown; the round trip preserves repeat header rows on continuation pages, but the two header text lines become bold

**Editing** (UI verdict: Editable): The table floating toolbar “Add row below” inserts an empty row; “Toggle header row” can turn the header row off and on again, and the export has w:tblHeader on the first two rows (the editor uses continuous pages, so the cross-page repeat effect cannot be seen)

**Export check** (Preserved): Rows 74→75; header rows repeated 2→2, finally still on (a round trip of turning off and on again cannot be distinguished in XML)

*JitWord display (p01-p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C07/p01.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C07/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p02.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p01.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-02-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-02-after.webp)

[← C07-01 Horizontal and vertical merging](https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md) · [C07-03 Rows breaking across pages and not breaking →](https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
