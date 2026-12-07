# C07-03 Rows breaking across pages and not breaking

> HTML: https://quirekit.github.io/docx-bench/en/probes/C07-03/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C07-03/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C07-03/index.md

C07 Table · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Toggle "Allow row to break across pages".
- **Test file**: [documents/probes/docx/C07-表格.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C07-03.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Correct | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Correct | — | Preserved | — |
| [MROffice](#mroffice) | Correct | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Correct | — | Preserved | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Wrong | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Correct | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Correct | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Deviation | — | Preserved | Preserved |
| [Univer](#univer) | Correct | — | Preserved | Preserved |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: A non-breakable row moves whole to the next page, and a breakable row splits across pages; round trip: after saving in WPS, Word opens it identically page by page; a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p05-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![WPS Office (desktop) p05](https://quirekit.github.io/docx-bench/img/wps/C07/p05.webp)
- ![WPS Office (desktop) p06](https://quirekit.github.io/docx-bench/img/wps/C07/p06.webp)
- ![WPS Office (desktop) p07](https://quirekit.github.io/docx-bench/img/wps/C07/p07.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Row 2 moves whole to the next page and row 3 splits across pages, matching Word

**Editing** (UI verdict: Editable): After selecting the row, the “More table actions → Allow row to break across pages” switch changes the pagination (14 pages ↔ 13 pages).

*QuireKit Classic display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![QuireKit Classic p04](https://quirekit.github.io/docx-bench/img/classic/C07/p04.webp)
- ![QuireKit Classic p05](https://quirekit.github.io/docx-bench/img/classic/C07/p05.webp)
- ![QuireKit Classic p06](https://quirekit.github.io/docx-bench/img/classic/C07/p06.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C07/edit/C07-03-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![WPS Office (web) p04](https://quirekit.github.io/docx-bench/img/kdocs/C07/p04.webp)
- ![WPS Office (web) p05](https://quirekit.github.io/docx-bench/img/kdocs/C07/p05.webp)
- ![WPS Office (web) p06](https://quirekit.github.io/docx-bench/img/kdocs/C07/p06.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Matches Word; after the round trip only the line break positions inside cells change

*LibreOffice display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![LibreOffice p04](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p04.webp)
- ![LibreOffice p05](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p05.webp)
- ![LibreOffice p06](https://quirekit.github.io/docx-bench/img/libreoffice/C07/p06.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Row 2 moves whole to the next page and row 3 splits across pages, with the same split position as Word

*MROffice display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![MROffice p04](https://quirekit.github.io/docx-bench/img/mroffice/C07/p04.webp)
- ![MROffice p05](https://quirekit.github.io/docx-bench/img/mroffice/C07/p05.webp)
- ![MROffice p06](https://quirekit.github.io/docx-bench/img/mroffice/C07/p06.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: A non-breakable row moves whole to the next page, and a breakable row splits across pages

*WordCraft display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![WordCraft p04](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p04.webp)
- ![WordCraft p05](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p05.webp)
- ![WordCraft p06](https://quirekit.github.io/docx-bench/img/wordcraft/C07/p06.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Row 2 moves whole to the next page and row 3 splits across pages, correctly; but at the split there is no bottom border on the upper page and no top border on the lower page, and the character “第” of “第 3 行 第 22 行” stays on the previous page; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C07/p04.webp)
- ![GenOffice p05](https://quirekit.github.io/docx-bench/img/genoffice/C07/p05.webp)
- ![GenOffice p06](https://quirekit.github.io/docx-bench/img/genoffice/C07/p06.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: The row 2 set to not break across pages is split over two pages (rows 01–16 on page 4, the rest on page 5), instead of moving whole to the next page

*Euro-Office display (p04-p05)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![Euro-Office p04](https://quirekit.github.io/docx-bench/img/euro-office/C07/p04.webp)
- ![Euro-Office p05](https://quirekit.github.io/docx-bench/img/euro-office/C07/p05.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Matches Word; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing across the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![ONLYOFFICE p04](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p04.webp)
- ![ONLYOFFICE p05](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p05.webp)
- ![ONLYOFFICE p06](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C07/p06.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Correct · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Row 2 moves whole to the next page and row 3 splits across pages (the split position differs slightly because of line spacing)

**Editing** (UI verdict: Preserved only): The table items in the right-click menu and "More" have no row properties, so "Allow row to break across pages" cannot be toggled.

*docx-editor display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![docx-editor p04](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p04.webp)
- ![docx-editor p05](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p05.webp)
- ![docx-editor p06](https://quirekit.github.io/docx-bench/img/docx-editor/C07/p06.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-03-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C07/edit/C07-03-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Row 2 moves whole to the next page correctly, but row 3, which may split across pages, also moves whole to the next page and does not split

*OfficeCLI display (p05-p07)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![OfficeCLI p05](https://quirekit.github.io/docx-bench/img/officecli/C07/p05.webp)
- ![OfficeCLI p06](https://quirekit.github.io/docx-bench/img/officecli/C07/p06.webp)
- ![OfficeCLI p07](https://quirekit.github.io/docx-bench/img/officecli/C07/p07.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Row 2 moves whole to the next page and row 3 splits across pages, matching Word

*Univer display (p04-p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![Univer p04](https://quirekit.github.io/docx-bench/img/univer/C07/p04.webp)
- ![Univer p05](https://quirekit.github.io/docx-bench/img/univer/C07/p05.webp)
- ![Univer p06](https://quirekit.github.io/docx-bench/img/univer/C07/p06.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Continuous paper does not paginate, so rows breaking across pages and not breaking cannot be shown; the export loses cantSplit, and row 2 is split across pages in Word

*JitWord display (p02-p03)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![JitWord p02](https://quirekit.github.io/docx-bench/img/jitword/C07/p02.webp)
- ![JitWord p03](https://quirekit.github.io/docx-bench/img/jitword/C07/p03.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C07/p04.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export/p02.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C07/reopen/export-edited/p02.webp)

[← C07-02 Repeat header rows across pages](https://quirekit.github.io/docx-bench/en/probes/C07-02/index.md) · [C07-04 Nested tables →](https://quirekit.github.io/docx-bench/en/probes/C07-04/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
