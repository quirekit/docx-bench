# C02-08 Drop cap and in margin

> HTML: https://quirekit.github.io/docx-bench/en/probes/C02-08/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C02-08/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C02-08/index.md

C02 Paragraph · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change a drop cap to in margin and change the number of lines dropped
- **Test file**: [documents/probes/docx/C02-段落.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C02-08.webp)

## Verdicts by editor

| Editor | Display | Editing | Round trip · as opened | Round trip · after editing |
| --- | --- | --- | --- | --- |
| [WPS Office (desktop)](#wps) | Correct | Editable (by convention) | Preserved | Preserved |
| [QuireKit Classic](#classic) | Deviation | Editable | Preserved | Preserved |
| [WPS Office (web)](#kdocs) | Correct | — | Preserved | Preserved |
| [LibreOffice](#libreoffice) | Wrong | — | Lost | — |
| [MROffice](#mroffice) | Deviation | — | Preserved | Preserved |
| [WordCraft](#wordcraft) | Wrong | — | Partial | — |
| [GenOffice](#genoffice) | Deviation | — | Preserved | Preserved |
| [Euro-Office](#euro-office) | Deviation | — | Preserved | — |
| [ONLYOFFICE](#onlyoffice) | Deviation | — | Preserved | Preserved |
| [docx-editor](#docx-editor) | Deviation | Preserved only | Preserved | Preserved |
| [OfficeCLI](#officecli) | Wrong | — | Preserved | Preserved |
| [Univer](#univer) | Wrong | — | Partial | Partial |
| [JitWord](#jitword) | Wrong | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: In the interface, the 3-line drop cap and 3-line in-margin are both correct (taking only two lines appears only in the PDF); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WPS Office (desktop) p12](https://quirekit.github.io/docx-bench/img/wps/C02/p12.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Deviation · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Drop cap and in margin both take effect; the drop-cap paragraph avoids only 3 lines, and Word also indents line 4

**Editing** (UI verdict: Editable): Insert → Drop Cap dialog: choose "In margin" and change the number of lines dropped to 2

*QuireKit Classic display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![QuireKit Classic p12](https://quirekit.github.io/docx-bench/img/classic/C02/p12.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C02/edit/C02-08-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Export lowers compatibility mode to 14 (Word 2010); after reopening in Word, there are slight changes to the justified last line, spacing and line breaking between Asian and Latin text, and the table left margin, and the C08-03 text box is misplaced after reflowing with the columns. These changes are not counted against a single probe.

*WPS Office (web) display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WPS Office (web) p12](https://quirekit.github.io/docx-bench/img/kdocs/C02/p12.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Wrong · Editing: — · Round trip · as opened: Lost · Round trip · after editing: —

**Display and round trip**: The in-margin first letter is shown as dropped inside the body (does not extend into the left page margin); after the round trip the drop cap and in margin both become a large letter at the start of the paragraph

*LibreOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![LibreOffice p12](https://quirekit.github.io/docx-bench/img/libreoffice/C02/p12.webp)

*Round trip: LibreOffice's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening LibreOffice's as-opened export](https://quirekit.github.io/docx-bench/img/libreoffice/C02/reopen/export/p12.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Drop cap and in margin both take effect, but the dropped and hanging letters are too large and move up to cover the caption text above

*MROffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![MROffice p12](https://quirekit.github.io/docx-bench/img/mroffice/C02/p12.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: —

**Display and round trip**: The drop cap “春” and the in-margin “夏” are drawn as giant characters far taller than three lines, covering the heading, and “夏” extends past the left edge of the page; round trip: the horizontal anchor of the in-margin first letter changes from page to text, so in Word “夏” is no longer in the left margin and becomes an ordinary drop cap

*WordCraft display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![WordCraft p12](https://quirekit.github.io/docx-bench/img/wordcraft/C02/p12.webp)

*Round trip: WordCraft's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening WordCraft's as-opened export](https://quirekit.github.io/docx-bench/img/wordcraft/C02/reopen/export/p12.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Drop cap and in margin both take effect; the drop-cap paragraph avoids only 3 lines (Word also indents line 4); in the in-margin paragraph the first 3 body lines are pushed to the right, while in Word the body still starts at the left margin; round trip: an unmodified document is not rewritten on save, and the as-opened export is byte-identical to the original; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![GenOffice p12](https://quirekit.github.io/docx-bench/img/genoffice/C02/p12.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Drop cap and in margin both take effect; the dropped letter sits too high, and the indent of line 4 of the drop-cap paragraph differs from Word

*Euro-Office display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Euro-Office p12](https://quirekit.github.io/docx-bench/img/euro-office/C02/p12.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Deviation · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Drop cap and in margin both take effect; the dropped letter sits too high, and the indent of line 4 differs from Word; judged on the web editor’s “Download as DOCX”: the export loses docGrid (lines/312) in sectPr, so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![ONLYOFFICE p12](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C02/p12.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Deviation · Editing: Preserved only · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Drop cap and in margin both take effect; the drop-cap paragraph avoids only 3 lines, and Word also indents line 4

**Editing** (UI verdict: Preserved only): There is no drop cap entry (neither the Format menu, Insert menu nor right-click menu has one), so it cannot be changed to in margin or the number of lines dropped modified; typing next to it is possible

*docx-editor display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![docx-editor p12](https://quirekit.github.io/docx-bench/img/docx-editor/C02/p12.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-08-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C02/edit/C02-08-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Wrong · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The drop cap is correct; the in-margin first letter is shown as dropped inside the body and does not extend into the left page margin

*OfficeCLI display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![OfficeCLI p12](https://quirekit.github.io/docx-bench/img/officecli/C02/p12.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Wrong · Editing: — · Round trip · as opened: Partial · Round trip · after editing: Partial

**Display and round trip**: Drop cap and in margin are both shown as a large letter on a line of its own with the body below it; after the round trip the dropped letter is slightly smaller and sits higher

*Univer display (p12)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Univer p12](https://quirekit.github.io/docx-bench/img/univer/C02/p12.webp)

*Round trip: Univer's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening Univer's as-opened export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export/p12.webp)
- ![Word opening Univer's edited export](https://quirekit.github.io/docx-bench/img/univer/C02/reopen/export-edited/p12.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Wrong · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: Drop cap and in margin are both drawn as a large letter on a line of its own, with the body below it instead of wrapping around; the export contains no drop cap frame, and in Word it is likewise shown as a separate large-letter paragraph

*JitWord display (p06)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![JitWord p06](https://quirekit.github.io/docx-bench/img/jitword/C02/p06.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C02/p12.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export/p07.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C02/reopen/export-edited/p07.webp)

[← C02-07 Pagination control](https://quirekit.github.io/docx-bench/en/probes/C02-07/index.md) · [C02-09 Asian typography →](https://quirekit.github.io/docx-bench/en/probes/C02-09/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
