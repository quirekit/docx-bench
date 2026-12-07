# C07-01 Horizontal and vertical merging

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-01/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-01/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-01/index.md

C07 Table · Common

- **Display check**: Looks the same as in Word
- **Edit operation**: Split one merged cell, then merge two horizontal cells
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-01.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | Editable | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | Editable | Preserved | — |
| [MROffice](#mroffice) | Correct | Editable | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | Editable | Preserved | — |
| [GenOffice](#genoffice) | Correct | Partial | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | Editable | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Editable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Correct | Partial | Preserved | Preserved |
| [Univer](#univer) | Correct | Partial | Preserved | Partial |
| [JitWord](#jitword) | Deviation | Editable | Preserved | Preserved |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Merging is correct. Round trip: after WPS saves, Word opens it page-for-page identical, and a local edit changes only the target paragraph.

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WPS Office (desktop) p01](https://quirekit.github.io/docx-bench/img/wps/C07/p01.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal and vertical merges match Word

**Editing** (UI verdict: Editable): Right-click "Unmerge Cells" splits the horizontally merged cell; after drag-selecting the two cells and merging with "Merge Cells" on the table toolbar, the structure is correct.

**Export check** (Preserved): Horizontal merges 4→4, vertically merged cells 5→5; split 1, new merges [(4, 1, 2)]

*QuireKit Classic display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![QuireKit Classic p01](https://quirekit.github.io/docx-bench/img/classic/C07/p01.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-01-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

**Editing** (UI verdict: Editable): Right-click "Unmerge" splits the 2×2 merged cell; after drag-selecting B5 and C5, right-click "Merge Cells" stacks the contents row by row.

**Export check** (Preserved): Horizontal merges 4→3, vertically merged cells 5→3; split 4, new merges [(4, 1, 2)]

*WPS Office (web) display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WPS Office (web) p01](https://quirekit.github.io/docx-bench/img/kdocs/C07/p01.webp)

*WPS Office (web) before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/kdocs/C07/edit/C07-01-after.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Horizontal and vertical merges match Word

**Editing** (UI verdict: Editable): Table → Split Cells splits the 2×2 merged cell vertically into two columns; after selecting A5 and B5, Table → Merge Cells merges them

**Export check** (Preserved): Horizontal merges 4→3, vertically merged cells 5→7; split 2, new merges [(4, 0, 2)]

*LibreOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![LibreOffice p01](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p01.webp)

*LibreOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/libreoffice/C07/edit/C07-01-after.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal and vertical merges match Word; the as-opened export is byte-identical to the original file; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading, and other parts are unchanged

**Editing** (UI verdict: Editable): After clicking into a vertically merged cell, Table Layout → Split → Split merged cells splits it into 3 rows; then holding Shift to select D2 and E2 and clicking Table Layout → Merge gives gridSpan 2 in the export, and the other existing merges are preserved

**Export check** (Preserved): Horizontal merges 4→5, vertically merged cells 5→2; split 3, new merges [(1, 3, 2)]

*MROffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![MROffice p01](https://quirekit.github.io/docx-bench/img/mroffice/C07/p01.webp)

*MROffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/mroffice/C07/edit/C07-01-after.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Horizontal and vertical merges match Word (row height is larger because of the document grid, not downgraded)

**Editing** (UI verdict: Editable): Right-click → Split Cells splits "横向合并 2 列" into two columns; drag-select D5 and E5 and right-click → Merge Cells.

**Export check** (Preserved): Horizontal merges 4→4, vertically merged cells 5→5; split 1, new merges [(4, 3, 2)]

*WordCraft display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![WordCraft p01](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p01.webp)

*WordCraft before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/wordcraft/C07/edit/C07-01-after.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal and vertical merges match Word; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

**Editing** (UI verdict: Partial): Table Layout → Split Cells can split the 2×2 merged cell into 4 cells; Merge is available only when a whole row/column is selected, and dragging or Shift-clicking B5 and C5 selects only text, so Merge Cells stays gray

**Export check** (Partial): Horizontal merges 4→2, vertically merged cells 5→3; split 4, new merges []; Split merged cell reflected, Merge two horizontal cells missing

*GenOffice display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C07/p01.webp)

*GenOffice before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/genoffice/C07/edit/C07-01-after.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Horizontal and vertical merges match Word

**Engine sample · edit**: Same as ONLYOFFICE: right-click → Split cells splits the "2 columns merged horizontally" cell back into two cells; after selecting B3 and C3, right-click → Merge cells

*Euro-Office display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Euro-Office p01](https://quirekit.github.io/docx-bench/img/euro-office/C07/p01.webp)

*Euro-Office before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/euro-office/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/euro-office/C07/edit/C07-01-after.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal and vertical merges match Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

**Editing** (UI verdict: Editable): Right-click → Split Cells splits "横向合并 2 列" back into two cells; after selecting cells B3 and C3, right-click → Merge Cells merges them into one cell.

**Export check** (Preserved): Horizontal merges 4→4, vertically merged cells 5→5; split 1, new merges [(2, 1, 2)]

*ONLYOFFICE display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![ONLYOFFICE p01](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p01.webp)

*ONLYOFFICE before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/edit/C07-01-after.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal and vertical merges match Word; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading

**Editing** (UI verdict: Editable): Right-click "Split cell" splits "横向合并 2 列" into 2 columns; after drag-selecting B3 and C3, right-click "Merge cells" merges them (the merged cell is 240px wide).

**Export check** (Preserved): Horizontal merges 4→4, vertically merged cells 5→5; split 1, new merges [(2, 1, 2)]

*docx-editor display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![docx-editor p01](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p01.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-01-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal and vertical merges match Word (row height is larger); in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading

**Editing** (UI verdict: Partial): set cell colspan=1 splits the "2 columns merged horizontally" cell (adding an empty cell), and set colspan=2 merges B5 and C5; the merge directly discards the text "C5" of the merged cell, which Word would keep

**Export check** (Preserved): Horizontal merges 4→4, vertically merged cells 5→5; split 1, new merges [(4, 1, 2)]

*OfficeCLI display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![OfficeCLI p01](https://quirekit.github.io/docx-bench/img/officecli/C07/p01.webp)

*OfficeCLI before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/officecli/C07/edit/C07-01-after.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: Partial · Round trip · as opened: Preserved · Round trip · after editing: Partial

**Display and round trip**: Horizontal and vertical merges match Word; in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading, but the font of "×" in "2 × 2" in the table is changed

**Editing** (UI verdict: Partial): Merge cells in the Table tab merges B5 and C5 successfully, but Unmerge cells on the 2×2 merged cell has no effect, and the merged cell remains

**Export check** (Partial): Horizontal merges 4→5, vertically merged cells 5→5; split 0, new merges [(4, 1, 2)]; Merge two horizontal cells reflected, Split merged cell missing

*Univer display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Univer p01](https://quirekit.github.io/docx-bench/img/univer/C07/p01.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C07/reopen/export-edited/p01.webp)

*Univer before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/univer/C07/edit/C07-01-after.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Horizontal and vertical merges are correct, but in the five-equal-column table, column A displays about twice as wide as the other columns; after the round trip the merges and column widths are preserved (the export loses all page break before settings, so probes no longer start on a new page, and in Word it goes from 14 pages to 7); in the edited export, "【已编辑】" appears only at the end of the first paragraph's heading, and the rest matches the as-opened export

**Editing** (UI verdict: Editable): The table floating toolbar “Split cells” splits the 2×2 merged cell, and after box-selecting D2 and E2 “Merge cells” merges them; the export gridSpan/vMerge is correct

**Export check** (Preserved): Horizontal merges 4→3, vertically merged cells 5→3; split 4, new merges [(1, 3, 2)]

*JitWord display (p01)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p01.webp)
- ![JitWord p01](https://quirekit.github.io/docx-bench/img/jitword/C07/p01.webp)

*JitWord before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-01-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/jitword/C07/edit/C07-01-after.webp)

[← C06-07 Header border line and distance from the edge](https://quirekit.github.io/docx-bench/en/probes/C06-07/index.md) · [C07-02 Repeat header rows across pages →](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
