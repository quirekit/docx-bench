# C05-10 Page background color

> HTML: https://quirekit.github.io/docx-bench/en/probes/C05-10/ · zh-CN: https://quirekit.github.io/docx-bench/probes/C05-10/index.md · en: https://quirekit.github.io/docx-bench/en/probes/C05-10/index.md

C05 Pages and sections · Ordinary

- **Display check**: Looks the same as in Word
- **Edit operation**: Change the page background color
- **Test file**: [documents/probes/docx/C05-页面与分节.docx](https://github.com/quirekit/docx-bench/tree/main/documents/probes/docx)

*Overview: Word at the top left, the other editors in total-score order with their display verdicts. Each editor's full-size page and reasons follow below.*

- ![](https://quirekit.github.io/docx-bench/img/overview/en/C05-10.webp)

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
| [docx-editor](#docx-editor) | Missing | Unavailable | Preserved | Preserved |
| [OfficeCLI](#officecli) | Missing | — | Preserved | Preserved |
| [Univer](#univer) | Missing | — | Preserved | Preserved |
| [JitWord](#jitword) | Missing | — | Lost | Lost |

The editing column applies the export check: a change made in the UI but missing from the exported DOCX counts as Partial. “As opened” saves right after opening; “after editing” saves after the edit; both are reopened in Word.

### [WPS Office (desktop)](https://quirekit.github.io/docx-bench/en/products/wps/index.md) 12.1.29182

Display: Correct · Editing: Editable (by convention) · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Every page in the interface has a light yellow background (the blank pages added for section breaks in the PDF have no background color, which appears only in the export); round trip: after saving in WPS, the file opens in Word identical page by page, and a local edit changes only the target paragraph

WPS Office (desktop) is credited full editing by convention as the reference line of a mature office suite; edits were not performed probe by probe.

*WPS Office (desktop) display (p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![WPS Office (desktop) p16](https://quirekit.github.io/docx-bench/img/wps/C05/p16.webp)

### [QuireKit Classic](https://quirekit.github.io/docx-bench/en/products/classic/index.md) main 0402ffd43f

Display: Correct · Editing: Editable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Every page (including blank pages) shows a light yellow background; the export preserves w:background FFF2CC

**Editing** (UI verdict: Editable): Page → Background chose light green, and all page backgrounds change accordingly

*QuireKit Classic display (p17)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![QuireKit Classic p17](https://quirekit.github.io/docx-bench/img/classic/C05/p17.webp)

*QuireKit Classic before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/classic/C05/edit/C05-10-after.webp)

### [WPS Office (web)](https://quirekit.github.io/docx-bench/en/products/kdocs/index.md) 2026-12

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Judged by interface screenshots; every page shows a light yellow background; the export lowers compatibility mode to 14 (Word 2010); after reopening in Word, the last line of justified text, spacing and line breaks between Asian and Latin text, and table left margins change slightly, and the C08-03 text box is misplaced after reflowing with the columns; these changes are not counted in any single probe

*WPS Office (web) display (p18)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![WPS Office (web) p18](https://quirekit.github.io/docx-bench/img/kdocs/C05/p18.webp)

### [MROffice](https://quirekit.github.io/docx-bench/en/products/mroffice/index.md) 0.1.10

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The light yellow background is shown on screen; this page has an extra diffuse text watermark (see C05-09).

*MROffice display (p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![MROffice p16](https://quirekit.github.io/docx-bench/img/mroffice/C05/p16.webp)

### [LibreOffice](https://quirekit.github.io/docx-bench/en/products/libreoffice/index.md) 26.8.3

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Every page shows a light yellow background; the export preserves the background color

*LibreOffice display (p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![LibreOffice p16](https://quirekit.github.io/docx-bench/img/libreoffice/C05/p16.webp)

### [WordCraft](https://quirekit.github.io/docx-bench/en/products/wordcraft/index.md) 0.20.1

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Every page shows a light yellow background; the export preserves background and displayBackgroundShape

*WordCraft display (p17)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![WordCraft p17](https://quirekit.github.io/docx-bench/img/wordcraft/C05/p17.webp)

### [GenOffice](https://quirekit.github.io/docx-bench/en/products/genoffice/index.md) 0.14.96

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Every page (including blank page 6) shows a light yellow background; round trip: an unmodified document is not rewritten on save, so the as-opened export is byte-identical to the original file; a local edit changes only the target paragraph, and Word opens it normally

*GenOffice display (p01-p17)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![GenOffice p01](https://quirekit.github.io/docx-bench/img/genoffice/C05/p01.webp)
- ![GenOffice p02](https://quirekit.github.io/docx-bench/img/genoffice/C05/p02.webp)
- ![GenOffice p03](https://quirekit.github.io/docx-bench/img/genoffice/C05/p03.webp)
- ![GenOffice p04](https://quirekit.github.io/docx-bench/img/genoffice/C05/p04.webp)

### [Euro-Office](https://quirekit.github.io/docx-bench/en/products/euro-office/index.md) 9.3.8

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: —

**Display and round trip**: Every page shows a light yellow background color

*Euro-Office display (p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![Euro-Office p16](https://quirekit.github.io/docx-bench/img/euro-office/C05/p16.webp)

### [ONLYOFFICE](https://quirekit.github.io/docx-bench/en/products/onlyoffice/index.md) Docs Community / Desktop 10.0.0

Display: Correct · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: Every page shows a light yellow background; the export preserves the background color; judged by the web editor's "Download as DOCX": the export loses docGrid in sectPr (lines/312), so line spacing of the whole document becomes tighter; it also loses the punctuation compression setting (compressPunctuation) and the Hans Chinese font in the theme fonts

*ONLYOFFICE display (p16)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![ONLYOFFICE p16](https://quirekit.github.io/docx-bench/img/onlyoffice-web/C05/p16.webp)

### [docx-editor](https://quirekit.github.io/docx-bench/en/products/docx-editor/index.md) 2.43.0

Display: Missing · Editing: Unavailable · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The light yellow page background is not shown; the export keeps w:background FFF2CC

**Editing** (UI verdict: Unavailable): The page background color itself is not displayed, and there is no page color entry

*docx-editor display (p17)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![docx-editor p17](https://quirekit.github.io/docx-bench/img/docx-editor/C05/p17.webp)

*docx-editor before / after editing*

- ![Before](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-10-before.webp)
- ![After](https://quirekit.github.io/docx-bench/img/docx-editor/C05/edit/C05-10-after.webp)

### [OfficeCLI](https://quirekit.github.io/docx-bench/en/products/officecli/index.md) 1.0.163

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The light yellow page background is not shown; the export keeps w:background FFF2CC

*OfficeCLI display (p27)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![OfficeCLI p27](https://quirekit.github.io/docx-bench/img/officecli/C05/p27.webp)

### [Univer](https://quirekit.github.io/docx-bench/en/products/univer/index.md) 1.6.3

Display: Missing · Editing: — · Round trip · as opened: Preserved · Round trip · after editing: Preserved

**Display and round trip**: The visible page area is all white and the light yellow background is not shown; export keeps w:background FFF2CC.

*Univer display (p35-p39)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![Univer p35](https://quirekit.github.io/docx-bench/img/univer/C05/p35.webp)
- ![Univer p36](https://quirekit.github.io/docx-bench/img/univer/C05/p36.webp)
- ![Univer p37](https://quirekit.github.io/docx-bench/img/univer/C05/p37.webp)
- ![Univer p38](https://quirekit.github.io/docx-bench/img/univer/C05/p38.webp)

### [JitWord](https://quirekit.github.io/docx-bench/en/products/jitword/index.md) 4.4

Display: Missing · Editing: — · Round trip · as opened: Lost · Round trip · after editing: Lost

**Display and round trip**: The light yellow page background is not shown on screen; w:background is lost in the exported file.

*JitWord display (p04)*

- ![Word reference](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![JitWord p04](https://quirekit.github.io/docx-bench/img/jitword/C05/p04.webp)

*Round trip: JitWord's saved file reopened in Word, the original on the left*

- ![Word original](https://quirekit.github.io/docx-bench/img/word/C05/p17.webp)
- ![Word opening JitWord's as-opened export](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export/p17.webp)
- ![Word opening JitWord's edited export](https://quirekit.github.io/docx-bench/img/jitword/C05/reopen/export-edited/p17.webp)

[← C05-09 Text watermark and picture watermark](https://quirekit.github.io/docx-bench/en/probes/C05-09/index.md) · [C06-01 Different first page →](https://quirekit.github.io/docx-bench/en/probes/C06-01/index.md)

---

Results reflect only the versions tested on 5–6 December 2026. Source: QuireKit DOCX Compatibility Benchmark (https://quirekit.github.io/docx-bench/en/), text and data under CC BY 4.0.
