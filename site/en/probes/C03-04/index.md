# C03-04 Table styles and conditional formatting

> HTML: https://quirekit.github.io/docx-bench/en/probes/C03-04/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C03-04/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C03-04/index.md

C03 Styles · Ordinary

- **Display check**: Header row, total row, banded rows and columns, first column
- **Edit operation**: In Table Style Options, turn off banded rows and turn on last column.
- **Test file**: [documents/probes/docx/C03-样式.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C03-04.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Deviation | — | Preserved | Preserved |
| [MROffice](#mroffice) | Deviation | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Deviation | — | Preserved | — |
| [WordCraft](#wordcraft) | Deviation | — | Preserved | — |
| [GenOffice](#genoffice) | Wrong | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Correct | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Deviation | — | Partial | Partial |
| [JitWord](#jitword) | Wrong | — | Partial | Partial |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Conditional formatting is correct, and the vertical position of cell text in the interface is normal; round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WPS Office (desktop) p04](https://quirekit.github.io/docx-bench/img/wps/C03/p04.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Conditional formatting of the header row (including bold), total row, banded rows and columns, and last column all takes effect, but the Chinese in the first column and total row is not bold (digits are bold correctly), and thin vertical gaps are visible between header row cell shadings

**Editing** (UI verdict: Editable): Table floating toolbar → Table style → Style options: cleared “Banded rows” and checked “Last column”, and the table shading changes accordingly

*QuireKit Classic display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C03/p04.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C03/edit/C03-04-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots (200% recheck); the Chinese in the header row, first column and total row is not bold (digits are bold normally), and banded rows and columns are shaded correctly; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C03/p05.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Conditional formatting of header row, total row, banded rows and columns, and first column takes effect, but the Chinese in the header row and first column is not bold, the last column of table 2 is not shown italic, and extra white vertical lines appear between cells

*MROffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C03/p04.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 标题行、汇总行、镶边行列、首列与末列着色和倾斜正确，但标题行、首列与汇总行中文未加粗（数字加粗正常）

*LibreOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C03/p04.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: 标题行、汇总行、首列、镶边行列、末列着色与倾斜正确，但标题行、首列与汇总行中文未加粗（数字加粗正常）；汇总行上方双线画成单线

*WordCraft display (p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C03/p05.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In table 1 the header row, total row, banded rows and first column all take effect (Chinese is not bold); in table 2 the banded column shading is not shown and the last column is not shown italic; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C03/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

Not tested on this probe.

*Euro-Office display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C03/p04.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C03/p04.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Conditional formatting all takes effect, and the header row and first column are bold correctly; the screenshot page is offset horizontally, and the last column of the table is cut off

**Editing** (UI verdict: Preserved only): The table items in the table right-click menu and “More” are only insert/delete rows and columns, merge/split, and borders and shading, with no table style options (banded rows, last column)

*docx-editor display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C03/p04.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-04-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C03/edit/C03-04-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Conditional formatting all takes effect, and the header row and first column are bold correctly, but each row is more than twice the height of Word's

*OfficeCLI display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![OfficeCLI p04](https://quirekit.github.io/docx-bench/img/officecli/C03/p04.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Deviation · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Conditional formatting mostly takes effect, but the Chinese text in the header row and first column is not bold and the first column has no shading on banded rows; after the round trip the first column's banded shading is lost

*Univer display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C03/p04.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export/p04.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C03/reopen/export-edited/p04.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Only the header row's blue fill and rule are shown: the header row text is not white and bold; banded rows, banded columns, first column, last column and total row formatting are not shown, and cells are not centered. After the round trip, only the header row fill and borders are kept; the other conditional formatting is lost.

*JitWord display (p02)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C03/p02.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C03/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C03/reopen/export-edited/p02.webp)

[← C03-03 Character styles and linked styles](https://quirekit.github.io/docx-bench/en/probes/C03-03/index.md) · [C03-05 Direct formatting overriding styles →](https://quirekit.github.io/docx-bench/en/probes/C03-05/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
